"""Match and align independent validation stories around their first excluded token."""

import argparse
import os
from bisect import bisect_left
from pathlib import Path

import numpy as np
from tools.mech_interp import E3, checked_cache, read_rows, write_rows

from tinystories.eval.generate import DATA_CONFIG, ROOT
from tinystories.eval.token_loss import POLICY, prepare_job
from tinystories.filtering import SEEDS
from tinystories.io_utils import file_info, write_json
from tinystories.paths import get_paths

WINDOW = 16
TABLE_KEYS = {
    "event_curve_by_seed.csv": ("seed", "cohort", "distance"),
    "paired_pre_post_by_seed.csv": ("seed",),
    "matched_story_positions.csv": ("rare_story_id",),
}
TEXT = {"rare_story_id", "control_story_id", "cohort"}


def candidates(stories, common, context, window):
    """Identify eligible events and fully common stories in the original row order.

    Args: EOS-terminated stories, vocabulary mask, context cap and half-window.
    Returns: sorted clean and rare candidates and their relative target positions.
    """
    distances = np.r_[np.arange(-window, 0), np.arange(1, window + 1)]
    clean, rare = [], []
    for row, story in enumerate(stories):
        body = story[:-1]
        length = min(len(body), context)
        if length < 2 * window + 2:
            continue
        excluded = np.flatnonzero(~common[body])
        if not len(excluded):
            clean.append((length, row))
            continue
        center = int(excluded[0])
        if center - window < 1 or center + window >= length:
            continue
        valid = common[body[center + distances]]
        if valid[:window].any() and valid[window:].any():
            rare.append((length, row, center, valid))
    return sorted(clean), sorted(rare, key=lambda item: item[:2]), distances


def match_windows(data, common, context, window=WINDOW):
    """Pair with the notebook's neighboring insertion slots, without replacement.

    Args: E3 data, common vocabulary mask, context cap and half-window.
    Returns: audit rows, rare and control flat E3 indices, eligibility mask, distances.
    """
    clean, rare, distances = candidates(data["stories"], common, context, window)
    lengths = [length for length, _ in clean]
    audit, rare_indices, clean_indices, masks = [], [], [], []
    for length, row, center, valid in rare:
        if not clean:
            break
        slot = bisect_left(lengths, length)
        nearest = min((i for i in (slot - 1, slot) if 0 <= i < len(clean)),
                      key=lambda i: (abs(lengths[i] - length), clean[i][1]))
        control_length, control = clean.pop(nearest)
        lengths.pop(nearest)
        mapped = round(center * (control_length - 1) / (length - 1))
        pos = min(max(mapped, window + 1), control_length - window - 1)
        rare_indices.append(data["offsets"][row] + center + distances - 1)
        clean_indices.append(data["offsets"][control] + pos + distances - 1)
        masks.append(valid)
        audit.append(dict(rare_story_id=data["story_ids"][row],
                          control_story_id=data["story_ids"][control], rare_length=length,
                          control_length=control_length, first_rare_position=center,
                          control_position=pos, control_relative_error=(
                              pos / (control_length - 1) - center / (length - 1))))
    if not audit:
        raise ValueError("No eligible story pairs")
    return audit, np.asarray(rare_indices), np.asarray(clean_indices), np.asarray(masks), distances


def summarize_seed(seed, windows, topk, random):
    """Compute position-wise curves and equally weighted within-pair changes.

    Args: seed, matched windows, and the two flat E3 NLL vectors.
    Returns: curve rows and one seed summary matching the original CSV schemas.
    """
    audit, rare, clean, mask, distances = windows
    gaps = [np.where(mask, topk[idx].astype(np.float64) - random[idx], np.nan)
            for idx in (rare, clean)]
    rows = []
    for cohort, values in zip(("Rare-story window", "Matched clean window", "Rare minus clean"),
                              [*gaps, gaps[0] - gaps[1]], strict=True):
        for distance, column in zip(distances, values.T, strict=True):
            valid = column[np.isfinite(column)]
            rows.append(dict(seed=seed, cohort=cohort, distance=int(distance), stories=len(valid),
                             mean_gap=valid.mean() if len(valid) else ""))
    mid = len(distances) // 2
    rare_change, clean_change = [np.nanmean(x[:, mid:], axis=1) - np.nanmean(x[:, :mid], axis=1)
                                 for x in gaps]
    return rows, dict(seed=seed, story_pairs=len(audit), rare_post_minus_pre=rare_change.mean(),
                      control_post_minus_pre=clean_change.mean(),
                      excess_post_minus_pre=(rare_change - clean_change).mean())


def run(out, seeds):
    """Write the three event tables and the identities of their Duke inputs.

    Args: output directory and distinct requested seeds.
    Returns: None.
    """
    if len(set(seeds)) != len(seeds):
        raise ValueError("Duplicate seed")
    sha = os.environ["TS_GIT_SHA"]
    paths = get_paths()
    data, ranks, counts, frozen, _ = prepare_job(paths)
    policy = frozen["policy"]
    windows = match_windows(data, (ranks >= 0) & (ranks < policy["k"]), policy["context_tokens"])
    hashes = {}
    curves, summaries = [], []
    for seed in seeds:
        losses = []
        for condition in ("topk", "rand"):
            model = f"exp-20261110-ref-{condition}-s{seed}"
            cache, manifest = checked_cache(paths, model, data, ranks, counts, policy)
            losses.append(cache["nll"])
            directory = paths.runs / E3 / model
            prefix = directory.relative_to(paths.root)
            hashes[str(prefix / "manifest.json")] = file_info(directory / "manifest.json")["sha256"]
            for name, info in manifest["outputs"].items():
                hashes[str(prefix / name)] = info["sha256"]
        curve, summary = summarize_seed(seed, windows, *losses)
        curves.extend(curve)
        summaries.append(summary)
    write_rows(out / "event_curve_by_seed.csv", curves)
    write_rows(out / "paired_pre_post_by_seed.csv", summaries)
    write_rows(out / "matched_story_positions.csv", windows[0])
    for source in (POLICY, DATA_CONFIG):
        hashes[str(source.relative_to(ROOT))] = file_info(source)["sha256"]
    sources = frozen["sources"]
    for name, info in (sources["outputs"] | sources["train_assets"]).items():
        hashes[str((paths.processed / name).relative_to(paths.root))] = info["sha256"]
    for path in (paths.processed / "manifest.json", paths.runs / "e3_groups_v1.json"):
        hashes[str(path.relative_to(paths.root))] = file_info(path)["sha256"]
    headline = float(np.mean([s["excess_post_minus_pre"] for s in summaries]))
    write_json(out / "manifest.json", dict(git_sha=sha, input_sha256=hashes,
               e3_group_fingerprint=frozen["fingerprint"], parameters=dict(seeds=seeds,
               window=WINDOW, context=policy["context_tokens"], k=policy["k"], eos=policy["eos"],
               matching="nearest visible length without replacement; round then clip center"),
               story_pairs=len(windows[0]), mean_excess_post_minus_pre=headline))
    print(f"{len(windows[0])} pairs; mean excess post-minus-pre = {headline:.4f} nats/token")


def compare_table(ours, reference, keys):
    """Compare like rows, exposing missing keys, schema and nonnumeric mismatches.

    Args: observed and reference CSV paths and stable row key fields.
    Returns: comparison dictionary; unavailable numeric differences are null.
    """
    left, right = read_rows(ours), read_rows(reference)
    result = dict(ours=len(left), teammate=len(right), row_count_match=len(left) == len(right))
    fields = list(right[0]) if right else []
    result["columns_match"] = bool(left and right and list(left[0]) == fields)
    numeric = {name: None for name in fields if name not in TEXT}
    result["max_absolute_difference"] = numeric
    if not result["columns_match"]:
        return result
    tables = [{tuple(row[k] for k in keys): row for row in rows} for rows in (left, right)]
    a, b = tables
    if len(a) != len(left) or len(b) != len(right):
        raise ValueError(f"Duplicate row key in {ours.name}")
    result["keys_match"] = a.keys() == b.keys()
    result["matched_rows"] = len(a.keys() & b.keys())
    result["text_mismatches"] = result["missing_value_mismatches"] = 0
    for key in a.keys() & b.keys():
        for name in fields:
            x, y = a[key][name], b[key][name]
            if name in TEXT:
                result["text_mismatches"] += x != y
            elif x == "" or y == "":
                result["missing_value_mismatches"] += x != y
            else:
                diff = abs(float(x) - float(y))
                if not np.isfinite(diff):
                    raise ValueError(f"Invalid {name} in {ours.name}")
                numeric[name] = max(numeric[name] or 0, diff)
    return result


def main(argv=None):
    """Dispatch a Duke analysis or a local CSV comparison.

    Args: optional CLI arguments.
    Returns: None.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    score = commands.add_parser("run")
    score.add_argument("--out", type=Path, required=True)
    score.add_argument("--seeds", type=int, nargs="+", choices=SEEDS, default=SEEDS)
    compare = commands.add_parser("compare")
    compare.add_argument("--ours", type=Path, required=True)
    compare.add_argument("--teammate", type=Path, required=True)
    args = parser.parse_args(argv)
    if args.command == "run":
        run(args.out, args.seeds)
    else:
        results = {name: compare_table(args.ours / name, args.teammate / name, keys)
                   for name, keys in TABLE_KEYS.items()}
        write_json(args.ours / "comparison.json", results)


if __name__ == "__main__":
    main()
