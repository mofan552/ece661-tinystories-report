"""Shared definitions for analyses on the independently scored E3 validation stories."""

import csv

import numpy as np

from tinystories.eval import token_loss
from tinystories.filtering import SEEDS
from tinystories.io_utils import atomic_file, read_json

E3 = "eval-20261109-token-loss"
RUNS = {f"exp-20261110-ref-{condition}-s{seed}": (condition, seed)
        for condition in ("topk", "rand") for seed in SEEDS}


def checked_cache(paths, run, data, ranks, counts, policy):
    """Load verified E3 outputs and check the shifted tokens and rank identity.

    Args: paths, registry run, E3 prepared data, ranks/counts and group policy.
    Returns: cache arrays and their verified manifest.
    """
    directory = paths.runs / E3 / run
    cache = token_loss.load_cache(directory)
    manifest = read_json(directory / "manifest.json")
    inputs = manifest["inputs"]
    if (inputs["spec"]["key"] != run or inputs["context"] != policy["context_tokens"]
            or inputs["k"] != policy["k"]
            or cache["_provenance"] != token_loss.ranking_identity(ranks, counts, policy["eos"])):
        raise ValueError(f"E3 policy, ranks or run mismatch: {run}")
    for field in ("offsets", "target_ids", "story_ids"):
        np.testing.assert_array_equal(cache[field], data[field], err_msg=f"{run}: {field}")
    if cache["nll"].shape != data["target_ids"].shape or not np.isfinite(cache["nll"]).all():
        raise ValueError(f"Invalid E3 losses: {run}")
    return cache, manifest


def write_rows(path, rows):
    """Atomically write a nonempty ordered table.

    Args: destination path and dictionaries with a common schema.
    Returns: None.
    """
    with atomic_file(path) as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def read_rows(path):
    """Read a CSV as inert text.

    Args: path to the CSV.
    Returns: list of string-valued dictionaries.
    """
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))
