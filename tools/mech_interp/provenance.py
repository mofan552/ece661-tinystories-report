"""Hash validation inputs on Duke and compare two inert reference manifests locally."""

import argparse
import csv
import os
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
from tools.mech_interp import E3, RUNS, read_rows, write_rows

from tinystories.filtering import VOCAB_SIZE
from tinystories.io_utils import file_info, read_json, write_json
from tinystories.paths import get_paths

CHECKPOINTS = (
    "exp-20261109-ref-s661", "exp-20261109-deep_narrow-s661", "exp-20261109-shallow_wide-s661",
    "exp-20261116-deep_backbone-s661", "exp-20261116-shallow_backbone-s661",
    "exp-20261110-ref-topk-s661", "exp-20261110-ref-rand-s661",
)
STREAMS = ("train.bin", "train_topk.bin", "train_random_s661.bin")


def frequency_digest(processed, size=VOCAB_SIZE):
    """Rebuild exact token-frequency CSV bytes, counting structural EOS too.

    Args: Duke processed-data directory and vocabulary size.
    Returns: SHA-256, size and verified sources of the reconstructed CSV.
    """
    counts = []
    inputs = {}
    registered = read_json(processed / "manifest.json")["outputs"]
    for name in STREAMS:
        inputs[name] = file_info(processed / name)
        if inputs[name] != registered[name]:
            raise ValueError(f"Changed training input: {name}")
        tokens = np.memmap(processed / name, dtype="<u2", mode="r")
        count = np.zeros(size, dtype=np.int64)
        for start in range(0, len(tokens), 4_000_000):
            chunk = tokens[start:start + 4_000_000]
            count += np.bincount(chunk, minlength=size)
        counts.append(count)
    with TemporaryDirectory() as directory:
        path = Path(directory) / "token_frequency.csv"
        with path.open("w", encoding="ascii", newline="") as stream:
            writer = csv.writer(stream)
            writer.writerow(("token_id", "full_count", "topk_count", "random_count"))
            writer.writerows(zip(range(size), *counts, strict=True))
        return file_info(path) | {"reconstructed_from": inputs}


def hash_inputs(out):
    """Hash the independently held weights, scored caches and validation inputs.

    Args: destination JSON file.
    Returns: None.
    """
    paths = get_paths()
    mapping = {f"checkpoint/{run}/final/state.pt": paths.checkpoint / run / "final/state.pt"
               for run in CHECKPOINTS}
    for run in RUNS:
        for name in ("nll", "offsets", "story_ids", "target_ids"):
            mapping[f"e3/{run}/{name}.npy"] = paths.runs / E3 / run / f"{name}.npy"
    mapping["exact_s661/test/stories_test.jsonl"] = paths.processed / "stories_val.jsonl"
    mapping["exact_s661/token_rank.npy"] = paths.processed / "token_rank.npy"
    hashes = {name: file_info(path) | {"source": str(path.relative_to(paths.root))}
              for name, path in mapping.items()}
    hashes["exact_s661/token_frequency.csv"] = frequency_digest(paths.processed)
    write_json(out, {"git_sha": os.environ["TS_GIT_SHA"], "files": hashes})


def comparison(ours, directory):
    """Check byte size and all three independent checkpoint SHA columns.

    Args: our hash manifest path and directory of reference CSVs.
    Returns: table covering the union of ours and both reference inventories.
    """
    files = read_json(ours)["files"]
    expected = {}
    for row in read_rows(directory / "checkpoint_sha256_crosscheck.csv"):
        key = f"checkpoint/{row['run_id']}/final/state.pt"
        if key in expected:
            raise ValueError(f"Duplicate reference: {key}")
        expected[key] = (int(row["checkpoint_bytes"]), [row[name] for name in
                         ("local_sha256", "e3_run_record_sha256", "mech_interp_sha256")])
    for row in read_rows(directory / "five_seed_and_dataset_inputs_sha256.csv"):
        if row["file"] in expected:
            raise ValueError(f"Duplicate reference: {row['file']}")
        expected[row["file"]] = int(row["bytes"]), [row["sha256"]]
    rows = []
    for path in sorted(files.keys() | expected.keys()):
        info = files.get(path, {})
        size, digests = expected.get(path, (None, []))
        match = bool(digests and info.get("bytes") == size
                     and all(info.get("sha256") == digest for digest in digests))
        rows.append(dict(file=path, ours_bytes=info.get("bytes"), expected_bytes=size,
                         ours_sha256=info.get("sha256"), expected_sha256="|".join(dict.fromkeys(
                             digests)), match=match))
    return rows


def main(argv=None):
    """Dispatch remote hashing or local comparison and persist the comparison table.

    Args: optional CLI arguments.
    Returns: None; compare exits nonzero for missing or mismatched files.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    digest = commands.add_parser("hash")
    digest.add_argument("--out", type=Path, required=True)
    compare = commands.add_parser("compare")
    compare.add_argument("--ours", type=Path, required=True)
    compare.add_argument("--teammate-dir", type=Path, required=True)
    args = parser.parse_args(argv)
    if args.command == "hash":
        hash_inputs(args.out)
    else:
        rows = comparison(args.ours, args.teammate_dir)
        write_rows(args.ours.with_suffix(".comparison.csv"), rows)
        writer = csv.DictWriter(sys.stdout, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
        if not all(row["match"] for row in rows):
            raise SystemExit(1)


if __name__ == "__main__":
    main()
