"""Check MinHash-LSH maxima by exhaustive Jaccard search on a fixed validation sample."""

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from tools.aggregate.near_dup import (
    N_SHARDS,
    STATUS,
    atomic_file,
    completed_shard,
    csv_rows,
    output_lock,
    publish_csv,
    range_identity,
    read_json,
    sha256,
    shard_lines,
    shingles,
    write_json,
)

SAMPLE = 2000
SAMPLE_SEED = 661
CUTOFFS = {"n_ge_03": 0.3, "n_ge_05": 0.5, "n_ge_08": 0.8}


def sample_indices(val_path):
    """Return sorted, zero-based validation line indices with a stable byte encoding."""
    with val_path.open("rb") as stream:
        population = sum(1 for _ in stream)
    rng = np.random.default_rng(SAMPLE_SEED)
    return np.sort(rng.choice(population, SAMPLE, replace=False)).astype("<i8")


def build_sample(val_path, indices):
    """Build sample IDs, shingle vocabulary, incidence matrix and per-story set sizes."""
    selected = set(indices.tolist())
    ids, sets, vocab = [], [], {}
    for index, line in enumerate(shard_lines(val_path, 0, 1)):
        if index in selected:
            row = json.loads(line)
            hashes = shingles(row["text"])
            ids.append(row["id"])
            sets.append(hashes)
            for item in hashes:
                vocab.setdefault(item, len(vocab))
    if len(set(ids)) != len(indices):
        raise ValueError("Missing or duplicate sampled validation ID")
    matrix = np.zeros((len(vocab), len(ids)), dtype=np.uint8)
    for column, hashes in enumerate(sets):
        matrix[[vocab[item] for item in hashes], column] = 1
    return np.asarray(ids, dtype=str), vocab, matrix, np.array([len(items) for items in sets])


def jaccards(train_set, vocab, matrix, val_sizes):
    """Return exact Jaccard scores against the sample, including zero for empty sets."""
    rows = [vocab[item] for item in train_set if item in vocab]
    if not rows:
        return np.zeros(len(val_sizes))
    intersections = matrix[rows].sum(axis=0, dtype=np.int32)
    return intersections / (len(train_set) + val_sizes - intersections)


def scan(lines, sample, meta):
    """Reduce training lines to maxima and counts, recording coverage in meta."""
    ids, vocab, matrix, sizes = sample
    maxima = np.zeros(len(ids))
    winners = np.full(len(ids), "", dtype=object)
    counts = {key: np.zeros(len(ids), dtype=np.int64) for key in CUTOFFS}
    digest = hashlib.sha256()
    meta.update(train_read=0, train_empty=0, first_train_id=None, last_train_id=None,
                val_empty=int(np.count_nonzero(sizes == 0)))
    for line in lines:
        digest.update(line)
        row = json.loads(line)
        if meta["train_read"] == 0:
            meta["first_train_id"] = row["id"]
            winners.fill(row["id"])
        meta["last_train_id"] = row["id"]
        meta["train_read"] += 1
        train_set = shingles(row["text"])
        if not train_set:
            meta["train_empty"] += 1
            continue
        scores = jaccards(train_set, vocab, matrix, sizes)
        improved = scores > maxima
        winners[improved] = row["id"]
        maxima[improved] = scores[improved]
        for key, threshold in CUTOFFS.items():
            counts[key] += scores >= threshold
    meta["train_range_sha256"] = digest.hexdigest()
    return dict(val_id=ids, max_jaccard=maxima, argmax_train_id=winners.astype(str), **counts)


def reusable(path, train, meta):
    """Check both artifact and source hashes, including the chosen validation indices."""
    if not completed_shard(path, train, meta["val_sha256"], meta["index"], meta["n_shards"]):
        return False
    if read_json(path.with_suffix(".json"))["sample_indices_sha256"] != meta["sample_indices_sha256"]:
        raise ValueError(f"Incompatible sample at {path}")
    return True


def shard(index, n_shards, train_path, val_path, out_dir):
    """Score one training byte range and atomically publish the arrays and sidecar."""
    path = out_dir / f"exact_{index:03d}.npz"
    indices = sample_indices(val_path)
    meta = dict(index=index, n_shards=n_shards, status=STATUS, val_sha256=sha256(val_path),
                sample_indices_sha256=hashlib.sha256(indices.tobytes()).hexdigest())
    if reusable(path, train_path, meta):
        return
    arrays = scan(shard_lines(train_path, index, n_shards), build_sample(val_path, indices), meta)
    with output_lock(out_dir):
        if reusable(path, train_path, meta):
            return
        with atomic_file(path, "wb") as stream:
            np.savez(stream, **arrays)
        write_json(path.with_suffix(".json"), dict(meta, pairs_sha256=sha256(path)))


def collect(pairs_dir, train_path):
    """Validate shard identities and coverage, then reduce arrays in training-file order."""
    paths = [pairs_dir / f"exact_{i:03d}.npz" for i in range(N_SHARDS)]
    for suffix in (".json", ".npz"):
        if set(pairs_dir.glob("*" + suffix)) != {path.with_suffix(suffix) for path in paths}:
            raise ValueError(f"Missing or unexpected shard {suffix} in {pairs_dir}")
    train_ids = set()
    total_read = 0
    common = read_json(paths[0].with_suffix(".json"))
    for index, path in enumerate(paths):
        meta = read_json(path.with_suffix(".json"))
        _, coverage = range_identity(train_path, index, train_ids)
        expected = dict(coverage, index=index, n_shards=N_SHARDS, status=STATUS,
                        pairs_sha256=sha256(path))
        expected.update({key: common[key] for key in ("sample_indices_sha256", "val_sha256", "val_empty")})
        if any(meta.get(key) != value for key, value in expected.items()):
            raise ValueError(f"Shard metadata mismatch at {path}")
        with np.load(path, allow_pickle=False) as data:
            ids = data["val_id"]
            if index == 0:
                if ids.shape != (SAMPLE,) or len(set(ids)) != SAMPLE:
                    raise ValueError("Invalid sampled validation IDs")
                sample_ids = ids
                maxima = np.zeros(SAMPLE)
                winners = np.full(SAMPLE, "", dtype=object)
                counts = {key: np.zeros(SAMPLE, dtype=np.int64) for key in CUTOFFS}
            if not np.array_equal(ids, sample_ids):
                raise ValueError(f"Sample IDs differ at {path}")
            scores = data["max_jaccard"]
            improved = scores > maxima
            if total_read == 0 and meta["train_read"]:
                improved.fill(True)
            winners[improved] = data["argmax_train_id"][improved]
            maxima[improved] = scores[improved]
            for key in CUTOFFS:
                counts[key] += data[key]
        total_read += meta["train_read"]
    with train_path.open("rb") as stream:
        if total_read != sum(1 for _ in stream):
            raise ValueError("Shard coverage differs from training line count")
    return sample_ids, maxima, winners, counts


def lsh_maxima(path, sample_ids):
    """Return LSH maxima for the sample in validation order, requiring one flag per ID."""
    selected = set(sample_ids)
    found = {}
    for row in csv_rows(path):
        val_id = row["val_id"]
        if val_id in selected:
            score = float(row["max_jaccard"])
            if val_id in found or not 0 <= score <= 1:
                raise ValueError(f"Invalid or duplicate LSH flag for {val_id}")
            found[val_id] = score
    if found.keys() != selected:
        raise ValueError(f"Missing LSH flags for {sorted(selected - found.keys())}")
    return np.array([found[val_id] for val_id in sample_ids])


def aggregate(pairs_dir, lsh_flags_csv, train_path, out, overwrite=False):
    """Join exact and LSH maxima, publish sample rows, and report threshold agreement."""
    marker = out / "exact_summary.json"
    if marker.exists() and not overwrite:
        raise FileExistsError(marker)
    ids, maxima, winners, counts = collect(pairs_dir, train_path)
    lsh = lsh_maxima(lsh_flags_csv, ids)
    rows = [dict(val_id=val_id, max_jaccard=float(maxima[i]), argmax_train_id=winners[i],
                 **{key: int(values[i]) for key, values in counts.items()},
                 lsh_max_jaccard=float(lsh[i])) for i, val_id in enumerate(ids)]
    misses = [row for row in rows if row["max_jaccard"] >= 0.5
              and abs(row["max_jaccard"] - row["lsh_max_jaccard"]) > 1e-12]
    quantiles = np.quantile(maxima, [0, .5, .9, .99, 1]).tolist()
    summary = dict(status=STATUS, sample_size=len(ids), sample_seed=SAMPLE_SEED,
                   max_jaccard_quantiles=dict(zip(("min", "p50", "p90", "p99", "max"), quantiles, strict=True)),
                   sampled_stories_ge={str(t): int(np.sum(maxima >= t)) for t in CUTOFFS.values()},
                   training_pairs_ge={str(t): int(counts[k].sum()) for k, t in CUTOFFS.items()},
                   agreement=not misses, misses=misses)
    with output_lock(out):
        if marker.exists() and not overwrite:
            raise FileExistsError(marker)
        marker.unlink(missing_ok=True)
        publish_csv(out / "exact_sample.csv", rows)
        write_json(marker, summary)


def main(argv=None):
    """Dispatch CLI arguments to the shard or aggregate stage."""
    parser = argparse.ArgumentParser(description=__doc__)
    stages = parser.add_subparsers(required=True)
    search = stages.add_parser("shard")
    search.set_defaults(action=shard)
    search.add_argument("--index", required=True, type=int)
    search.add_argument("--n-shards", required=True, type=int)
    merge = stages.add_parser("aggregate")
    merge.set_defaults(action=aggregate)
    merge.add_argument("--overwrite", action="store_true")
    for stage, paths in ((search, {"train": "train_path", "val": "val_path", "out": "out_dir"}),
                         (merge, {"pairs": "pairs_dir", "lsh-flags": "lsh_flags_csv",
                                  "train": "train_path", "out": "out"})):
        for flag, dest in paths.items():
            stage.add_argument("--" + flag, dest=dest, required=True, type=Path)
    args = vars(parser.parse_args(argv))
    action = args.pop("action")
    action(**args)


if __name__ == "__main__":
    main()
