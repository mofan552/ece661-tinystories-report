"""Atomic run lifecycle records, without inspecting or invoking Git."""

import argparse
import sys
from datetime import datetime, timezone

from tinystories.io_utils import read_json, safe_name, write_json
from tinystories.paths import get_paths

TRANSITIONS = {
    "pending": {"running", "failed"},
    "running": {"running", "done", "failed", "interrupted"},
    "interrupted": {"running", "failed"},
    "failed": {"running", "failed"},
    "done": {"done", "running", "failed"},
}


def create_run(paths, run_id, command, git_sha, seed, fingerprint, **fields):
    """Create pending run metadata if absent; return the existing/new record path."""
    path = paths.runs / safe_name(run_id) / "run.json"
    if not path.exists():
        write_json(path, {
            "run_id": run_id, "status": "pending", "command": command,
            "git_sha": git_sha, "seed": seed, "config_hash": fingerprint,
            "remote_dir": str(path.parent), "tokens": 0, **fields,
        })
    return path


def update_run(path, status, **fields):
    """Transition a record at path to status with fields; return updated metadata."""
    record = read_json(path)
    if status not in TRANSITIONS.get(record["status"], set()):
        raise ValueError(f"Invalid run transition {record['status']} -> {status}")
    if status != "failed":
        record.pop("error", None)
    record.update(fields, status=status, updated=datetime.now(timezone.utc).isoformat())
    write_json(path, record)
    return record


def main(argv=None):
    """Create/update infrastructure job records from CLI argv; return success."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--status", choices=tuple(TRANSITIONS), required=True)
    parser.add_argument("--git-sha", required=True)
    parser.add_argument("--seed", type=int, default=661)
    parser.add_argument("--error")
    args = parser.parse_args(argv)
    path = create_run(get_paths(), args.run_id, sys.argv, args.git_sha, args.seed, "infrastructure")
    fields = {"error": args.error} if args.error else {}
    if args.status != "pending":
        update_run(path, args.status, **fields)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
