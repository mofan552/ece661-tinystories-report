"""Streaming V1 preparation. CLI defaults to dry run; publish with --apply."""

import argparse
import hashlib
import json
import multiprocessing as mp
import pickle
import shutil
from collections import Counter, deque
from concurrent.futures import ProcessPoolExecutor
from contextlib import ExitStack
from itertools import islice
from pathlib import Path

import numpy as np
import yaml

from tinystories.io_utils import atomic_file, config_hash, file_info, read_json, write_json
from tinystories.paths import configure_cache, get_paths

SPLITS = ("train", "dev", "val")
SOURCE_FILES = ("TinyStories-train.txt", "TinyStories-valid.txt")
DEFAULT_CONFIG = Path(__file__).parents[1] / "configs/data.yaml"
PREP_SCHEMA_VERSION = 1
_TOKENIZER = None


def normalized_hash(text):
    """Return SHA1 of lowercased, whitespace-collapsed text for grouping/splitting."""
    return hashlib.sha1(" ".join(text.lower().split()).encode("utf-8")).hexdigest()


def iter_stories(lines):
    """Yield nonempty original bodies from lines, removing delimiter lines only."""
    body = []
    for line in lines:
        if line.strip() == "<|endoftext|>":
            text = "".join(body)
            if text.strip():
                yield text
            body = []
        else:
            body.append(line)
    text = "".join(body)
    if text.strip():
        yield text


def source_stories(path):
    """Stream original story bodies from UTF-8 path, preserving newline bytes."""
    with Path(path).open(encoding="utf-8", newline="") as stream:
        yield from iter_stories(stream)


def write_story(stream, split, index, text, source_id):
    """Write one stable split record to stream; return its normalized hash."""
    digest = normalized_hash(text)
    row = {"id": f"{split}-{index:08d}", "text": text,
           "norm_hash": digest, "source_id": source_id}
    stream.write(json.dumps(row, ensure_ascii=False) + "\n")
    return digest


def split_sources(train_path, val_path, output):
    """Clean train against val, group-hash split dev, and return dedup counts."""
    output = Path(output)
    counters = {name: Counter() for name in SPLITS}
    pool = Counter()
    dropped = 0
    with ExitStack() as stack:
        streams = {s: stack.enter_context(atomic_file(output / f"split_{s}.jsonl")) for s in SPLITS}
        raw_ids = stack.enter_context(atomic_file(output / "train_raw_ids.txt"))
        counts = Counter()
        for index, text in enumerate(source_stories(val_path)):
            digest = write_story(streams["val"], "val", index, text, f"val-{index:08d}")
            counters["val"][digest] += 1
        for index, text in enumerate(source_stories(train_path)):
            source_id = f"train-{index:08d}"
            raw_ids.write(source_id + "\n")
            digest = normalized_hash(text)
            pool[digest] += 1
            if digest in counters["val"]:
                dropped += 1
                continue
            split = "dev" if int(digest, 16) % 100 == 0 else "train"
            write_story(streams[split], split, counts[split], text, source_id)
            counters[split][digest] += 1
            counts[split] += 1
    return dedup_report(counters, pool, dropped)


def dedup_report(counters, pool, dropped):
    """Return duplicate excess counts and hash-overlap counts from split counters."""
    report = {f"{s}_duplicates": sum(c.values()) - len(c) for s, c in counters.items()}
    report.update({
        "train_pool_stories": sum(pool.values()),
        "train_pool_duplicates": sum(pool.values()) - len(pool),
        "train_pool_val_overlap": len(pool.keys() & counters["val"].keys()),
        "train_val_overlap": len(counters["train"].keys() & counters["val"].keys()),
        "train_dev_overlap": len(counters["train"].keys() & counters["dev"].keys()),
        "dev_val_overlap": len(counters["dev"].keys() & counters["val"].keys()),
        "train_dropped_val_matches": dropped,
    })
    return report


def json_batches(path, batch_size=256):
    """Yield bounded batches of decoded JSONL story records from path."""
    with Path(path).open(encoding="utf-8") as stream:
        while batch := list(islice(stream, batch_size)):
            yield [json.loads(line) for line in batch]


def encode_batch(tokenizer, rows):
    """Return (rows, encoded IDs) for a tokenizer, appending exactly one EOS each."""
    encoded = tokenizer([row["text"] for row in rows], add_special_tokens=False,
                        truncation=False, return_attention_mask=False)["input_ids"]
    encoded = [ids + [tokenizer.eos_token_id] for ids in encoded]
    if any(any(token < 0 or token >= 50257 for token in ids) for ids in encoded):
        raise ValueError("Token ID outside the fixed GPT-Neo vocabulary")
    return rows, encoded


def init_tokenizer(tokenizer):
    """Assign the parent-validated, picklable tokenizer in a worker; return nothing."""
    global _TOKENIZER
    _TOKENIZER = tokenizer


def worker_encode(rows):
    """Encode rows with this worker's initialized tokenizer and return token lists."""
    return encode_batch(_TOKENIZER, rows)


def encoded_batches(source, tokenizer, workers, tokenizer_spec):
    """Yield ordered token batches via one process or a pinned-tokenizer pool."""
    if workers < 1:
        raise ValueError("workers must be positive")
    if workers == 1:
        for rows in json_batches(source):
            yield encode_batch(tokenizer, rows)
    else:
        # Validate serialization before starting processes; executor startup failures
        # propagate as BrokenProcessPool instead of Pool's endless respawn loop.
        pickle.dumps(tokenizer)
        context = mp.get_context("spawn")
        with ProcessPoolExecutor(workers, mp_context=context, initializer=init_tokenizer,
                                 initargs=(tokenizer,)) as pool:
            pending = deque()
            try:
                for rows in json_batches(source):
                    pending.append(pool.submit(worker_encode, rows))
                    if len(pending) >= workers * 2:
                        yield pending.popleft().result()
                while pending:
                    yield pending.popleft().result()
            except Exception as error:
                for future in pending:
                    future.cancel()
                raise RuntimeError(f"Tokenizer worker failed: {error}") from error


def save_array(path, value):
    """Atomically publish NumPy value to path without implicit suffix changes."""
    with atomic_file(path, "wb") as stream:
        np.save(stream, value, allow_pickle=False)


def tokenize_split(source, output, split, tokenizer, workers=1, tokenizer_spec=None):
    """Publish story JSONL, uint16 stream and N+1 int64 offsets; return statistics."""
    output = Path(output)
    offsets = [0]
    lengths = []
    with atomic_file(output / f"{split}.bin", "wb") as binary:
        with atomic_file(output / f"stories_{split}.jsonl") as stories:
            for rows, batches in encoded_batches(source, tokenizer, workers, tokenizer_spec):
                for row, ids in zip(rows, batches, strict=True):
                    np.asarray(ids, dtype="<u2").tofile(binary)
                    lengths.append(len(ids))
                    offsets.append(offsets[-1] + len(ids))
                    row["n_tokens"] = len(ids)
                    stories.write(json.dumps(row, ensure_ascii=False) + "\n")
    save_array(output / f"{split}_offsets.npy", np.asarray(offsets, dtype=np.int64))
    percentiles = np.percentile(lengths, [50, 90, 99]).tolist() if lengths else [None] * 3
    return {"stories": len(lengths), "tokens": offsets[-1],
            "length_percentiles": dict(zip(("p50", "p90", "p99"), percentiles, strict=True))}


def eval_coordinates(token_count, count=2048, length=512, seed=661):
    """Return fixed int64 (start, length) rows, leaving one shifted target token."""
    if token_count <= length:
        return np.empty((0, 2), dtype=np.int64)
    starts = np.random.default_rng(seed).integers(0, token_count - length, size=count)
    return np.column_stack((starts, np.full(count, length))).astype(np.int64)


def load_data_config(path):
    """Read pipeline YAML and reject floating dataset/tokenizer revisions."""
    config = yaml.safe_load(Path(path).read_text())
    for name in ("dataset", "tokenizer"):
        revision = config[name]["revision"]
        if len(revision) != 40 or any(char not in "0123456789abcdef" for char in revision):
            raise ValueError(f"{name}.revision must be a full immutable SHA")
    if config["tokenizer"]["vocab_size"] != 50257:
        raise ValueError("P004 requires the complete 50257-token vocabulary")
    if config["normalization"] != "lowercase_whitespace_v1":
        raise ValueError("Unsupported normalization version")
    for name in ("eval_windows", "sequence_length"):
        if not isinstance(config[name], int) or config[name] <= 0:
            raise ValueError(f"{name} must be a positive integer")
    return config


def valid_stage(path, fingerprint, force=False):
    """Return saved metadata only when fingerprints and all output hashes match."""
    if force or not path.exists():
        return None
    meta = read_json(path)
    if meta["fingerprint"] != fingerprint:
        raise ValueError(f"Stale {path.name}: inputs/config differ; use --force --apply")
    for name, info in meta["outputs"].items():
        target = path.parent / name
        if not target.exists() or file_info(target) != info:
            raise ValueError(f"Incomplete/corrupt asset {name}; use --force --apply")
    return meta


def stage_record(path, fingerprint, names, **fields):
    """Publish stage metadata with output hashes and return the resulting record."""
    record = {"fingerprint": fingerprint, "outputs": {
        name: file_info(path.parent / name) for name in names}, **fields}
    write_json(path, record)
    return record


def download_sources(paths, config, force=False):
    """Download pinned V1 files atomically and record their sizes and digests."""
    from huggingface_hub import hf_hub_download

    marker = paths.raw / "download.json"
    fingerprint = prep_fingerprint({}, config["dataset"])
    if valid_stage(marker, fingerprint, force):
        return
    for name in SOURCE_FILES:
        cached = hf_hub_download(config["dataset"]["name"], name, repo_type="dataset",
                                 revision=config["dataset"]["revision"],
                                 force_download=force)
        with open(cached, "rb") as source, atomic_file(paths.raw / name, "wb") as target:
            shutil.copyfileobj(source, target)
    stage_record(marker, fingerprint, SOURCE_FILES, prep_schema_version=PREP_SCHEMA_VERSION)


def prep_fingerprint(inputs, config):
    """Hash stage inputs/relevant config/schema, independent of Git provenance."""
    return config_hash({"inputs": inputs, "config": config,
                        "prep_schema_version": PREP_SCHEMA_VERSION})


def stage_fingerprints(inputs, config):
    """Return split/token/manifest identities from their relevant preprocessing inputs."""
    split = prep_fingerprint(inputs, {"normalization": config["normalization"]})
    tokens = prep_fingerprint({"split": split}, {key: config[key] for key in
                              ("tokenizer", "eval_windows", "sequence_length", "seed")})
    return split, tokens, prep_fingerprint(inputs, config)


def refingerprint(paths, config, apply=False):
    """Verify old output hashes, then optionally migrate stage/manifest metadata only."""
    manifest_path = paths.processed / "manifest.json"
    manifest = read_json(manifest_path)
    if manifest["config_hash"] != config_hash(config):
        raise ValueError("Refingerprint config differs from producing config")
    inputs = {name: file_info(paths.raw / name) for name in SOURCE_FILES}
    if inputs != manifest["source_files"]:
        raise ValueError("Refingerprint source files differ from manifest")
    for name, expected in manifest["outputs"].items():
        if file_info(paths.processed / name) != expected:
            raise ValueError(f"Refingerprint corrupt asset: {name}")
    fingerprints = stage_fingerprints(inputs, config)
    stages = {}
    for name, fingerprint in zip(("split_meta.json", "tokenize_meta.json"), fingerprints):
        stages[name] = read_json(paths.processed / name) | {
            "fingerprint": fingerprint, "prep_schema_version": PREP_SCHEMA_VERSION}
    download_path = paths.raw / "download.json"
    download = read_json(download_path) if download_path.exists() else None
    if download is not None:
        if download["outputs"] != inputs:
            raise ValueError("Refingerprint download hashes differ from source files")
        download = download | {"fingerprint": prep_fingerprint({}, config["dataset"]),
                               "prep_schema_version": PREP_SCHEMA_VERSION}
    migrated = manifest | {"fingerprint": fingerprints[2],
                           "prep_schema_version": PREP_SCHEMA_VERSION}
    if apply:
        if download is not None:
            write_json(download_path, download)
        for name, metadata in stages.items():
            write_json(paths.processed / name, metadata)
        migrated["outputs"] = {name: file_info(paths.processed / name)
                               for name in manifest["outputs"]}
        write_json(manifest_path, migrated)
    return migrated


def prepare_splits(paths, fingerprint, force):
    """Build or validate deterministic split assets and return their metadata."""
    marker = paths.processed / "split_meta.json"
    existing = valid_stage(marker, fingerprint, force)
    if existing:
        return existing
    report = split_sources(*(paths.raw / name for name in SOURCE_FILES), paths.processed)
    names = [f"split_{s}.jsonl" for s in SPLITS] + ["train_raw_ids.txt"]
    return stage_record(marker, fingerprint, names, dedup=report,
                        prep_schema_version=PREP_SCHEMA_VERSION)


def prepare_tokens(paths, config, fingerprint, workers, force):
    """Build or validate token/per-story/evaluation assets and return metadata."""
    from transformers import AutoTokenizer

    marker = paths.processed / "tokenize_meta.json"
    existing = valid_stage(marker, fingerprint, force)
    if existing:
        return existing
    spec = config["tokenizer"]
    tokenizer = AutoTokenizer.from_pretrained(spec["name"], revision=spec["revision"])
    if len(tokenizer) != 50257 or tokenizer.eos_token_id != 50256:
        raise ValueError("Tokenizer vocabulary/EOS mismatch")
    stats, names = {}, []
    for split in SPLITS:
        stats[split] = tokenize_split(paths.processed / f"split_{split}.jsonl",
                                     paths.processed, split, tokenizer, workers, spec)
        names.extend([f"{split}.bin", f"{split}_offsets.npy", f"stories_{split}.jsonl"])
        if split in ("dev", "val"):
            coordinates = eval_coordinates(stats[split]["tokens"], config["eval_windows"],
                                            config["sequence_length"], config["seed"])
            if len(coordinates) == 0:
                raise ValueError(f"{split} has too few tokens for held-out windows")
            save_array(paths.processed / f"eval_windows_{split}.npy", coordinates)
            names.append(f"eval_windows_{split}.npy")
    return stage_record(marker, fingerprint, names, splits=stats,
                        prep_schema_version=PREP_SCHEMA_VERSION)


def prepare(paths, config, git_sha, workers=1, force=False, step="prepare"):
    """Execute authorized preprocessing steps; return manifest/stage metadata."""
    configure_cache()
    if step == "refingerprint":
        return refingerprint(paths, config, apply=True)
    if step in ("download", "prepare"):
        download_sources(paths, config, force)
    if step == "download":
        return read_json(paths.raw / "download.json")
    inputs = {name: file_info(paths.raw / name) for name in SOURCE_FILES}
    split_fp, token_fp, fingerprint = stage_fingerprints(inputs, config)
    manifest = paths.processed / "manifest.json"
    if step in ("prepare", "manifest") and (existing := valid_stage(manifest, fingerprint, force)):
        return existing
    splits = prepare_splits(paths, split_fp, force)
    if step in ("split", "dedup"):
        return splits
    tokens = prepare_tokens(paths, config, token_fp, workers, force)
    if step == "tokenize":
        return tokens
    names = list(splits["outputs"]) + list(tokens["outputs"])
    names.extend(["split_meta.json", "tokenize_meta.json"])
    return stage_record(manifest, fingerprint, names, source_files=inputs,
                        config_hash=config_hash(config), config=config, git_sha=git_sha,
                        tokenizer=config["tokenizer"], splits=tokens["splits"], dedup=splits["dedup"],
                        prep_schema_version=PREP_SCHEMA_VERSION)


def main(argv=None):
    """Parse CLI argv; dry run by default and return success after explicit apply."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=DEFAULT_CONFIG)
    parser.add_argument("--step", choices=("prepare", "download", "split", "dedup", "tokenize", "manifest", "refingerprint"), default="prepare")
    parser.add_argument("--git-sha", default="unknown")
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args(argv)
    config = load_data_config(args.config)
    if not args.apply:
        if args.step == "refingerprint":
            refingerprint(get_paths(), config)
        print(json.dumps({"dry_run": True, "step": args.step, "root": str(get_paths().root),
                          "config_hash": config_hash(config)}))
        return 0
    if args.workers < 1:
        parser.error("--workers must be positive")
    result = prepare(get_paths(), config, args.git_sha, args.workers, args.force, args.step)
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
