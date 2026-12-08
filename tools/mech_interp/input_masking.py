"""Evaluate common targets on the original, deletion and substitution E3 windows."""

import argparse
import os
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from tools.mech_interp import checked_cache, read_rows, write_rows
from tools.mech_interp.group_decomposition import paired_interval

from tinystories.eval.generate import REGISTRY, ROOT, load_model, load_yaml, locked, model_identity
from tinystories.eval.token_loss import prepare_job, score_batch
from tinystories.filtering import SEEDS
from tinystories.io_utils import atomic_file, config_hash, read_json, write_json
from tinystories.paths import get_paths

BATCH = 32
REPLACEMENT_ID = 1517
REPLACEMENT_TEXT = " thing"
PLACEBO_BAND = 500
CLASSES = ("before", "d1_cont", "d1_other", "d2", "d3_16", "d17p")
Q_CLASSES = tuple(f"{g}_q" for g in CLASSES)
Q_GROUPS = {g: (g,) for g in Q_CLASSES} | {"after_q": Q_CLASSES[1:]}
RARE_COVERAGE = ("excluded_tokens_in_windows", "excluded_fragments_in_windows", "excluded_fragment_share")
Q_CONDITIONS = ("O", "Q")
CONDITIONS = ("O", "P", "S")
GROUPS = {name: (name,) for name in CLASSES} | {
    "after": CLASSES[1:], "d1": CLASSES[1:3], "all_common": CLASSES}
MODELS = {f"{prefix}-s{seed}": (arm, seed) for arm, prefix in (
    ("topk", "exp-20261110-ref-topk"), ("rand", "exp-20261110-ref-rand"),
    ("full", "exp-20261109-ref")) for seed in SEEDS}
DECOMP = "key-results/p014_mech_interp/decomposition/means.csv"
E3_TARGETS = "key-results/p007_vocab_filtering/e3_rare_containing_targets.csv"
DTYPES = {"story_index": "int32", "position": "int32", "class_code": "int8",
          **{f"nll_{c}": "float32" for c in CONDITIONS}, "cache_nll": "float16"}


def vocab_masks(ranks, counts, policy):
    """Return common and excluded vocab masks from the frozen ranks, counts and policy."""
    non_eos = np.arange(len(ranks)) != policy["eos"]
    common = (ranks >= 0) & (ranks < policy["k"]) & non_eos
    excluded = (ranks >= policy["k"]) & non_eos
    if not excluded[(counts == 0) & non_eos].all():
        raise ValueError("Unseen non-EOS type is not excluded")
    return common, excluded


def check_replacement(tokenizer, common):
    """Check the pinned token against the loaded tokenizer and common mask; return None."""
    if (not 0 <= REPLACEMENT_ID < len(common) or not common[REPLACEMENT_ID]
            or tokenizer.decode([REPLACEMENT_ID]) != REPLACEMENT_TEXT):
        raise ValueError("Replacement ID must be common and decode to the registered text")


@dataclass
class Window:
    """Input sequences and aligned arrays for original targets j = 1..len(O)-1."""

    sequences: dict
    classes: np.ndarray
    newpos: np.ndarray
    kept: np.ndarray
    dropped: np.ndarray


def decoded_masks(tokenizer, size):
    """Decode each vocabulary ID once and return ASCII-initial and non-space-initial masks."""
    mask = np.zeros(size, dtype=bool)
    fragments = np.zeros(size, dtype=bool)
    for token in range(size):
        text = tokenizer.decode([token])
        mask[token] = bool(text) and ("A" <= text[0] <= "Z" or "a" <= text[0] <= "z")
        fragments[token] = not text.startswith(" ")
    return mask, fragments


def validate_window(w, excluded):
    """Check deletion, substitution and kept-target alignment for one window."""
    original = w.sequences["O"]
    deletion = w.sequences["P"] if "P" in w.sequences else w.sequences["Q"]
    masked = excluded[original]
    retained = original[~masked]
    if excluded[deletion].any() or not np.array_equal(deletion, retained):
        raise ValueError("C5: deletion must remove exactly the masked tokens")
    j = w.kept + 1
    pos = w.newpos[w.kept]
    if (np.any(pos < 1) or np.any(pos >= len(deletion))
            or not np.array_equal(pos, j - np.cumsum(masked[:-1])[w.kept])
            or not np.array_equal(deletion[pos], original[j])):
        raise ValueError("C5: deleted sequence target misaligned")
    if "S" in w.sequences:
        sub = w.sequences["S"]
        if (len(sub) != len(original) or not np.array_equal(sub[~masked], original[~masked])
                or not np.all(sub[masked] == REPLACEMENT_ID)):
            raise ValueError("C5: invalid substitution sequence")


def window(story, context, common, excluded, continuation, *, placebo=False):
    """Return aligned rare or placebo targets within the original context cap."""
    original = np.asarray(story[:context])
    outside = excluded[original]
    positions = np.arange(1, len(original))
    prior = np.cumsum(outside[:-1])
    newpos = positions - prior
    sequences = {"O": original}
    latest = np.maximum.accumulate(np.where(outside[:-1], positions - 1, -1))
    distance = positions - latest
    classes = np.select([prior == 0, (distance == 1) & continuation[original[1:]],
                         distance == 1, distance == 2, distance <= 16],
                        [0, 1, 2, 3, 4], default=5).astype(np.int8)
    sequences["Q" if placebo else "P"] = original[~outside]
    if not placebo:
        sequences["S"] = np.where(outside, REPLACEMENT_ID, original)
    classes[~common[original[1:]]] = -1
    kept = np.flatnonzero((classes >= 0) & (newpos >= 1))
    dropped = np.flatnonzero((classes >= 0) & (newpos == 0))
    w = Window(sequences, classes, newpos, kept, dropped)
    validate_window(w, excluded)
    return w


def batch_targets(model, batch, policy, offsets, cached):
    """Yield kept columns and forward-scored dropped O/cache pairs for each story."""
    conditions = batch[0][1].sequences.keys()
    losses = {c: score_batch(model, [w.sequences[c] for _, w in batch],
                             policy["eos"], policy["context_tokens"]) for c in conditions}
    for row, (i, w) in enumerate(batch):
        kept = w.kept
        columns = {"story_index": np.full(len(kept), i), "position": kept + 1,
                   "class_code": w.classes[kept], "cache_nll": cached[offsets[i] + kept]}
        for c in conditions:
            positions = w.newpos[kept] - 1 if c in ("P", "Q") else kept
            columns[f"nll_{c}"] = losses[c][row][positions]
        d = w.dropped
        yield columns, (w.classes[d], losses["O"][row][d], cached[offsets[i] + d])


def by_class(names, values):
    """Map a numeric array to its ordered class names for JSON."""
    return dict(zip(names, np.asarray(values).tolist(), strict=True))


def cache_diagnostics(original, cache, codes, names):
    """Compare fp32 original losses to aligned cached values in float64."""
    original, cache = original.astype(float), cache.astype(float)
    diff = np.abs(original - cache)
    check = dict(n_compared=len(diff), max_abs_diff=float(diff.max()) if len(diff) else None,
                 max_tolerance_excess=float((diff - (.001 * np.abs(cache) + .01)).max())
                 if len(diff) else None)
    for key, values in (("O_mean", original), ("cache_mean", cache)):
        check[key] = {name: float(values[codes == i].mean()) if (codes == i).any() else None
                      for i, name in enumerate(names)}
    return check


def summarize(targets, names, conditions, dropped, skipped_sums, missing, dropped_rows, skipped_rows):
    """Pool kept losses and reconstruct original totals from available dropped losses."""
    codes = targets["class_code"]
    counts = np.bincount(codes, minlength=len(names))
    sums = {c: by_class(names, np.bincount(codes, weights=targets[f"nll_{c}"], minlength=len(names)))
            for c in conditions}
    if dropped_rows:
        dc, original, cached = (np.concatenate(v) for v in zip(*dropped_rows, strict=True))
    else:
        dc, original, cached = np.empty(0, dtype=int), np.empty(0), np.empty(0)
    extra = skipped_sums + np.bincount(dc, weights=original, minlength=len(names))
    if skipped_rows:
        dc, original, cached = (np.concatenate(v) for v in zip((dc, original, cached), *skipped_rows, strict=True))
    c3 = {}
    before = codes == 0
    for c in conditions[1:]:
        delta = targets[f"nll_{c}"][before].astype(float) - targets["nll_O"][before]
        c3[c] = dict(max_abs_diff=float(np.abs(delta).max()) if len(delta) else None,
                     mean_diff=float(delta.mean()) if len(delta) else None)
    return dict(counts=by_class(names, counts), dropped=by_class(names, dropped), sums=sums,
                c1=cache_diagnostics(targets["nll_O"], targets["cache_nll"], codes, names), c3=c3,
                c1_dropped=cache_diagnostics(original, cached, dc, names),
                undropped_O_counts=by_class(names, counts + dropped - missing),
                undropped_O_sums=by_class(names, list(sums["O"].values()) + extra),
                undropped_O_complete=not missing.any())


def skipped_diagnostics(model, batch, policy, offsets, cached):
    """Compare original-only losses on skipped drops for C1, outside the condition means."""
    losses = score_batch(model, [w.sequences["O"] for _, w in batch],
                         policy["eos"], policy["context_tokens"])
    for (i, w), loss in zip(batch, losses, strict=True):
        d = w.dropped
        yield w.classes[d], loss[d], cached[offsets[i] + d]


def window_coverage(total, skipped, deleted, fragments, placebo):
    """Describe deletions among windows that contributed at least one kept target."""
    scored = total - skipped
    result = dict(stories_scored=scored, stories_skipped=skipped,
                  deleted_tokens_per_window=deleted / scored if scored else None)
    result["stories_common_only" if placebo else "stories_rare"] = total
    if not placebo:
        result.update(excluded_tokens_in_windows=deleted, excluded_fragments_in_windows=fragments,
                      excluded_fragment_share=fragments / deleted if deleted else None)
    return result


def collect(model, data, cache, policy, common, excluded, continuation, fragments, *, placebo=False):
    """Score one cohort and return its aligned columns, coverage and diagnostics."""
    indices = np.flatnonzero(data["story_group"] == (0 if placebo else 1))
    names, conditions = (Q_CLASSES, Q_CONDITIONS) if placebo else (CLASSES, CONDITIONS)
    dtypes = {k: v for k, v in DTYPES.items() if not placebo or k not in ("nll_P", "nll_S")}
    if placebo:
        dtypes["nll_Q"] = "float32"
    pieces = {key: [] for key in dtypes}
    skipped = deleted = fragment_count = 0
    dropped = np.zeros(len(names), dtype=np.int64)
    missing = np.zeros_like(dropped)
    skipped_sums = np.zeros(len(names))
    dropped_rows, skipped_rows = [], []
    for first in range(0, len(indices), BATCH):
        batch, skipped_drops = [], []
        for i in indices[first:first + BATCH]:
            w = window(data["stories"][i], policy["context_tokens"], common, excluded,
                       continuation, placebo=placebo)
            dropped += np.bincount(w.classes[w.dropped], minlength=len(names))
            if len(w.kept):
                tokens = w.sequences["O"]
                removed = tokens[excluded[tokens]]
                deleted += len(removed)
                if not placebo:
                    fragment_count += int(fragments[removed].sum())
                batch.append((i, w))
                continue
            skipped += 1
            if len(w.dropped):
                skipped_drops.append((i, w))
                code = w.classes[w.dropped[0]]
                if placebo:
                    missing[code] += 1
                elif len(w.dropped) == 1 and cache["group_counts"][i, 0] == 1:
                    skipped_sums[code] += cache["group_sums"][i, 0]
                else:
                    raise ValueError("Skipped window differs from the E3 common-target count")
        if skipped_drops:
            skipped_rows.extend(skipped_diagnostics(model, skipped_drops, policy, data["offsets"], cache["nll"]))
        if batch:
            for row, dropped_row in batch_targets(model, batch, policy, data["offsets"], cache["nll"]):
                if len(dropped_row[0]):
                    dropped_rows.append(dropped_row)
                for key, values in row.items():
                    pieces[key].append(values.astype(dtypes[key], copy=False))
    targets = {k: np.concatenate(v) if v else np.empty(0, dtypes[k]) for k, v in pieces.items()}
    summary = summarize(targets, names, conditions, dropped, skipped_sums, missing, dropped_rows, skipped_rows)
    summary.update(window_coverage(len(indices), skipped, deleted, fragment_count, placebo))
    if placebo:
        summary.update(classes=names, conditions=conditions)
    return targets, summary


def save_targets(path, targets):
    """Atomically save aligned target columns at path."""
    with atomic_file(path, "wb") as stream:
        np.savez(stream, **targets)


def score(run, out):
    """Verify one run's identity, score it and atomically publish in out; return None."""
    paths = get_paths()
    data, ranks, counts, frozen, config = prepare_job(paths)
    policy = frozen["policy"]
    common, excluded = vocab_masks(ranks, counts, policy)
    cache, manifest = checked_cache(paths, run, data, ranks, counts, policy)
    spec = next(s for s in load_yaml(REGISTRY)["models"] if s["key"] == run)
    weights = model_identity(spec, paths)
    if weights != manifest["inputs"]["model"]:
        raise ValueError("Checkpoint differs from E3")
    identity = dict(run=run, git_sha=os.environ["TS_GIT_SHA"], weights=weights,
                    groups=frozen["fingerprint"], cache=config_hash(manifest),
                    replacement_id=REPLACEMENT_ID, placebo_band=PLACEBO_BAND)
    with locked(out / ".score.lock"):
        path = out / "score.json"
        if path.exists():
            if read_json(path)["identity"] != identity:
                raise ValueError("Score identity changed; use a fresh directory")
            for name in ("targets.npz", "targets_placebo.npz"):
                if not (out / name).is_file():
                    raise ValueError(f"Completed score missing {name}")
            print(f"Resuming {run}: already complete")
            return
        model, tokenizer = load_model(spec, paths, config)
        check_replacement(tokenizer, common)
        continuation, fragments = decoded_masks(tokenizer, len(ranks))
        targets, result = collect(model, data, cache, policy, common, excluded, continuation, fragments)
        save_targets(out / "targets.npz", targets)
        placebo = common & (ranks >= policy["k"] - PLACEBO_BAND)
        targets, result["placebo"] = collect(model, data, cache, policy, common & ~placebo,
                                             placebo, continuation, fragments, placebo=True)
        save_targets(out / "targets_placebo.npz", targets)
        arm, seed = MODELS[run]
        write_json(path, dict(result, run=run, arm=arm, seed=seed, identity=identity,
                              classes=CLASSES, conditions=CONDITIONS, replacement=dict(
                                  id=REPLACEMENT_ID, text=REPLACEMENT_TEXT,
                                  rank=int(ranks[REPLACEMENT_ID]))))


def load_scores(root):
    """Read all 15 score files under root; return validated records in model order."""
    records = []
    for run, (arm, seed) in MODELS.items():
        r = read_json(root / run / "score.json")
        identity = r["identity"]
        if ((r["run"], r["arm"], r["seed"], identity["run"]) != (run, arm, seed, run)
                or r["classes"] != list(CLASSES) or r["conditions"] != list(CONDITIONS)):
            raise ValueError(f"Score schema or model mismatch: {run}")
        if records:
            first = records[0]
            coverage = ("counts", "dropped", "deleted_tokens_per_window", "stories_scored",
                        "stories_skipped", "undropped_O_counts")
            if (any(r[k] != first[k] for k in (*coverage, "stories_rare", *RARE_COVERAGE))
                    or any(r["placebo"][k] != first["placebo"][k] for k in
                           (*coverage, "stories_common_only", "undropped_O_complete"))
                    or any(identity[k] != first["identity"][k] for k in
                           ("git_sha", "groups", "replacement_id", "placebo_band"))):
                raise ValueError(f"Incompatible counts, story coverage or identity: {run}")
        records.append(r)
    return records


def pooled(values, counts, group):
    """Pool class sums and counts for group; return the count and token-weighted mean."""
    members = Q_GROUPS[group] if group in Q_GROUPS else GROUPS[group]
    count = sum(counts[g] for g in members)
    if count <= 0:
        raise ValueError(f"No kept targets in {group}")
    return count, sum(values[g] for g in members) / count


def mean_table(records):
    """Convert score records to tidy rows and a lookup of five-seed vectors."""
    rows, means = [], {}
    for r in records:
        for cohort, conditions, groups in ((r, CONDITIONS, GROUPS), (r["placebo"], Q_CONDITIONS, Q_GROUPS)):
            for c in conditions:
                for g in groups:
                    count, mean = pooled(cohort["sums"][c], cohort["counts"], g)
                    rows.append({"run": r["run"], "arm": r["arm"], "seed": r["seed"], "condition": c,
                                 "class": g, "count": count, "mean": mean})
                    means.setdefault((r["arm"], c, g), []).append(mean)
    return rows, {key: np.array(values) for key, values in means.items()}


def contrast(statistic, c, g, values):
    """Return the contrast row for a named statistic, condition, class and paired seed vector."""
    if values is None:
        values = [None] * len(SEEDS)
        mean = lo = hi = None
    else:
        mean, lo, hi = paired_interval(values)
    return {"statistic": statistic, "condition": c, "class": g,
            **{f"seed_{s}": v for s, v in zip(SEEDS, values, strict=True)},
            "mean": mean, "ci95_low": lo, "ci95_high": hi}


def dropped_gap(records):
    """Return the paired dropped-target O gap, or an empty estimate when none dropped."""
    means = {}
    for r in records:
        count = sum(r["undropped_O_counts"].values()) - sum(r["counts"].values())
        if not count:
            return contrast("gap_dropped_O", "O", "dropped", None)
        loss = sum(r["undropped_O_sums"][g] - r["sums"]["O"][g] for g in CLASSES)
        means[r["arm"], r["seed"]] = loss / count
    values = [means["topk", s] - means["rand", s] for s in SEEDS]
    return contrast("gap_dropped_O", "O", "dropped", values)


def gap(means, condition, group):
    """Return seed-paired top-K minus random NLL for one condition and group."""
    return means["topk", condition, group] - means["rand", condition, group]


def group_contrasts(means, group, conditions):
    """Yield within-group paired gaps, arm shifts, differences in gaps and shares."""
    original = gap(means, "O", group)
    for c in conditions:
        current = gap(means, c, group)
        yield contrast("gap", c, group, current)
        if group not in Q_GROUPS:
            for arm in ("rand", "topk"):
                yield contrast(f"{arm}_minus_full", c, group, means[arm, c, group] - means["full", c, group])
        if c == "O":
            continue
        for arm in ("topk", "rand", "full"):
            yield contrast(f"shift_{arm}", c, group, means[arm, c, group] - means[arm, "O", group])
        did = original - current
        yield contrast(f"did_{c}", c, group, did)
        if group in GROUPS:
            if group in ("after", "all_common") and (original == 0).any():
                raise ValueError(f"Undefined per-seed share for {group}: zero original gap")
            share = None if (original == 0).any() else did / original
            yield contrast(f"share_{c}", c, group, share)
        if group == "after":
            shift = means["topk", c, group] - means["topk", "O", group]
            active = None if (did == 0).any() else -shift / did
            yield contrast("active_share", c, group, active)


def contrasts(means, records):
    """Return registered paired contrasts plus compact headline estimates."""
    rows = [row for groups, conditions in ((GROUPS, CONDITIONS), (Q_GROUPS, Q_CONDITIONS))
            for g in groups for row in group_contrasts(means, g, conditions)]
    for c in ("P", "S"):
        rows.append(contrast(f"gap_{c}_after_minus_gap_O_before", c, "after",
                             gap(means, c, "after") - gap(means, "O", "before")))
    did_p = gap(means, "O", "after") - gap(means, "P", "after")
    did_q = gap(means, "O", "after_q") - gap(means, "Q", "after_q")
    rows.append(contrast("did_P_minus_did_Q", "P", "after", did_p - did_q))
    counts = records[0]["counts"]
    total = sum(counts[g] for g in GROUPS["after"])
    weighted = sum((counts[g] / total) * (gap(means, "O", g + "_q") - gap(means, "Q", g + "_q"))
                   for g in GROUPS["after"])
    rows.append(contrast("did_Q_w", "Q", "after_q", weighted))
    rows.append(contrast("did_P_minus_did_Q_w", "P", "after", did_p - weighted))
    rows.append(dropped_gap(records))
    headline = {}
    for row in rows:
        if row["class"] in ("after", "after_q", "dropped"):
            label = row["statistic"]
            if label.startswith("shift_") or label in ("gap", "rand_minus_full", "topk_minus_full"):
                label += "_" + row["condition"] + "_" + row["class"]
            if label == "active_share":
                label += "_" + row["condition"]
            headline[label] = {k: row[k] for k in ("mean", "ci95_low", "ci95_high")}
    return rows, headline


def reference_comparison(r, group, row, mean_key, count_key):
    """Compare undropped O for a run/group to a reference row; return values and verdict."""
    n, mean = pooled(r["undropped_O_sums"], r["undropped_O_counts"], group)
    expected, expected_n = float(row[mean_key]), int(row[count_key])
    diff = mean - expected
    return {"run": r["run"], "class": group, "count": n, "reference_count": expected_n,
            "O_mean": mean, "reference_mean": expected, "diff": diff,
            "pass": n == expected_n and abs(diff) <= 1e-4}


def reference_checks(records, root):
    """Compare score records to unique reference cells under root; return all C2 checks."""
    after = [row for row in read_rows(root / DECOMP) if row["metric"] == "nll"
             and row["target_class"] == "common_after_outside"]
    common = [row for row in read_rows(root / E3_TARGETS)
              if row["metric"] == "e3/rare_containing/common/all"]
    checks = []
    for r in records:
        cells = [("all_common", [row for row in common if row["model"] == r["run"]],
                  "value", "target_count")]
        if r["arm"] != "full":
            cells.append(("after", [row for row in after if row["model"] == r["arm"]
                                    and row["seed"] == str(r["seed"])], "mean", "count"))
        for group, matches, mean_key, count_key in cells:
            if len(matches) == 1:
                checks.append(reference_comparison(r, group, matches[0], mean_key, count_key))
            else:
                checks.append({"run": r["run"], "class": group, "matches": len(matches),
                               "pass": False})
    return checks


def cache_check(run, diagnostic, *, check_class_means=True):
    """Return C1 evidence and verdict for one aligned set of original losses."""
    diff = {g: value - diagnostic["cache_mean"][g] for g, value in diagnostic["O_mean"].items()
            if value is not None}
    passed = (diagnostic["n_compared"] == 0 or diagnostic["max_tolerance_excess"] <= 0)
    if check_class_means:
        passed = passed and all(abs(d) <= 1e-4 for d in diff.values())
    return {"run": run, **diagnostic, "class_mean_diff": diff, "pass": passed}


def cohort_cache_checks(run, cohort):
    """Check every kept and dropped target, including pooled class means over both sets."""
    kept = cache_check(run, cohort["c1"])
    dropped = cache_check(run, cohort["c1_dropped"], check_class_means=False)
    partitions = ((kept, cohort["counts"]), (dropped, cohort["dropped"]))
    for check, counts in partitions:
        check["pass"] &= check["n_compared"] == sum(counts.values())
    diff = {}
    for group in cohort["counts"]:
        total = sum(counts[group] for _, counts in partitions)
        if total:
            diff[group] = sum(check["class_mean_diff"][group] * counts[group]
                              for check, counts in partitions if counts[group]) / total
    combined = {"run": run, "class_mean_diff": diff, "pass": all(abs(v) <= 1e-4 for v in diff.values())}
    return [dict(kept, targets="kept"), dict(dropped, targets="dropped"), dict(combined, targets="all")]


def before_check(run, cohort, condition, group):
    """Return C3 evidence for both the pooled and worst individual before-target difference."""
    n = cohort["counts"][group]
    maximum = cohort["c3"][condition]["max_abs_diff"]
    diff = (cohort["sums"][condition][group] - cohort["sums"]["O"][group]) / n if n else None
    return {"run": run, "condition": condition, "mean_diff": diff, "max_abs_diff": maximum,
            "pass": n > 0 and abs(diff) <= 1e-4 and maximum <= 1e-3}


def sanity_checks(records, reference_root):
    """Return C1–C4 evidence including forward-scored drops and both placebo checks."""
    c1, c3, placebo = [], [], []
    for r in records:
        run = r["run"]
        c1.extend(cohort_cache_checks(run, r))
        c3.extend(before_check(run, r, c, "before") for c in ("P", "S"))
        q = r["placebo"]
        placebo.extend(dict(row, check="C1") for row in cohort_cache_checks(run, q))
        placebo.append(dict(before_check(run, q, "Q", "before_q"), check="C3"))
    result = {key: {"pass": all(x["pass"] for x in rows), "comparisons": rows}
              for key, rows in (("C1", c1), ("C2", reference_checks(records, reference_root)),
                                ("C3", c3), ("placebo", placebo))}
    first = records[0]
    result["C4"] = {"pass": True, "counts": first["counts"], "dropped": first["dropped"],
                    "placebo": {k: first["placebo"][k] for k in ("counts", "dropped")},
                    "checkpoints": len(records)}
    return result


def reading(did_ci, share_ci):
    """Classify a post-event DiD interval and per-seed share interval."""
    lower, upper = did_ci
    a, b = share_ci
    if lower > 0 and a >= 2 / 3:
        return "supported"
    if lower > 0 and 1 / 3 <= a < 2 / 3 <= b:
        return "at_least_partial"
    if lower > 0 and a >= 1 / 3 and b < 2 / 3:
        return "partial"
    if upper <= 0 or b < 1 / 3:
        return "not_supported"
    return "unresolved"


def subreading(label, did_ci, active_ci):
    """Classify the active share when sanity passes and the DiD interval is positive."""
    low, high = active_ci
    if label in (None, "not_supported") or did_ci[0] <= 0 or low is None:
        return None
    if low >= 2 / 3:
        return "mainly_active_disturbance"
    if high <= 1 / 3:
        return "mainly_cue_loss"
    return "mixed"


def interval(estimate):
    """Extract both paired confidence limits from one headline estimate."""
    return estimate["ci95_low"], estimate["ci95_high"]


def aggregate(root, reference_root):
    """Write paired statistics and diagnostic evidence from root and reference_root; return None."""
    records = load_scores(root)
    rows, means = mean_table(records)
    sanity = sanity_checks(records, reference_root)
    write_json(root / "sanity.json", sanity)
    passed = all(check["pass"] for check in sanity.values())
    stats, headline = contrasts(means, records)
    readings = {}
    for c in ("P", "S"):
        did_ci = interval(headline[f"did_{c}"])
        label = reading(did_ci, interval(headline[f"share_{c}"])) if passed else None
        readings[f"reading_{c}"] = label
        readings[f"subreading_{c}"] = subreading(label, did_ci, interval(headline[f"active_share_{c}"]))
    readings["placebo_qualifies"] = bool(headline["did_Q_w"]["ci95_low"] > 0)
    if not readings["placebo_qualifies"]:
        del headline["did_P_minus_did_Q_w"]
        del headline["did_P_minus_did_Q"]
    first = records[0]
    coverage = {k: first[k] for k in ("counts", "dropped", "stories_rare", "stories_scored",
                                      "stories_skipped", "deleted_tokens_per_window", *RARE_COVERAGE)}
    q_fields = ("counts", "dropped", "stories_common_only", "stories_scored",
                "stories_skipped", "deleted_tokens_per_window", "undropped_O_complete")
    coverage["placebo"] = {k: first["placebo"][k] for k in q_fields}
    write_rows(root / "per_seed_means.csv", rows)
    write_rows(root / "contrasts.csv", stats)
    write_json(root / "aggregate.json", dict(coverage, headline=headline, **readings,
                                             sanity_pass=passed, git_sha=first["identity"]["git_sha"]))


def main(argv=None):
    """Dispatch CLI arguments to key lookup, scoring or aggregation; return None."""
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    single = commands.add_parser("score")
    choice = single.add_mutually_exclusive_group(required=True)
    choice.add_argument("--run", choices=MODELS)
    choice.add_argument("--index", type=int, choices=range(1, len(MODELS) + 1))
    single.add_argument("--out", type=Path, required=True)
    commands.add_parser("key").add_argument("--index", type=int, required=True,
                                            choices=range(1, len(MODELS) + 1))
    pool = commands.add_parser("aggregate")
    pool.add_argument("--root", required=True, type=Path)
    pool.add_argument("--reference-root", type=Path, default=ROOT)
    args = parser.parse_args(argv)
    if args.command == "aggregate":
        aggregate(args.root, args.reference_root)
    elif args.command == "key":
        print(tuple(MODELS)[args.index - 1])
    else:
        score(args.run or tuple(MODELS)[args.index - 1], args.out)


if __name__ == "__main__":
    main()
