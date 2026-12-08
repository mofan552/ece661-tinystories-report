"""Extract verified story totals and run paired post hoc retention checks."""

import argparse
import csv
import os
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
for directory in (ROOT, ROOT / "code/main"):
    if str(directory) not in sys.path:
        sys.path.insert(0, str(directory))

from tools.aggregate.inference import SEEDS, paired  # noqa: E402
from tools.aggregate.io import csv_rows, sha256  # noqa: E402

from tinystories.eval.token_loss import STORY_GROUPS, load_cache  # noqa: E402
from tinystories.io_utils import atomic_file, read_json, write_json  # noqa: E402

KS = {"r50": 5598, "r75": 8222, "r90": 12087}
STATUS = "post hoc, unregistered"
HASH_FIELDS = ("init_weight_sha256", "init_device", "init_hash_source")


def planned_runs():
    """Return the run IDs indexed by retention tag, condition and training seed."""
    runs = {("r100", "full", s): f"exp-20261109-ref-s{s}" for s in SEEDS}
    for tag in KS:
        date, suffix = ("20261110", "") if tag == "r50" else ("20261116", "_" + tag)
        for condition in ("topk", "rand"):
            for s in SEEDS:
                runs[tag, condition, s] = f"exp-{date}-ref-{condition}{suffix}-s{s}"
    return runs


def extract(run_id, cache, train_dir, out):
    """Publish an NPZ and provenance sidecar for one completed run; return nothing."""
    sidecar = out.with_suffix(".json")
    if out.is_file() and sidecar.is_file() and read_json(sidecar)["run_id"] == run_id:
        print(f"skip {run_id}")
        return
    train = train_dir / "run.json"
    record = read_json(train)
    if record.get("run_id") != run_id or record.get("status") != "done":
        raise ValueError(f"Expected run_id {run_id} with status done in {train}")
    data = load_cache(cache)
    ids = data["story_ids"]
    for field in ("group_sums", "group_counts"):
        a = data[field]
        if a.shape != (len(ids), 4) or not np.isfinite(a).all() or (a < 0).any():
            raise ValueError(f"{run_id}: invalid {field}")
    if data["group_counts"].dtype.kind not in "iu":
        raise ValueError(f"{run_id}: non-integer group_counts")
    counts = data["group_counts"].sum(axis=1, dtype=np.int64)
    metadata = {key: record[key] for key in ("run_id", "seed")}
    metadata.update({field: record.get(field) for field in HASH_FIELDS})
    metadata.update(cache_manifest_sha256=sha256(cache / "manifest.json"),
                    run_json_sha256=sha256(train), n_stories=len(ids),
                    total_targets=int(counts.sum()), status=STATUS)
    out.parent.mkdir(parents=True, exist_ok=True)
    temporary = out.with_suffix(".tmp.npz")
    try:
        np.savez(temporary, story_ids=ids, story_max_rank=data["story_max_rank"].astype("int64"),
                 story_sum=data["group_sums"].sum(axis=1, dtype=np.float64),
                 story_count=counts, status=STATUS)
        os.replace(temporary, out)
    finally:
        temporary.unlink(missing_ok=True)
    write_json(sidecar, metadata)


def read_inputs(directory, runs):
    """Validate all planned extracts and return shared ranks/counts, sums, hashes and paths."""
    expected = set(runs.values())
    for suffix in (".npz", ".json"):
        observed = {p.stem for p in directory.glob("*" + suffix)}
        if observed != expected:
            raise ValueError(f"{suffix}: missing {sorted(expected-observed)}, extra {sorted(observed-expected)}")
    reference = None
    sums, hashes, paths = {}, [], []
    for key, name in runs.items():
        path = directory / (name + ".npz")
        sidecar = path.with_suffix(".json")
        meta = read_json(sidecar)
        tag, condition, seed = key
        if (meta["run_id"], meta["seed"]) != (name, seed):
            raise ValueError(f"Sidecar identity mismatch: {name}")
        with np.load(path, allow_pickle=False) as data:
            ids, ranks, counts = (data[f] for f in ("story_ids", "story_max_rank", "story_count"))
            losses = data["story_sum"]
        if (ids.ndim != 1 or any(a.shape != ids.shape for a in (ranks, counts, losses))
                or counts.dtype.kind not in "iu" or (counts < 0).any()
                or not np.isfinite(losses).all() or (losses < 0).any()):
            raise ValueError(f"Invalid story totals: {name}")
        current = (ids, ranks, counts)
        if reference is None:
            reference = current
        elif not all(np.array_equal(a, b) for a, b in zip(current, reference, strict=True)):
            raise ValueError(f"Story IDs, ranks or target counts differ: {name}")
        sums[key] = losses
        hashes.append(dict(run_id=name, tag=tag, condition=condition, seed=seed,
                           **{f: meta.get(f) for f in HASH_FIELDS}, status=STATUS))
        paths.extend((path, sidecar))
    return reference[1], reference[2], sums, hashes, paths


def metric_groups(ranks, counts, sums):
    """Index story masks, target totals and run-level NLLs by metric and cutoff."""
    groups = {("overall", None): np.ones(len(ranks), dtype=bool)}
    for k in KS.values():
        groups["common_only", k] = ranks < k
        groups["rare_containing", k] = ranks >= k
    result = {}
    for group, mask in groups.items():
        targets = int(counts[mask].sum())
        if not targets:
            raise ValueError(f"No targets in group {group}")
        means = {key: float(loss[mask].sum(dtype=np.float64) / targets) for key, loss in sums.items()}
        result[group] = (mask, targets, means)
    return result


def reconcile(path, runs, groups):
    """Compare the complete published CSV with fixed-cutoff NLLs and return difference rows."""
    remaining = {name: key for key, name in runs.items() if key[0] in KS}
    rows = []
    for row in csv_rows(path):
        name = row["run_id"]
        if name not in remaining:
            raise ValueError(f"Duplicate or unexpected published run: {name}")
        key = remaining.pop(name)
        for metric in ("overall", *STORY_GROUPS):
            k = None if metric == "overall" else KS["r50"]
            observed = groups[metric, k][2][key]
            published = float(row[metric + "_nll"])
            if not np.isfinite(published):
                raise ValueError(f"Invalid published {metric} for {name}")
            rows.append(dict(run_id=name, metric=metric, recomputed=observed, published=published,
                             abs_diff=abs(observed - published), status=STATUS))
    if remaining:
        raise ValueError(f"Missing published runs: {sorted(remaining)}")
    return rows


def paired_means(means, left, right):
    """Return paired inference for two (tag, condition) tuples from the group mean map."""
    return paired({s: means[*left, s] for s in SEEDS}, {s: means[*right, s] for s in SEEDS})


def own_k(groups):
    """Return the paired contrasts for each retention tag, cutoff and story group."""
    rows = []
    for tag, own in KS.items():
        for k in KS.values():
            for metric in STORY_GROUPS:
                mask, targets, means = groups[metric, k]
                stats = paired_means(means, (tag, "topk"), (tag, "rand"))
                stats["paired_status"] = stats.pop("status")
                rows.append(dict(tag=tag, k=k, k_is_own=k == own, metric=metric,
                                 n_stories=int(mask.sum()), n_targets=targets, **stats, status=STATUS))
    return rows


def contrast_specs():
    """Yield contrast name, left/right cohorts, metric, cutoff and requested cutoff basis."""
    for tag, own in KS.items():
        pair = (f"{tag} topk-rand", (tag, "topk"), (tag, "rand"))
        yield (*pair, "overall", None, "overall")
        for basis, k in (("fixed", KS["r50"]), ("own", own)):
            for metric in STORY_GROUPS:
                yield (*pair, metric, k, basis)
    yield ("r50 rand-full", ("r50", "rand"), ("r100", "full"), "overall", None, "overall")


def bootstrap_samples(counts, groups, sums, specs, resamples, seed):
    """Return paired story-only and two-stage replicate means using shared multinomial draws."""
    stories, nseeds = len(counts), len(SEEDS)
    result = np.full((len(specs), 2, resamples), np.nan)
    rng, rng2 = np.random.default_rng(seed), np.random.default_rng(seed + 1)
    blocks = []
    for i, (_, left, right, metric, k, _) in enumerate(specs):
        mask = groups[metric, k][0]
        # The aligned run counts are identical, so both sides have the same denominator.
        columns = [sums[*left, s][mask] - sums[*right, s][mask] for s in SEEDS]
        blocks.append((i, mask, np.column_stack([counts[mask], *columns])))
    for first in range(0, resamples, 500):
        size = min(500, resamples - first)
        weights = np.empty((size, stories), dtype=np.float64)
        for row in weights:
            row[:] = np.bincount(rng.integers(stories, size=stories), minlength=stories)
        seeds = rng2.integers(nseeds, size=(size, nseeds))
        for i, mask, matrix in blocks:
            totals = weights[:, mask] @ matrix
            denom = totals[:, :1]
            ratios = np.divide(totals[:, 1:], denom, where=denom > 0,
                               out=np.full((size, nseeds), np.nan))
            result[i, 0, first:first+size] = ratios.mean(axis=1)
            result[i, 1, first:first+size] = np.take_along_axis(ratios, seeds, axis=1).mean(axis=1)
    return result


def bootstrap(counts, groups, sums, resamples, seed):
    """Return point estimates and paired, story-only and two-stage interval rows."""
    specs = list(contrast_specs())
    samples = bootstrap_samples(counts, groups, sums, specs, resamples, seed)
    rows = []
    for spec, (story, two) in zip(specs, samples, strict=True):
        name, left, right, metric, k, basis = spec
        t = paired_means(groups[metric, k][2], left, right)
        valid = np.isfinite(story)
        if valid.sum() < 2:
            raise ValueError(f"Fewer than two defined bootstrap draws: {name} {metric} {k}")
        low, high = np.percentile(story[valid], [2.5, 97.5])
        low2, high2 = np.percentile(two[valid], [2.5, 97.5])
        rows.append(dict(contrast=name, metric=metric, k=k, cutoff_basis=basis,
                         point_estimate=t["mean"], story_ci95_low=low, story_ci95_high=high,
                         story_sd=story[valid].std(ddof=1), twostage_ci95_low=low2,
                         twostage_ci95_high=high2, paired_t_ci95_low=t["ci95_low"],
                         paired_t_ci95_high=t["ci95_high"], resamples=resamples, seed=seed,
                         defined_resamples=int(valid.sum()), status=STATUS))
    return rows


def hash_summary(rows):
    """Summarize recorded hashes within each seed and across the r50 random runs."""
    cohorts = {seed: [r for r in rows if r["seed"] == seed] for seed in SEEDS}
    cohorts["all"] = [r for r in rows if (r["tag"], r["condition"]) == ("r50", "rand")]
    summary = []
    for seed, cohort in cohorts.items():
        missing = sorted(r["run_id"] for r in cohort if r["init_weight_sha256"] is None)
        n_with_hash = len(cohort) - len(missing)
        n_distinct = len({r["init_weight_sha256"] for r in cohort if r["init_weight_sha256"] is not None})
        summary.append(dict(seed=seed, n_runs=len(cohort), n_with_hash=n_with_hash,
                            n_distinct_hashes=n_distinct, all_recorded_equal=n_with_hash >= 2 and n_distinct == 1,
                            missing_hash_run_ids=";".join(missing),
                            all_distinct=(n_with_hash == n_distinct == len(SEEDS)) if seed == "all" else "",
                            status=STATUS))
    return summary


def publish_csv(path, rows):
    """Atomically publish a nonempty sequence of uniform row dictionaries to path."""
    with atomic_file(path) as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)


def aggregate(inputs, per_run_csv, out, resamples=10000, seed=661, overwrite=False):
    """Validate extracts and published NLLs, then publish all tables and the summary marker."""
    marker = out / "summary.json"
    if marker.exists() and not overwrite:
        raise ValueError(f"{marker} already exists; use --overwrite")
    if resamples < 2 or seed < 0:
        raise ValueError("Require at least two resamples and a nonnegative seed")
    runs = planned_runs()
    ranks, counts, sums, hashes, paths = read_inputs(inputs, runs)
    groups = metric_groups(ranks, counts, sums)
    comparison = reconcile(per_run_csv, runs, groups)
    if overwrite:
        marker.unlink(missing_ok=True)
    publish_csv(out / "reconciliation.csv", comparison)
    maximum = max(r["abs_diff"] for r in comparison)
    if maximum > 2e-5:
        raise ValueError(f"Reconciliation max abs_diff {maximum} exceeds 2e-5")
    tables = dict(own_k=own_k(groups), bootstrap=bootstrap(counts, groups, sums, resamples, seed),
                  init_hash=hashes, init_hash_summary=hash_summary(hashes))
    for name, rows in tables.items():
        publish_csv(out / (name + ".csv"), rows)
    provenance = [{"path": str(path.resolve()), "sha256": sha256(path)} for path in (*paths, per_run_csv)]
    write_json(marker, dict(status=STATUS, inputs=provenance, reconciliation_max_abs_diff=maximum,
                            parameters=dict(ks=KS, resamples=resamples, seed=seed), **tables))


def main(argv=None):
    """Parse optional CLI arguments and run extract or aggregate; errors exit nonzero."""
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(required=True)
    ex = subs.add_parser("extract")
    ex.set_defaults(action=extract)
    ex.add_argument("--run-id", required=True)
    ag = subs.add_parser("aggregate")
    ag.set_defaults(action=aggregate)
    for sub, names in ((ex, ("cache", "train-dir", "out")), (ag, ("inputs", "per-run-csv", "out"))):
        for name in names:
            sub.add_argument("--" + name, required=True, type=Path)
    ag.add_argument("--resamples", type=int, default=10000)
    ag.add_argument("--seed", type=int, default=661)
    ag.add_argument("--overwrite", action="store_true")
    options = vars(parser.parse_args(argv))
    action = options.pop("action")
    try:
        action(**options)
    except (OSError, ValueError, KeyError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
