"""Score excluded-group probability mass and conditional token losses on E3 validation."""

import argparse
import os
from pathlib import Path

import numpy as np
import torch
from tools.mech_interp import RUNS, checked_cache, write_rows

from tinystories.eval.generate import DATA_CONFIG, REGISTRY, load_model, load_yaml, model_identity
from tinystories.eval.token_loss import prepare_job
from tinystories.filtering import SEEDS
from tinystories.io_utils import config_hash, read_json, write_json
from tinystories.paths import get_paths

CLASSES = ("common_no_prior_outside", "common_after_outside", "outside")
METRICS = ("nll", "group_mass_nll", "within_group_nll")
T95_DF4 = 2.7764451051977987
BATCH = 8
CHUNK = 128


def target_classes(ids, common, eos):
    """Classify shifted targets, including the first context token in the prior.

    Args: padded [story, position] IDs, boolean vocabulary membership, EOS/pad ID.
    Returns: classes 0/1/2 in shifted coordinates, or -1 for EOS and padding.
    """
    targets = ids[:, 1:]
    outside = ~common[ids] & (ids != eos)
    prior = np.logical_or.accumulate(outside[:, :-1], axis=1)
    return np.where(targets == eos, -1, np.where(common[targets], prior, 2))


def decompose(logits, labels, common, outside):
    """Compute the three log-partition differences on a chunk of valid targets.

    Args: logits [target, vocab], non-EOS labels, disjoint non-EOS vocabulary masks.
    Returns: [target, metric] tensor of total, group-mass and conditional NLL.
    """
    logits = logits.float()
    token = logits.gather(1, labels[:, None]).squeeze(1)
    total = torch.logsumexp(logits, dim=1)
    group = torch.where(common[labels], torch.logsumexp(logits[:, common], dim=1),
                        torch.logsumexp(logits[:, outside], dim=1))
    return torch.stack((total - token, total - group, group - token), dim=1)


@torch.inference_mode()
def batch_metrics(model, stories, common, eos, context, masks):
    """Score a batch with E3 right padding and bounded full-vocabulary logits.

    Args: loaded model, stories, CPU common mask, EOS, context cap, device group masks.
    Returns: row/class arrays and losses for all non-EOS shifted targets in order.
    """
    lengths = [min(context, len(story)) for story in stories]
    ids = np.full((len(stories), max(lengths)), eos, dtype=np.int64)
    attention = np.zeros_like(ids)
    for i, (story, length) in enumerate(zip(stories, lengths, strict=True)):
        ids[i, :length] = story[:length]
        attention[i, :length] = 1
    classes = target_classes(ids, common, eos)
    row, col = np.nonzero(classes >= 0)
    if not len(row):
        return row, col, classes[row, col], np.empty((0, 3))
    device = masks[0].device
    x = torch.as_tensor(ids, device=device)
    hidden = model.transformer(input_ids=x, attention_mask=torch.as_tensor(attention, device=device),
                               use_cache=False).last_hidden_state
    row_t, col_t = [torch.as_tensor(index, device=device) for index in (row, col)]
    hidden, labels = hidden[row_t, col_t], x[row_t, col_t + 1]
    metrics = []
    for start in range(0, len(row), CHUNK):
        span = slice(start, start + CHUNK)
        metrics.append(decompose(model.lm_head(hidden[span]), labels[span], *masks))
    return row, col, classes[row, col], torch.cat(metrics).cpu().numpy()


def accumulate(state, first, offsets, cached, batch):
    """Add double-precision sums and compare per-story total non-EOS loss.

    Args: resumable totals, first story index, E3 offsets/NLL and batch_metrics output.
    Returns: None; updates state.
    """
    row, col, classes, metrics = batch
    reference = cached[offsets[first + row] + col].astype(np.float64)
    if not np.isfinite(metrics).all():
        raise ValueError("Nonfinite decomposed losses")
    plain = metrics[:, 0].astype(np.float64)
    diff = np.bincount(row, weights=plain - reference)
    if len(diff):
        state["max_story_abs_diff"] = max(state["max_story_abs_diff"], float(np.abs(diff).max()))
    state["counts"] = (np.array(state["counts"]) + np.bincount(classes, minlength=3)).tolist()
    sums = np.asarray(state["sums"])
    for j, values in enumerate(metrics.T):
        sums[:, j] += np.bincount(classes, weights=values, minlength=3)
    state["sums"] = sums.tolist()
    state["cached_nll"] = (np.asarray(state["cached_nll"])
                           + np.bincount(classes, weights=reference, minlength=3)).tolist()


def verify(state, expected):
    """Validate coverage, the additive identity and independent E3 class totals.

    Args: completed state and expected number of non-EOS E3 targets.
    Returns: relative error per class; raises on failed checks.
    """
    sums = np.asarray(state["sums"])
    cached = np.asarray(state["cached_nll"])
    if sum(state["counts"]) != expected or not np.isfinite(sums).all():
        raise ValueError("Invalid non-EOS coverage or sums")
    np.testing.assert_allclose(sums[:, 0], sums[:, 1:].sum(axis=1), rtol=1e-6, atol=1e-6)
    if not np.allclose(sums[:, 0], cached, rtol=1e-3, atol=0):
        raise ValueError(f"E3 class NLL mismatch: scored {sums[:, 0]}, cached {cached}")
    return np.divide(np.abs(sums[:, 0] - cached), cached, out=np.zeros(3), where=cached != 0)


def initial_state(out, identity):
    """Resume only a prefix tied to the same weights, cache, policy and snapshot.

    Args: per-model directory and input identity.
    Returns: serializable running accumulator.
    """
    path = out / "progress.json"
    if path.exists():
        state = read_json(path)
        if state["identity"] != identity:
            raise ValueError("Decomposition inputs changed; use a fresh output directory")
        return state
    return dict(identity=identity, next_story=0, counts=[0] * 3, sums=np.zeros((3, 3)).tolist(),
                cached_nll=[0.] * 3, max_story_abs_diff=0.)


def score(run, out):
    """Score one registry checkpoint and publish only after E3 parity passes.

    Args: run key and per-model output directory.
    Returns: None.
    """
    paths = get_paths()
    data, ranks, counts, frozen, _ = prepare_job(paths)
    policy = frozen["policy"]
    common = (ranks >= 0) & (ranks < policy["k"])
    eos = policy["eos"]
    outside = (~common) & (np.arange(len(ranks)) != eos)
    cache, manifest = checked_cache(paths, run, data, ranks, counts, policy)
    spec = next(s for s in load_yaml(REGISTRY)["models"] if s["key"] == run)
    weights = model_identity(spec, paths)
    if weights != manifest["inputs"]["model"]:
        raise ValueError("Checkpoint differs from E3")
    identity = dict(run=run, git_sha=os.environ["TS_GIT_SHA"], weights=weights,
                    groups=frozen["fingerprint"], cache=config_hash(manifest))
    state = initial_state(out, identity)
    stop = len(data["stories"])
    if not 0 <= state["next_story"] <= stop:
        raise ValueError("Invalid resume offset")
    if state["next_story"] < stop:
        model, _ = load_model(spec, paths, load_yaml(DATA_CONFIG))
        device = next(model.parameters()).device
        masks = tuple(torch.as_tensor(group, device=device) for group in (common, outside))
        for first in range(state["next_story"], stop, BATCH):
            end = min(first + BATCH, stop)
            batch = batch_metrics(model, data["stories"][first:end], common, eos,
                                  policy["context_tokens"], masks)
            accumulate(state, first, cache["offsets"], cache["nll"], batch)
            state["next_story"] = end
            if end % 256 == 0 or end == stop:
                write_json(out / "progress.json", state)
    errors = verify(state, int(np.count_nonzero(cache["target_ids"] != eos)))
    write_json(out / "score.json", state | dict(relative_e3_errors=errors.tolist(),
               classes=CLASSES, metrics=METRICS, outside_types=int(outside.sum())))


def paired_interval(values):
    """Estimate a paired training-seed mean and its two-sided Student t interval.

    Args: exactly five finite paired scalar differences, in seed order.
    Returns: mean, lower bound, upper bound.
    """
    values = np.asarray(values, dtype=float)
    if values.shape != (5,) or not np.isfinite(values).all():
        raise ValueError("Expected five finite paired seed differences")
    mean = values.mean()
    half = T95_DF4 * values.std(ddof=1) / np.sqrt(len(values))
    return mean, mean - half, mean + half


def aggregate(root):
    """Pool token sums/counts and estimate uncertainty across the five paired seeds.

    Args: root containing one validated score.json subdirectory per registry run.
    Returns: None; writes tidy mean and contrast tables and the uniform reference.
    """
    totals, counts = {}, {}
    policies = set()
    for run, (condition, seed) in RUNS.items():
        result = read_json(root / run / "score.json")
        if (result["identity"]["run"] != run or result["classes"] != list(CLASSES)
                or result["metrics"] != list(METRICS)):
            raise ValueError(f"Invalid score identity or schema: {run}")
        policies.add((result["identity"]["groups"], result["identity"]["git_sha"],
                      result["outside_types"], result["next_story"]))
        totals[condition, seed] = np.asarray(result["sums"], dtype=float)
        counts[condition, seed] = np.asarray(result["counts"])
        if np.any(counts[condition, seed] <= 0):
            raise ValueError(f"Empty class: {run}")
        np.testing.assert_array_equal(counts[condition, seed], counts["topk", SEEDS[0]])
    if len(policies) != 1:
        raise ValueError("Incompatible validation inputs, vocabulary or snapshots")
    for model in ("topk", "rand"):
        totals[model, "pooled"] = sum(totals[model, s] for s in SEEDS)
        counts[model, "pooled"] = sum(counts[model, s] for s in SEEDS)
    means = {key: sums / counts[key][:, None] for key, sums in totals.items()}
    rows, contrasts = [], []
    for seed in (*SEEDS, "pooled"):
        for i, label in enumerate(CLASSES):
            for j, metric in enumerate(METRICS):
                base = dict(seed=seed, target_class=label, metric=metric)
                for model in ("topk", "rand"):
                    rows.append(dict(base, model=model, count=int(counts[model, seed][i]),
                                     mean=means[model, seed][i, j]))
                delta = means["topk", seed][i, j] - means["rand", seed][i, j]
                lo = hi = ""
                if seed == "pooled":
                    _, lo, hi = paired_interval([means["topk", s][i, j] - means["rand", s][i, j]
                                                 for s in SEEDS])
                contrasts.append(dict(base, topk_minus_random=delta, ci95_low=lo, ci95_high=hi))
    write_rows(root / "means.csv", rows)
    write_rows(root / "contrasts.csv", contrasts)
    groups, sha, n, stories = policies.pop()
    write_json(root / "aggregate.json", dict(outside_types=n, uniform_outside_nll=float(np.log(n)),
               seeds=SEEDS, ci_df=4, stories_per_run=stories, groups=groups, git_sha=sha))


def main(argv=None):
    """Dispatch a model score or five-pair aggregation.

    Args: optional CLI arguments.
    Returns: None.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    single = commands.add_parser("score")
    single.add_argument("--run", required=True, choices=RUNS)
    single.add_argument("--out", type=Path, required=True)
    pool = commands.add_parser("aggregate")
    pool.add_argument("--root", type=Path, required=True)
    args = parser.parse_args(argv)
    if args.command == "score":
        score(args.run, args.out)
    else:
        aggregate(args.root)


if __name__ == "__main__":
    main()
