"""Check frozen inference outputs against their historical counterparts."""

import argparse
import csv
import json
import re
import sys
from itertools import zip_longest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from tools.paper_figs.common import ROOT, write_csv

from tinystories.eval.generate import generation_matrix  # noqa: E402
from tinystories.eval.printed_likelihood import all_variant_names  # noqa: E402
from tinystories.io_utils import read_json  # noqa: E402

PROVENANCE_FIELDS = frozenset(('commit_sha', 'git_sha', 'timestamp', 'created_at', 'updated_at',
                               'started_at', 'finished_at', 'completed_at', 'ended_at', 'model_weights'))
LIKELIHOOD = ('per_token.csv', 'per_cell.csv', 'per_column.csv', 'gate.json')
CSV_FIELD = re.compile(rb'("(?:[^"]|"")*"|[^,"\r\n]*)(,|\r\n|\n|\r|$)')


def csv_payload(data):
    """Drop named provenance columns while preserving literal bytes in retained fields."""
    records, fields, pos = [], [], 0
    keep = None
    while pos < len(data) or fields:
        match = CSV_FIELD.match(data, pos)
        if match is None or (match.end() == pos and not (pos == len(data) and fields)):
            raise ValueError('Malformed CSV in rerun comparison')
        value, delimiter = match.groups()
        fields.append(value)
        pos = match.end()
        if delimiter == b',':
            continue
        if keep is None:
            names = next(csv.reader([b','.join(fields).decode()]))
            if not PROVENANCE_FIELDS.intersection(names):
                return data
            keep = [i for i, name in enumerate(names) if name not in PROVENANCE_FIELDS]
            width = len(names)
        if len(fields) != width:
            raise ValueError('Inconsistent CSV width in rerun comparison')
        records.append(b','.join(fields[i] for i in keep) + delimiter)
        fields = []
    return b''.join(records)


def gate_payload(data):
    """Remove top-level provenance members, retaining the raw bytes of scientific fields."""
    text = data.decode()
    obj = json.loads(text)
    if not isinstance(obj, dict) or not PROVENANCE_FIELDS.intersection(obj):
        return data
    decoder = json.JSONDecoder()
    start = text.index('{') + 1
    pos = start
    leading = text[start:len(text) - len(text[start:].lstrip())]
    kept = []
    while True:
        key_start = pos + len(text[pos:]) - len(text[pos:].lstrip())
        if text[key_start] == '}':
            break
        key, end = decoder.raw_decode(text, key_start)
        value = text.index(':', end) + 1
        value += len(text[value:]) - len(text[value:].lstrip())
        _, end = decoder.raw_decode(text, value)
        if key not in PROVENANCE_FIELDS:
            kept.append(text[pos:end] if kept else leading + text[key_start:end])
        rest = end + len(text[end:]) - len(text[end:].lstrip())
        if text[rest] == '}':
            return (text[:start] + ','.join(kept) + text[end:]).encode()
        pos = rest + 1
    return data


def first_difference(old, new):
    """Report the first physical line differing after authorized provenance exclusions."""
    if not old.is_file() or not new.is_file():
        return 1
    left, right = old.read_bytes(), new.read_bytes()
    if left == right:
        return None
    if old.suffix == '.csv':
        left, right = csv_payload(left), csv_payload(right)
    elif old.name == 'gate.json':
        left, right = gate_payload(left), gate_payload(right)
    return next((i for i, (a, b) in enumerate(zip_longest(left.splitlines(True), right.splitlines(True)), 1)
                 if a != b), None)


def commit(value):
    """Validate the full lowercase snapshot identifier."""
    if not re.fullmatch('[0-9a-f]{40}', value):
        raise ValueError(f'Invalid commit SHA: {value}')
    return value


def compare(old, new, stage, names, old_commit, new_commit):
    """Compare the registered likelihood grid or the historical subset of the generation matrix."""
    old, new = (path / 'outputs' if (path / 'outputs').is_dir() else path for path in (old, new))
    if old.resolve() == new.resolve():
        raise ValueError('Comparison requires two separate directories')
    sides = ((old, commit(old_commit)), (new, commit(new_commit)))
    if stage == 'generate':
        matrix = generation_matrix(ROOT / 'code/main/jobs/matrix_p013_generate.txt')
        directories = {label for label in matrix if (old / label).is_dir()}
        run = old.parent / 'run.json'
        if run.is_file():
            directories.update(set(matrix).intersection(read_json(run)['models']))
    elif stage == 'likelihood':
        directories = set(all_variant_names())
        for root, _ in sides:
            unexpected = {p.name for p in root.iterdir() if p.is_dir()} - directories
            if unexpected:
                raise ValueError(f'Unexpected likelihood directories: {sorted(unexpected)}')
    else:
        raise ValueError(f'Unknown stage: {stage}')
    if not directories:
        raise ValueError(f'No registered {stage} outputs in {old}')
    for label in sorted(directories):
        directory = Path(label)
        for root, sha in sides:
            path = root / directory
            if not path.is_dir():
                raise ValueError(f'Missing required directory: {path}')
            manifest = read_json(path / 'manifest.json')
            inner = manifest.get('inputs', {}).get('commit_sha')
            recorded = manifest.get('commit_sha', inner if stage == 'generate' else None)
            if recorded != sha or (inner is not None and inner != sha):
                raise ValueError(f'Manifest commit mismatch: {path}')
        for name in names:
            path = directory / name
            line = first_difference(old / path, new / path)
            yield {'file': str(Path(stage) / path), 'identical': 'yes' if line is None else 'no',
                   'first_differing_line': line}


def main(argv=None):
    """Write all file verdicts before returning a failing exit status for any difference."""
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('old-generate', 'new-generate', 'old-likelihood', 'new-likelihood', 'out'):
        parser.add_argument('--' + name, type=Path, required=True)
    for side in ('old', 'new'):
        parser.add_argument(f'--{side}-commit', type=commit, required=True)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args(argv)
    if not args.apply:
        print(f'Dry run: {args.out}/compare_runs.csv')
        return 0
    rows = [*compare(args.old_generate, args.new_generate, 'generate', ('e1.jsonl',), args.old_commit, args.new_commit),
            *compare(args.old_likelihood, args.new_likelihood, 'likelihood', LIKELIHOOD, args.old_commit, args.new_commit)]
    write_csv(args.out / 'compare_runs.csv', rows, list(rows[0]))
    return int(any(r['identical'] == 'no' for r in rows))


if __name__ == '__main__':
    raise SystemExit(main())
