"""Shared file and unchanged judge-harness interfaces; no model CLI calls here."""

import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REFS = ROOT / 'references/eval'
sys.path.insert(0, str(ROOT / 'code/main'))
sys.path.insert(0, str(ROOT / 'tools/judge'))

import judge  # noqa: E402
from audit import private_pool  # noqa: E402
from protocol import DUAL_JUDGES, LABELS, is_refused  # noqa: E402
from reliability import paired_statistics  # noqa: E402

from tinystories.io_utils import atomic_file  # noqa: E402

__all__ = ['ROOT', 'REFS', 'judge', 'private_pool', 'DUAL_JUDGES', 'LABELS',
           'is_refused', 'paired_statistics', 'write_csv']


def write_csv(path, rows, fields):
    """Atomically write a stable-header UTF-8 CSV from dictionaries; return no value."""
    with atomic_file(path) as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction='ignore')
        writer.writeheader()
        writer.writerows(rows)
