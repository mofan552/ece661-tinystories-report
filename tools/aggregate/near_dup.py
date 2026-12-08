"""Measure training-set retention and validation loss for near-duplicate stories."""

import argparse
import fcntl
import hashlib
import json
import math
import os
import re
import zlib
from collections import defaultdict
from contextlib import contextmanager
from pathlib import Path
from statistics import mean

import numpy as np
from tools.aggregate.inference import SEEDS, paired
from tools.aggregate.io import csv_rows, sha256
from tools.aggregate.work_checks import KS, ROOT, planned_runs, publish_csv, read_inputs

from tinystories.io_utils import atomic_file, read_json, write_json

THRESHOLDS = (0.5, 0.7, 0.8, 0.9)
PRIMARY = 0.8
SHINGLE = 5
NUM_PERM, BANDS, ROWS = 256, 64, 4
PRIME = 4294967311
STATUS = "post hoc, unregistered"
N_SHARDS = 64
RNG = np.random.default_rng(661)
A = RNG.integers(1, 2**31, NUM_PERM, dtype=np.uint64)
B = RNG.integers(0, 2**31, NUM_PERM, dtype=np.uint64)
STATS = ("mean", "ci95_low", "ci95_high", "ci90_low", "ci90_high", "p", "practical")


def words(text):
    """Return the normalized word sequence of a story."""
    return re.findall(r"[a-z0-9]+(?:'[a-z]+)?", text.lower())


def shingles(text):
    """Return CRC32 word shingles, taking one whole shingle for a short story."""
    tokens = words(text)
    if not tokens:
        return set()
    return {zlib.crc32(" ".join(tokens[i:i + SHINGLE]).encode())
            for i in range(max(1, len(tokens) - SHINGLE + 1))}


def signature(hashes):
    """Return the 256 permutation minima of a nonempty shingle collection."""
    h = np.fromiter(hashes, dtype=np.uint64, count=len(hashes))
    return ((np.outer(h, A) + B) % PRIME).min(axis=0)


def band_keys(hashes):
    """Yield indexed little-endian band keys for a nonempty shingle set."""
    for j, band in enumerate(signature(hashes).astype("<u8", copy=False).reshape(BANDS, ROWS)):
        yield j, band.tobytes()


def shard_lines(path, index, n_shards):
    """Yield complete raw lines starting within the specified half-open byte range."""
    if not 0 <= index < n_shards:
        raise ValueError("Invalid shard index or shard count")
    size = path.stat().st_size
    start, end = size * index // n_shards, size * (index + 1) // n_shards
    with path.open("rb") as stream:
        if start:
            stream.seek(start - 1)
            if stream.read(1) != b"\n":
                stream.readline()
        while stream.tell() < end:
            yield stream.readline()


def index_validation(path):
    """Build validation IDs, shingle sets and band postings in JSONL order."""
    ids, sets, postings = [], [], defaultdict(list)
    for i, line in enumerate(shard_lines(path, 0, 1)):
        row = json.loads(line)
        ids.append(row["id"])
        hashes = shingles(row["text"])
        sets.append(hashes)
        if hashes:
            for key in band_keys(hashes):
                postings[key].append(i)
    if len(set(ids)) != len(ids):
        raise ValueError("Duplicate validation ID")
    return ids, sets, postings


def match_story(hashes, sets, postings):
    """Return verified validation matches and number of distinct LSH candidates."""
    candidates = {i for key in band_keys(hashes) for i in postings.get(key, ())}
    matches = []
    for i in sorted(candidates):
        common = len(hashes & sets[i])
        score = common / (len(hashes) + len(sets[i]) - common)
        if score >= THRESHOLDS[0]:
            matches.append((i, score))
    return matches, len(candidates)


@contextmanager
def output_lock(directory):
    """Serialize publication into a directory across retrying processes; release on exit."""
    directory.mkdir(parents=True, exist_ok=True)
    # A writable file descriptor also supports exclusive locks on shared NFS mounts.
    with (directory / ".publish.lock").open("a+b") as lock:
        fcntl.flock(lock.fileno(), fcntl.LOCK_EX)
        yield


def completed_shard(path, train, val_hash, index, n_shards):
    """Check whether the two shard artifacts cover the same immutable source bytes."""
    sidecar = path.with_suffix(".json")
    if not (path.exists() and sidecar.exists()):
        return False
    meta = read_json(sidecar)
    digest = hashlib.sha256()
    for line in shard_lines(train, index, n_shards):
        digest.update(line)
    expected = dict(index=index, n_shards=n_shards, val_sha256=val_hash, status=STATUS,
                    pairs_sha256=sha256(path), train_range_sha256=digest.hexdigest())
    if any(meta.get(k) != v for k, v in expected.items()):
        raise ValueError(f"Incompatible completed shard at {path}; use a fresh output directory")
    return True


def shard(index, n_shards, train_path, val_path, out_dir):
    """Scan a training byte range against validation and publish pairs and counters."""
    path = out_dir / f"shard_{index:03d}.npz"
    sidecar = path.with_suffix(".json")
    val_hash = sha256(val_path)
    if completed_shard(path, train_path, val_hash, index, n_shards):
        return
    ids, sets, postings = index_validation(val_path)
    digest = hashlib.sha256()
    meta = dict(index=index, n_shards=n_shards, train_read=0, train_empty=0,
                val_empty=sum(not s for s in sets), candidates_checked=0, pairs_kept=0,
                first_train_id=None, last_train_id=None, val_sha256=val_hash, status=STATUS)
    trains, vals, scores = [], [], []
    for line in shard_lines(train_path, index, n_shards):
        digest.update(line)
        row = json.loads(line)
        train_id = row["id"]
        if not meta["train_read"]:
            meta["first_train_id"] = train_id
        meta["last_train_id"] = train_id
        meta["train_read"] += 1
        hashes = shingles(row["text"])
        if not hashes:
            meta["train_empty"] += 1
            continue
        matches, checked = match_story(hashes, sets, postings)
        meta["candidates_checked"] += checked
        for i, score in matches:
            trains.append(train_id)
            vals.append(ids[i])
            scores.append(score)
    with output_lock(out_dir):
        if completed_shard(path, train_path, val_hash, index, n_shards):
            return
        with atomic_file(path, "wb") as stream:
            np.savez(stream, train_id=np.asarray(trains, dtype=str), val_id=np.asarray(vals, dtype=str),
                     jaccard=np.asarray(scores, dtype=np.float64), status=STATUS)
        write_json(sidecar, dict(meta, pairs_kept=len(scores), train_range_sha256=digest.hexdigest(),
                                 pairs_sha256=sha256(path)))


def range_identity(train, index, all_train_ids):
    """Stream the source range, reject repeated IDs, and return its IDs and identity."""
    ids = set()
    first = last = None
    digest = hashlib.sha256()
    for line in shard_lines(train, index, N_SHARDS):
        digest.update(line)
        last = json.loads(line)["id"]
        if last in all_train_ids or last in ids:
            raise ValueError(f"Duplicate train ID {last}")
        ids.add(last)
        if first is None:
            first = last
    all_train_ids.update(ids)
    return ids, dict(train_read=len(ids), first_train_id=first, last_train_id=last,
                     train_range_sha256=digest.hexdigest())


def load_shard(path, ids, val_indices, expected):
    """Check provenance, counters and every recorded pair against its source shard."""
    meta = read_json(path.with_suffix(".json"))
    if any(meta.get(k) != v or k not in meta for k, v in expected.items()):
        raise ValueError(f"Shard metadata mismatch: {path}")
    with np.load(path, allow_pickle=False) as data:
        train, val, scores = (data[k] for k in ("train_id", "val_id", "jaccard"))
        if (data["status"].item() != STATUS or train.dtype.kind != "U" or val.dtype.kind != "U"
                or scores.dtype != np.float64 or scores.ndim != 1
                or train.shape != scores.shape or val.shape != scores.shape
                or not np.all((scores >= THRESHOLDS[0]) & (scores <= 1))):
            raise ValueError(f"Invalid pair arrays: {path}")
    checked, empty = meta["candidates_checked"], meta["train_empty"]
    counts = (checked, empty, meta["pairs_kept"], meta["train_read"], meta["val_empty"])
    if (any(type(x) is not int or x < 0 for x in counts) or empty > len(ids)
            or not len(scores) <= checked <= (len(ids) - empty) * (len(val_indices) - meta["val_empty"])
            or meta["pairs_kept"] != len(scores)):
        raise ValueError(f"Invalid shard counts: {path}")
    pairs = []
    seen = set()
    for train_id, val_id, score in zip(train.tolist(), val.tolist(), scores.tolist(), strict=True):
        if train_id not in ids or val_id not in val_indices or (train_id, val_id) in seen:
            raise ValueError(f"Invalid or duplicate train ID/validation pair: {train_id}, {val_id}")
        seen.add((train_id, val_id))
        pairs.append((train_id, val_indices[val_id], score))
    return pairs, meta


def collect_pairs(directory, train, val, val_indices):
    """Validate all shard artifacts, reconcile coverage and return pairs, IDs and counters."""
    stems = {f"shard_{i:03d}" for i in range(N_SHARDS)}
    for suffix in (".npz", ".json"):
        if {p.stem for p in directory.glob("*" + suffix)} != stems:
            raise ValueError(f"Missing or unexpected shard {suffix} in {directory}")
    val_ids, val_empty = set(), 0
    for line in shard_lines(val, 0, 1):
        row = json.loads(line)
        if row["id"] in val_ids:
            raise ValueError("Duplicate validation ID")
        val_ids.add(row["id"])
        val_empty += not words(row["text"])
    if val_ids != val_indices.keys():
        raise ValueError("Extract validation IDs differ from validation JSONL")
    expected = dict(n_shards=N_SHARDS, status=STATUS, val_sha256=sha256(val), val_empty=val_empty)
    totals = dict.fromkeys(("train_read", "train_empty", "candidates_checked", "pairs_kept"), 0)
    pairs, train_ids = [], set()
    for index in range(N_SHARDS):
        path = directory / f"shard_{index:03d}.npz"
        ids, identity = range_identity(train, index, train_ids)
        batch, meta = load_shard(path, ids, val_indices, dict(expected, **identity, index=index,
                                                             pairs_sha256=sha256(path)))
        pairs.extend(batch)
        for field in totals:
            totals[field] += meta[field]
    with train.open("rb") as stream:
        if totals["train_read"] != sum(1 for _ in stream):
            raise ValueError("Shard coverage differs from training line count")
    return pairs, train_ids, dict(totals, val_read=len(val_ids), val_empty=val_empty)


def split_masks(ts_root, runs, train_ids, pair_ids):
    """Read each actual training split once and return pair membership masks and input paths."""
    by_split, masks, paths = {}, {}, set()
    for (tag, arm, seed), name in runs.items():
        record = ts_root / "runs" / name / "run.json"
        split = read_json(record)["train_split"]
        suffix = "" if tag == "r50" else "_" + tag
        expected = {"full": "train", "rand": f"train_random{suffix}_s{seed}",
                    "topk": f"train_topk{suffix}"}[arm]
        if split != expected:
            raise ValueError(f"Unexpected train_split {split} for {name}, expected {expected}")
        if split not in by_split:
            if split == "train":
                mask = np.ones(len(pair_ids), dtype=bool)
            else:
                path = ts_root / "data/processed" / (split + "_ids.txt")
                with path.open() as stream:
                    selected = {line.rstrip("\r\n") for line in stream}
                if not selected <= train_ids:
                    raise ValueError(f"Unknown train ID in {path}")
                mask = np.fromiter((i in selected for i in pair_ids), dtype=bool, count=len(pair_ids))
                paths.add(path)
            by_split[split] = mask
        masks[tag, arm, seed] = by_split[split]
        paths.add(record)
    return masks, paths


def group_masks(ranks, tag):
    """Yield each distinct fixed or own cutoff with the two corresponding group masks."""
    for k in dict.fromkeys((KS["r50"], KS[tag])):
        yield "common_only", k, ranks < k
        yield "rare_containing", k, ranks >= k


def retention_rows(threshold, tag, metric, k, group, val_index, above, masks):
    """Compute pair-weighted retention by seed, arm means and paired differences."""
    selected = above & group[val_index]
    total = int(selected.sum())
    base = dict(threshold=threshold, tag=tag, metric=metric, k=k,
                n_val_flagged=len(np.unique(val_index[selected])), n_neardup_total=total,
                n_neardup_kept=None, kept_share=None, ci95_low=None, ci95_high=None,
                status=STATUS, note="" if total else "empty")
    shares = defaultdict(dict)
    for (run_tag, arm, seed), membership in masks.items():
        if ("r50" if arm == "full" else run_tag) != tag:
            continue
        kept = int(np.count_nonzero(selected & membership))
        share = kept / total if total else None
        if total:
            shares[arm][seed] = share
        yield dict(base, row_type="seed", arm=arm, seed=seed, n_neardup_kept=kept, kept_share=share)
    for arm in ("topk", "rand"):
        yield dict(base, row_type="seed_mean", arm=arm, seed=None,
                   kept_share=mean(shares[arm].values()) if total else None)
    stats = paired(shares["topk"], shares["rand"])
    yield dict(base, row_type="paired", arm="topk-rand", seed=None, kept_share=stats["mean"],
               ci95_low=stats["ci95_low"], ci95_high=stats["ci95_high"])


def contrast_rows(threshold, tag, group, metric, k, flagged, counts, sums):
    """Yield paired seed inference on all, unflagged and flagged target-weighted means."""
    all_stories = np.ones(len(group), dtype=bool)
    arms = [("topk-rand", (tag, "topk"), (tag, "rand"))]
    if tag == "r50":
        arms.append(("rand-full", (tag, "rand"), ("r100", "full")))
    for variant, subset in (("all", all_stories), ("exclude_flagged", ~flagged), ("flagged_only", flagged)):
        mask = group & subset
        targets = int(counts[mask].sum())
        for name, left, right in arms:
            stats = dict.fromkeys(STATS)
            if targets:
                values = [{s: float(sums[*arm, s][mask].sum(dtype=np.float64) / targets)
                           for s in SEEDS} for arm in (left, right)]
                result = paired(*values)
                stats = {field: result[field] for field in STATS}
            yield dict(threshold=threshold, contrast=f"{tag} {name}", metric=metric, k=k,
                       variant=variant, n_stories=int(mask.sum()), n_targets=targets, **stats,
                       status=STATUS, note="" if targets else "empty")


def tables(ids, ranks, counts, sums, pairs, masks):
    """Build the three output tables from aligned validation arrays and verified pairs."""
    index = np.fromiter((i for _, i, _ in pairs), dtype=np.intp)
    scores = np.fromiter((s for _, _, s in pairs), dtype=np.float64)
    maxima = np.zeros(len(ids))
    np.maximum.at(maxima, index, scores)
    flags = [dict(val_id=story, max_jaccard=float(maxima[i]), story_max_rank=int(ranks[i]),
                  group_5598="common_only" if ranks[i] < KS["r50"] else "rare_containing",
                  status=STATUS) for i, story in enumerate(ids)]
    retained, contrasts = [], []
    for t in THRESHOLDS:
        above = scores >= t
        for row, count in zip(flags, np.bincount(index[above], minlength=len(ids)), strict=True):
            row[f"n_train_neardup_{t}"] = int(count)
        for tag in KS:
            groups = list(group_masks(ranks, tag))
            for metric, k, group in groups:
                retained.extend(retention_rows(t, tag, metric, k, group, index, above, masks))
            for metric, k, group in [("overall", None, np.ones(len(ids), dtype=bool)), *groups]:
                contrasts.extend(contrast_rows(t, tag, group, metric, k, maxima >= t, counts, sums))
    return flags, retained, contrasts


def reconcile(directory, contrasts):
    """Require matching all-story point estimates for every available reference metric."""
    observed = {(r["contrast"], r["metric"], r["k"]): r["mean"] for r in contrasts
                if r["threshold"] == PRIMARY and r["variant"] == "all"}
    for name in ("own_k", "bootstrap"):
        expected = {key for key in observed if (key[0].endswith("topk-rand") and
                    (name == "bootstrap" or key[2] is not None))
                    or (name == "bootstrap" and key[2] is None)}
        checked = set()
        for row in csv_rows(directory / (name + ".csv")):
            contrast = row["tag"] + " topk-rand" if name == "own_k" else row["contrast"]
            key = (contrast, row["metric"], int(row["k"]) if row["k"] else None)
            if key in expected:
                value = row["mean" if name == "own_k" else "point_estimate"]
                actual = observed[key]
                if not (actual is None and value == "") and (
                        actual is None or not math.isclose(actual, float(value), abs_tol=1e-9, rel_tol=0)):
                    raise ValueError(f"{name} point estimate mismatch: {key}")
                checked.add(key)
        if missing := expected - checked:
            raise ValueError(f"{name} missing point estimates: {sorted(map(str, missing))}")


def aggregate(pairs_dir, extract_dir, ts_root, out, overwrite=False):
    """Validate source coverage and paired estimates, then publish CSVs and summary last."""
    marker = out / "summary.json"
    if marker.exists() and not overwrite:
        raise FileExistsError(f"Aggregate already exists at {marker}")
    runs = planned_runs()
    ranks, counts, sums, _, extracts = read_inputs(extract_dir, runs)
    with np.load(extracts[0], allow_pickle=False) as data:
        ids = data["story_ids"].tolist()
    if len(set(ids)) != len(ids) or not ids:
        raise ValueError("Duplicate or missing extract story IDs")
    val_indices = {s: i for i, s in enumerate(ids)}
    processed = ts_root / "data/processed"
    train, val = (processed / f"stories_{split}.jsonl" for split in ("train", "val"))
    pairs, train_ids, totals = collect_pairs(pairs_dir, train, val, val_indices)
    masks, inputs = split_masks(ts_root, runs, train_ids, [p[0] for p in pairs])
    flags, retained, contrasts = tables(ids, ranks, counts, sums, pairs, masks)
    reference = Path(os.environ.get("TS_CODE_DIR", ROOT)) / "key-results/s25_work_checks"
    reconcile(reference, contrasts)
    inputs.update([train, val, *extracts, reference / "own_k.csv", reference / "bootstrap.csv"])
    summary = dict(primary=PRIMARY, thresholds=THRESHOLDS, status=STATUS, counts=totals,
                   pairs_dir=str(pairs_dir), extract_dir=str(extract_dir),
                   inputs=[dict(path=str(p), sha256=sha256(p)) for p in sorted(inputs)],
                   retained=[r for r in retained if r["threshold"] == PRIMARY and r["row_type"] != "seed"],
                   contrasts=[r for r in contrasts if r["threshold"] == PRIMARY])
    with output_lock(out):
        if marker.exists() and not overwrite:
            raise FileExistsError(f"Aggregate already exists at {marker}")
        marker.unlink(missing_ok=True)
        for name, rows in (("val_flags", flags), ("retained", retained), ("contrasts", contrasts)):
            publish_csv(out / (name + ".csv"), rows)
        write_json(marker, summary)


def main(argv=None):
    """Parse shard or aggregate CLI arguments and execute the selected stage."""
    parser = argparse.ArgumentParser(description=__doc__)
    stages = parser.add_subparsers(required=True)
    scan = stages.add_parser("shard")
    scan.set_defaults(action=shard)
    scan.add_argument("--index", required=True, type=int)
    scan.add_argument("--n-shards", required=True, type=int)
    merge = stages.add_parser("aggregate")
    merge.set_defaults(action=aggregate)
    merge.add_argument("--overwrite", action="store_true")
    for sub, options in ((scan, {"train": "train_path", "val": "val_path", "out": "out_dir"}),
                         (merge, {"pairs": "pairs_dir", "extract": "extract_dir",
                                  "ts-root": "ts_root", "out": "out"})):
        for flag, dest in options.items():
            sub.add_argument("--" + flag, dest=dest, required=True, type=Path)
    args = vars(parser.parse_args(argv))
    action = args.pop("action")
    action(**args)


if __name__ == "__main__":
    main()
