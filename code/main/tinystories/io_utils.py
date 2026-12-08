"""Atomic publishing and content fingerprints shared by pipeline and trainer."""

import hashlib
import json
import os
import re
from contextlib import contextmanager
from pathlib import Path


def config_hash(config):
    """Return a SHA256 for the JSON-serializable config with sorted keys."""
    return hashlib.sha256(json.dumps(config, sort_keys=True).encode()).hexdigest()


def file_info(path):
    """Return SHA256 and byte size of path, reading in bounded chunks."""
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return {"sha256": digest.hexdigest(), "bytes": Path(path).stat().st_size}


@contextmanager
def atomic_file(path, mode="w"):
    """Yield a temporary output stream; fsync and replace path on success only."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    try:
        kwargs = {} if "b" in mode else {"encoding": "utf-8"}
        with temporary.open(mode, **kwargs) as stream:
            yield stream
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)


def write_json(path, value):
    """Atomically publish JSON value at path; return no value."""
    with atomic_file(path) as stream:
        json.dump(value, stream, indent=2, sort_keys=True, allow_nan=False)
        stream.write("\n")


def read_json(path):
    """Read path as UTF-8 JSON and return its decoded value."""
    return json.loads(Path(path).read_text(encoding="utf-8"))


def safe_name(value):
    """Return a safe ASCII path component or reject traversal/invalid names."""
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_-]*", value):
        raise ValueError(f"Unsafe path component: {value!r}")
    return value
