"""Train-only vocabulary restriction and whole-family controls; writes require --apply."""

import argparse
import hashlib
import json
import math
import os
import tempfile
from pathlib import Path

import numpy as np
from transformers import AutoTokenizer

from tinystories.data_prep import DEFAULT_CONFIG, load_data_config, save_array
from tinystories.io_utils import atomic_file, config_hash, file_info, read_json, write_json
from tinystories.paths import configure_cache, get_paths

VOCAB_SIZE = 50257
EOS = 50256
RAW_TRAIN_COUNT = 2119489
SCHEMA_VERSION = 1
SEEDS = tuple(range(661, 666))
SOURCE_NAMES = ("train.bin", "train_offsets.npy", "stories_train.jsonl")
EXPECTED_OUTPUTS = frozenset(
    {"token_counts.npy", "token_rank.npy", "story_max_rank.npy", "retained_by_k.npy",
     "filter_report.json"}
    | {f"{split}{suffix}" for split in ("train_topk", *(f"train_random_s{s}" for s in SEEDS))
       for suffix in (".bin", "_offsets.npy", "_ids.txt")}
)


def rank_tokens(counts, eos=EOS):
    """Return int32 ranks by (-occurrences, id), with structural EOS ranked -1."""
    ids = np.arange(len(counts))
    ids = ids[ids != eos]
    order = ids[np.lexsort((ids, -counts[ids]))]
    ranks = np.full(len(counts), -1, dtype=np.int32)
    ranks[order] = np.arange(len(order), dtype=np.int32)
    return ranks


def count_tokens(tokens, vocab_size=VOCAB_SIZE, eos=EOS):
    """Count occurrences in bounded chunks of tokens; return int64 counts, EOS zero."""
    counts = np.zeros(vocab_size, dtype=np.int64)
    for start in range(0, len(tokens), 4_000_000):
        chunk = tokens[start:start + 4_000_000]
        if np.any(chunk >= vocab_size):
            raise ValueError("Token outside pinned vocabulary")
        counts += np.bincount(chunk, minlength=vocab_size)
    counts[eos] = 0
    return counts


def story_max_ranks(tokens, offsets, ranks, eos=EOS):
    """Validate one terminal EOS/nonempty body per story; return vectorized max ranks."""
    if (offsets.ndim != 1 or len(offsets) < 2 or offsets.dtype.kind not in "iu"
            or offsets[0] != 0 or offsets[-1] != len(tokens)
            or np.any(offsets[1:] <= offsets[:-1]) or np.any(np.diff(offsets) < 2)):
        raise ValueError("Invalid offsets: empty or EOS-only story")
    result = np.empty(len(offsets) - 1, dtype=np.int32)
    for first in range(0, len(result), 32768):
        stop = min(first + 32768, len(result))
        start, end = int(offsets[first]), int(offsets[stop])
        chunk = tokens[start:end]
        if np.any(chunk >= len(ranks)):
            raise ValueError("Token outside pinned vocabulary")
        terminals = offsets[first + 1:stop + 1] - start - 1
        if not np.all(chunk[terminals] == eos) or np.count_nonzero(chunk == eos) != stop - first:
            raise ValueError("Expected exactly one terminal EOS and no interior EOS")
        mapped = ranks[chunk].copy()
        mapped[chunk == eos] = -1
        result[first:stop] = np.maximum.reduceat(mapped, offsets[first:stop] - start)
    return result


def retention_floor(raw_count, retention):
    """Return the raw-story floor for retention, preserving exact integer half arithmetic."""
    if not math.isfinite(retention) or not 0 < retention <= 1:
        raise ValueError('retention must be finite and in (0, 1]')
    return (raw_count + 1) // 2 if retention == .5 else math.ceil(raw_count * retention)


def choose_k(max_ranks, vocab_size=VOCAB_SIZE - 1, raw_count=RAW_TRAIN_COUNT, retention=.5):
    """Return minimal K meeting the raw retention floor and int64 CDF indexed by every K."""
    floor = retention_floor(raw_count, retention)
    if raw_count <= 0 or len(max_ranks) < floor:
        raise ValueError(f"Cannot meet raw retention floor {floor} with {len(max_ranks)} stories")
    if np.any(max_ranks < 0) or np.any(max_ranks >= vocab_size):
        raise ValueError("Invalid non-EOS story rank")
    cdf = np.concatenate((np.zeros(1, dtype=np.int64),
                          np.cumsum(np.bincount(max_ranks, minlength=vocab_size), dtype=np.int64)))
    return int(np.searchsorted(cdf, floor)), cdf


def read_families(path, lengths):
    """Read aligned story IDs/hashes from path; return IDs and deterministic family arrays."""
    ids, hashes = [], []
    with path.open(encoding="utf-8") as stream:
        for index, line in enumerate(stream):
            row = json.loads(line)
            if index >= len(lengths) or row["n_tokens"] != int(lengths[index]):
                raise ValueError("Story metadata and token offsets disagree")
            if not isinstance(row["id"], str) or not isinstance(row["norm_hash"], str):
                raise ValueError("Story id/norm_hash must be strings")
            if not row["norm_hash"] or not row["id"] or "\n" in row["id"] or "\r" in row["id"]:
                raise ValueError("Invalid story id/norm_hash")
            ids.append(row["id"])
            hashes.append(row["norm_hash"])
    if len(ids) != len(lengths) or len(set(ids)) != len(ids):
        raise ValueError("Missing or duplicate stable story IDs")
    unique, representatives, inverse, sizes = np.unique(
        hashes, return_index=True, return_inverse=True, return_counts=True)
    return ids, unique, representatives, inverse, sizes


def family_selection(inverse, selected, family_count, max_ranks=None):
    """Return selected family IDs and a report of partial-family exceptions."""
    sizes = np.bincount(inverse, minlength=family_count)
    kept = np.bincount(inverse[selected], minlength=family_count)
    bad = np.flatnonzero((kept != 0) & (kept != sizes))
    report = {"exception_count": len(bad), "exception_family_indices": bad[:100].tolist(),
              "examples_truncated": len(bad) > 100}
    if max_ranks is not None:
        minima = np.full(family_count, VOCAB_SIZE, dtype=np.int32)
        maxima = np.full(family_count, -1, dtype=np.int32)
        np.minimum.at(minima, inverse, max_ranks)
        np.maximum.at(maxima, inverse, max_ranks)
        differing = np.flatnonzero(minima != maxima)
        report.update(max_rank_exception_count=len(differing),
                      max_rank_exception_family_indices=differing[:100].tolist())
    return np.flatnonzero(kept), report


def family_cells(sizes, representative_lengths, selected, bins=50):
    """Return shared size/length cells and collapsed edges; exact-edge ties go right."""
    if len(selected) == 0:
        raise ValueError("No top-K families")
    quantiles = np.unique(np.quantile(representative_lengths[selected], np.linspace(0, 1, bins + 1)))
    interior = quantiles[1:-1]
    edges = [-np.inf, *interior.tolist(), np.inf]
    length_bins = np.searchsorted(interior, representative_lengths, side="right")
    buckets = np.searchsorted([2, 3, 6], sizes, side="right")
    return buckets * (len(interior) + 1) + length_bins, edges


def sample_families(cells, selected, token_totals, seed, tolerance=.01, max_attempts=20,
                    tag_component=None):
    """Draw exact cell family counts, deterministically retrying token mismatches up to 20."""
    target_tokens = int(token_totals[selected].sum())
    if target_tokens <= 0:
        raise ValueError("Family token total must be positive")
    targets = np.bincount(cells[selected], minlength=int(cells.max()) + 1)
    # Sort once; do not rescan millions of families for every cell and redraw.
    order = np.argsort(cells, kind="stable")
    boundaries = np.searchsorted(cells[order], np.arange(len(targets) + 1))
    pools = [(order[boundaries[cell]:boundaries[cell + 1]], int(count))
             for cell, count in enumerate(targets) if count]
    for pool, count in pools:
        if len(pool) < count:
            raise ValueError(f"Insufficient family cell: available={len(pool)} required={count}")
    last_residual = None
    for attempt in range(1, max_attempts + 1):
        entropy = [seed, attempt] if tag_component is None else [seed, attempt, tag_component]
        rng = np.random.default_rng(np.random.SeedSequence(entropy))
        chosen = np.sort(np.concatenate([rng.choice(pool, count, replace=False)
                                         for pool, count in pools]))
        last_residual = abs(int(token_totals[chosen].sum()) - target_tokens) / target_tokens
        if last_residual <= tolerance:
            return chosen, attempt
    raise ValueError(f"Token tolerance {tolerance} missed after {max_attempts} attempts; "
                     f"seed={seed} last_relative_difference={last_residual}")


def unique_family_counts(tokens, offsets, representatives, vocab_size=VOCAB_SIZE, eos=EOS):
    """Count one representative per family using bounded token blocks; return int64 counts."""
    counts = np.zeros(vocab_size, dtype=np.int64)
    for first in range(0, len(representatives), 8192):
        indices = representatives[first:first + 8192]
        pieces = [tokens[offsets[i]:offsets[i + 1]] for i in indices]
        counts += count_tokens(np.concatenate(pieces), vocab_size, eos)
    return counts


def ranking_sensitivity(tokens, offsets, representatives, primary_rank, k, raw_count=RAW_TRAIN_COUNT):
    """Return unique-family ranking overlap/retention at the frozen primary K."""
    counts = unique_family_counts(tokens, offsets, representatives)
    ranks = rank_tokens(counts)
    maxima = story_max_ranks(tokens, offsets, ranks)
    primary = (primary_rank >= 0) & (primary_rank < k)
    alternate = (ranks >= 0) & (ranks < k)
    overlap = int(np.count_nonzero(primary & alternate))
    retained = int(np.count_nonzero(maxima < k))
    return {"counting": "one representative (first source row) per norm_hash",
            "k": k, "topk_intersection": overlap, "topk_overlap_fraction": overlap / k,
            "retained_stories": retained, "retained_fraction_cleaned": retained / len(maxima),
            "retained_fraction_raw": retained / raw_count}


def split_summary(indices, lengths, inverse):
    """Return exposure, percentiles and within-subset duplicate statistics for story indices."""
    subset_lengths = lengths[indices]
    multiplicities = np.bincount(inverse[indices])
    positive = multiplicities[multiplicities > 0]
    values, counts = np.unique(positive, return_counts=True)
    tokens = int(subset_lengths.sum())
    return {"stories": len(indices), "unique_families": len(positive), "tokens": tokens,
            "effective_epochs_1b": 1_000_000_000 / tokens,
            "length_percentiles": dict(zip(("p0", "p10", "p25", "p50", "p75", "p90", "p99", "p100"),
                                           np.percentile(subset_lengths, [0, 10, 25, 50, 75, 90, 99, 100]).tolist(),
                                           strict=True)),
            "duplicate_excess_fraction": (len(indices) - len(positive)) / len(indices),
            "duplicate_story_fraction": int(positive[positive > 1].sum()) / len(indices),
            "multiplicity_histogram": {str(v): int(n) for v, n in zip(values, counts, strict=True)}}


def write_split(directory, name, indices, tokens, offsets, ids):
    """Publish original-order selected uint16 stories, N+1 int64 offsets and stable IDs."""
    indices = np.sort(indices)
    lengths = np.diff(offsets)[indices]
    derived_offsets = np.concatenate((np.zeros(1, dtype=np.int64), np.cumsum(lengths, dtype=np.int64)))
    with atomic_file(directory / f"{name}.bin", "wb") as stream:
        for first in range(0, len(indices), 8192):
            pieces = [tokens[offsets[i]:offsets[i + 1]] for i in indices[first:first + 8192]]
            np.concatenate(pieces).astype("<u2", copy=False).tofile(stream)
    save_array(directory / f"{name}_offsets.npy", derived_offsets)
    with atomic_file(directory / f"{name}_ids.txt") as stream:
        stream.writelines(ids[i] + "\n" for i in indices)


def source_identity(processed, manifest, tokenizer_spec):
    """Validate only cleaned train assets and pinned tokenizer; return source fingerprint."""
    if manifest["tokenizer"] != tokenizer_spec:
        raise ValueError("Pinned tokenizer differs from P004 manifest")
    inputs = {}
    for name in SOURCE_NAMES:
        actual = file_info(processed / name)
        if actual != manifest["outputs"].get(name):
            raise ValueError(f"Corrupt source asset: {name}")
        inputs[name] = actual
    return {"train_assets": inputs, "p004_fingerprint": manifest["fingerprint"],
            "tokenizer": tokenizer_spec}


def reusable(processed, manifest, fingerprint):
    """Return true only when inputs/parameters and every registered derived output match."""
    saved = manifest.get("derived_splits", {}).get("p007", {})
    return (saved.get("fingerprint") == fingerprint
            and EXPECTED_OUTPUTS <= saved.get("outputs", {}).keys()
            and all((processed / name).is_file()
                    and file_info(processed / name) == info == manifest["outputs"].get(name)
                    for name, info in saved.get("outputs", {}).items()))


def analyze(processed, tokenizer_spec, raw_count=RAW_TRAIN_COUNT, retention=.5,
            tag_component=None):
    """Analyze train-only assets; return report, arrays and split selections without writing."""
    tokens = np.memmap(processed / "train.bin", dtype="<u2", mode="r")
    offsets = np.load(processed / "train_offsets.npy", allow_pickle=False)
    counts = count_tokens(tokens)
    ranks = rank_tokens(counts)
    maxima = story_max_ranks(tokens, offsets, ranks)
    k, cdf = choose_k(maxima, raw_count=raw_count, retention=retention)
    lengths = np.diff(offsets)
    ids, hashes, representatives, inverse, sizes = read_families(processed / "stories_train.jsonl", lengths)
    topk = np.flatnonzero(maxima < k)
    families, consistency = family_selection(inverse, topk, len(hashes), maxima)
    for field in ("exception_family_indices", "max_rank_exception_family_indices"):
        consistency[field.replace("indices", "hashes")] = [str(hashes[i]) for i in consistency[field]]
    if consistency["exception_count"]:
        examples = [str(hashes[i]) for i in consistency["exception_family_indices"]]
        raise ValueError(f"Partial top-K norm_hash families: {json.dumps(consistency)} hashes={examples}")
    cells, edges = family_cells(sizes, lengths[representatives], families)
    totals = np.zeros(len(hashes), dtype=np.int64)
    np.add.at(totals, inverse, lengths)
    selections = {"train_topk": topk}
    summaries = {"train": split_summary(np.arange(len(lengths)), lengths, inverse),
                 "train_topk": split_summary(topk, lengths, inverse)}
    for seed in SEEDS:
        chosen, attempt = sample_families(cells, families, totals, seed, tag_component=tag_component)
        selected = np.flatnonzero(np.isin(inverse, chosen))
        name = f"train_random_s{seed}"
        selections[name] = selected
        summaries[name] = split_summary(selected, lengths, inverse) | {"seed": seed, "attempt": attempt,
            "cell_family_counts": np.bincount(cells[chosen], minlength=int(cells.max()) + 1).tolist()}
        summaries[name]["residual"] = residual(summaries[name], summaries["train_topk"])
    report = build_report(counts, ranks, maxima, k, cdf, summaries, consistency, cells,
                          families, edges, tokenizer_spec, raw_count, retention)
    report["unique_family_ranking_sensitivity"] = ranking_sensitivity(
        tokens, offsets, representatives, ranks, k, raw_count)
    arrays = {"token_counts.npy": counts, "token_rank.npy": ranks,
              "story_max_rank.npy": maxima, "retained_by_k.npy": cdf}
    return report, arrays, selections, (tokens, offsets, ids)


def residual(control, topk):
    """Return signed residual exposure and distribution differences against top-K."""
    result = {name: control[name] - topk[name] for name in ("stories", "unique_families", "tokens")}
    result["relative_token_difference"] = result["tokens"] / topk["tokens"]
    result["length_percentiles"] = {key: control["length_percentiles"][key] - value
                                    for key, value in topk["length_percentiles"].items()}
    result["multiplicity_histogram"] = {key: control["multiplicity_histogram"].get(key, 0)
                                        - topk["multiplicity_histogram"].get(key, 0)
                                        for key in sorted(control["multiplicity_histogram"].keys()
                                                          | topk["multiplicity_histogram"].keys())}
    return result


def build_report(counts, ranks, maxima, k, cdf, summaries, consistency, cells,
                 families, edges, tokenizer_spec, raw_count, retention=.5):
    """Build JSON-safe primary policy report with pinned decoded top tokens and K curve."""
    tokenizer = AutoTokenizer.from_pretrained(tokenizer_spec["name"], revision=tokenizer_spec["revision"])
    if len(tokenizer) != VOCAB_SIZE or tokenizer.eos_token_id != EOS:
        raise ValueError("Tokenizer vocabulary/EOS differs from pinned contract")
    order = np.argsort(ranks)
    top20 = [int(i) for i in order if counts[i] > 0][:20]
    membership = np.flatnonzero((ranks >= 0) & (ranks < k)).astype("<i4")
    retained = summaries["train_topk"]
    return {"schema_version": SCHEMA_VERSION, "k": k, "k_policy": "minimal K meeting raw retention floor",
            "raw_train_stories": raw_count, "cleaned_train_stories": len(maxima),
            "raw_retention_floor": retention_floor(raw_count, retention),
            "retained_fraction_raw": retained["stories"] / raw_count,
            "retained_fraction_cleaned": retained["stories"] / len(maxima),
            "retained_tokens": retained["tokens"], "retained_unique_norm_hashes": retained["unique_families"],
            "retained_token_mass_fraction": retained["tokens"] / summaries["train"]["tokens"],
            "retained_by_k": {"file": "retained_by_k.npy", "index": "K=0..50256; count(max_rank < K)"},
            "k_curve": [{"k": point, "stories": int(cdf[point]),
                         "fraction_raw": int(cdf[point]) / raw_count,
                         "fraction_cleaned": int(cdf[point]) / len(maxima)}
                        for point in sorted({500, 1000, 1500, 2000, 3000, 5000, 10000, k})],
            "topk_membership_sha256": hashlib.sha256(membership.tobytes()).hexdigest(),
            "membership_hash_encoding": "sorted non-EOS token IDs as little-endian int32 bytes",
            "excluded_but_observed_tokens": int(np.count_nonzero((counts > 0) & (ranks >= k))),
            "unseen_tokens": int(np.count_nonzero(counts == 0)) - 1,
            "eos": {"id": EOS, "structural": True, "counted_in_k": False},
            "family_consistency": consistency, "splits": summaries,
            "control_matching": {"size_buckets": ["1", "2", "3-5", "6+"],
                "requested_length_bins": 50, "effective_length_bins": len(edges) - 1,
                "length_edges": [None if not np.isfinite(v) else v for v in edges],
                "outer_edges": ["-infinity", "+infinity"], "edge_ties": "right",
                "representative": "first source row per norm_hash", "overlap_with_topk": "allowed",
                "token_tolerance": .01, "max_attempts": 20, "rng": "SeedSequence([seed, attempt])",
                "target_cell_family_counts": np.bincount(cells[families], minlength=int(cells.max()) + 1).tolist()},
            "tokenizer": tokenizer_spec,
            "top20_tokens": [{"id": i, "count": int(counts[i]), "decoded": tokenizer.decode([i])} for i in top20]}


def stage_outputs(staging, report, arrays, selections, assets, report_name='filter_report.json'):
    """Write analysis assets in staging; return file identities without canonical publication."""
    for name, array in arrays.items():
        save_array(staging / name, array)
    for name, indices in selections.items():
        write_split(staging, name, indices, *assets)
    write_json(staging / report_name, report)
    return {path.name: file_info(path) for path in staging.iterdir()}


def filter_data(processed, tokenizer_spec, apply=False, raw_count=RAW_TRAIN_COUNT,
                retention=None, tag=None):
    """Validate source and plan dry-run, or atomically publish all derived assets manifest-last."""
    if retention is not None or tag is not None:
        from tinystories.retention import filter_retention

        return filter_retention(processed, tokenizer_spec, apply, raw_count, retention, tag)
    processed = Path(processed)
    manifest = read_json(processed / "manifest.json")
    source = source_identity(processed, manifest, tokenizer_spec)
    parameters = {"schema_version": SCHEMA_VERSION, "raw_train_stories": raw_count,
                  "seeds": list(SEEDS), "length_bins": 50, "token_tolerance": .01,
                  "max_attempts": 20, "token_budget": 1_000_000_000}
    fingerprint = config_hash({"source": source, "parameters": parameters})
    if reusable(processed, manifest, fingerprint):
        return {"status": "skip", "fingerprint": fingerprint}
    if not apply:
        saved = manifest.get("derived_splits", {}).get("p007")
        if saved is not None and (not EXPECTED_OUTPUTS <= saved.get("outputs", {}).keys()
                                  or not EXPECTED_OUTPUTS <= manifest["outputs"].keys()
                                  or any(not (processed / name).is_file()
                                         for name in EXPECTED_OUTPUTS)):
            raise ValueError("Incomplete P007 output inventory; use --apply to rebuild")
        return {"status": "dry_run", "source": source, "parameters": parameters,
                "fingerprint": fingerprint, "action": "analyze train and publish top-K plus five family controls"}
    report, arrays, selections, assets = analyze(processed, tokenizer_spec, raw_count)
    report.update(source=source, parameters=parameters, fingerprint=fingerprint)
    with tempfile.TemporaryDirectory(prefix=".p007_", dir=processed) as temporary:
        staging = Path(temporary)
        outputs = stage_outputs(staging, report, arrays, selections, assets)
        registration = {"fingerprint": fingerprint, "source": source, "parameters": parameters,
                        "k": report["k"], "splits": report["splits"], "outputs": outputs}
        for name in sorted(outputs):
            os.replace(staging / name, processed / name)
        manifest["outputs"].update(outputs)
        manifest.setdefault("derived_splits", {})["p007"] = registration
        write_json(processed / "manifest.json", manifest)
    return {"status": "done", "fingerprint": fingerprint, "k": report["k"]}


def main(argv=None):
    """Parse filtering CLI args; return zero after read-only planning or --apply publication."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=DEFAULT_CONFIG)
    parser.add_argument("--apply", action="store_true")
    parser.add_argument("--retention", type=float)
    parser.add_argument("--tag")
    args = parser.parse_args(argv)
    if (args.retention is None) != (args.tag is None):
        parser.error('--retention and --tag must be supplied together')
    config = load_data_config(args.config)
    if args.apply:
        configure_cache()
    print(json.dumps(filter_data(get_paths().processed, config["tokenizer"], args.apply,
                                 retention=args.retention, tag=args.tag), sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
