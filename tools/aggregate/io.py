"""Frozen-input validation, safe destinations, and reproducible CSV exports."""

import csv
import hashlib
import json
import os
from contextlib import contextmanager
from contextvars import ContextVar
from functools import lru_cache
from pathlib import Path
from types import MappingProxyType

import yaml

_IDENTITIES = ContextVar('aggregate_model_identities', default=None)


@contextmanager
def model_identities(identities):
    """Scope explicitly staged model tuples to a build; restore the frozen default on exit."""
    token = _IDENTITIES.set(MappingProxyType(dict(identities)))
    try:
        yield
    finally:
        _IDENTITIES.reset(token)


def read_json(path):
    """Read UTF-8 JSON path and return its value."""
    return json.loads(Path(path).read_text())


def csv_rows(path):
    """Read a small pulled CSV into dictionaries; return rows."""
    with Path(path).open(newline='') as stream:
        return list(csv.DictReader(stream))


def json_rows(path):
    """Read pulled JSONL path; return nonblank rows."""
    return [json.loads(line) for line in Path(path).read_text().splitlines() if line.strip()]


def sha256(path):
    """Hash a file without loading it into memory; return hexadecimal SHA256."""
    digest = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(chunk)
    return digest.hexdigest()


def write_csv(path, rows):
    """Write deterministic union-column rows to CSV, including an empty status header."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = list(dict.fromkeys(key for row in rows for key in row)) or ['status']
    with path.open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


@lru_cache(maxsize=2)
def model_registry(*, include_p012=False):
    """Return frozen identities, merging the P012 cohort only when explicitly requested."""
    root = Path(__file__).resolve().parents[2]
    identities = {}
    names = ['references/eval/aggregate_inputs_v1.yaml']
    if include_p012:
        names.append('code/main/configs/eval_models_p012.yaml')
    for name in names:
        cohort = yaml.safe_load((root / name).read_text())['model_identities']
        if identities.keys() & cohort.keys():
            raise ValueError(f'Duplicate model identities in {name}')
        identities.update(cohort)
    return MappingProxyType({model: (v['condition'], v['seed'], v['family'])
                             for model, v in identities.items()})


def model_identity(model, *, include_p012=False):
    """Return the frozen condition/seed/family tuple; reject every unregistered model ID."""
    try:
        registry = _IDENTITIES.get()
        return (registry if registry is not None else
                model_registry(include_p012=include_p012))[model]
    except KeyError as error:
        raise ValueError(f'Unknown model identity: {model}') from error


def input_root(inputs, spec):
    """Resolve a YAML root with environment expansion and a local TS_INPUT_ROOT default."""
    value = str(spec.get('root', '../..')).replace(
        '${TS_INPUT_ROOT}', os.environ.get('TS_INPUT_ROOT', '../..'))
    value = os.path.expandvars(value)
    if '$' in value:
        raise ValueError(f'Unresolved input root variable: {value}')
    return (Path(inputs).resolve().parent / value).resolve()


def checked(root, entry, provenance):
    """Validate frozen bytes/count; append provenance and return path or pending None."""
    path = root / entry['path']
    row = {'path': entry['path'], 'expected_count': entry.get('expected_count'),
           'sha256': None, 'count': 0, 'status': 'pending'}
    if path.is_file():
        payload = path.read_bytes()
        row['sha256'] = hashlib.sha256(payload).hexdigest()
        kind = entry.get('kind', 'file')
        try:
            row['count'] = payload_count(payload, kind)
        except (ValueError, TypeError, KeyError) as error:
            row['status'] = f'pending: invalid input ({error})'
            provenance.append(row)
            return None
        valid_hash = not entry.get('sha256') or row['sha256'] == entry['sha256']
        valid_count = entry.get('expected_count') is None or row['count'] == entry['expected_count']
        row['status'] = ('pending: checksum mismatch' if not valid_hash else
                         'pending: incomplete count' if not valid_count else 'complete')
    provenance.append(row)
    return path if row['status'] == 'complete' else None


def safe_output(root, out):
    """Reject outputs in staged-input or deployed-code runs, including resolved symlinks."""
    destination = Path(out).resolve()
    for base in (Path(root).resolve(), Path(__file__).resolve().parents[2]):
        runs = (base / 'runs').resolve()
        if destination == base or destination == runs or runs in destination.parents:
            raise ValueError('Output must not be the project root or anywhere under runs/')
    return destination


def provenance_block(rows):
    """Render input paths, SHA256, actual/expected counts first in every summary."""
    lines = ['<!-- provenance -->', 'Provenance (staged inputs; SHA256 binds this build):', '',
             '| input path | SHA256 | count / expected | status |', '|---|---|---|---|']
    for row in rows:
        lines.append(f"| {row['path']} | {row['sha256'] or 'missing'} | "
                     f"{row['count']} / {row['expected_count']} | {row['status']} |")
    lines += ['', 'Exposure ledger (protocol amendment, 2026-11-09 14:15; design C5 revision 2): '
              "Released-model E1 results and C9 Flash scores had already been computed (E1 inspected); "
              "our models' partially computed Flash scores remained uninspected. The amendment log "
              'records that no one read the 140-item Sonnet audit scores; only counts/status were seen. '
              'E3 token loss, training losses and Figs 14–17 were inspected and are unaffected. '
              'Resource availability motivated the change. All released items require new CLI Sonnet '
              'ratings and fresh disagreement adjudication; earlier agy-Sonnet ratings are sensitivity '
              'inputs only. Source: notes/evaluation/evaluation_design_amendment_v2.md, '
              'section "C5 revision 2". This ledger describes prior exposure; '
              'current judging/adjudication coverage is reported separately below.']
    return '\n'.join(lines) + '\n<!-- /provenance -->\n\n'


def payload_count(payload, kind):
    """Count the same immutable byte snapshot that is hashed; return row/verdict count."""
    import io

    text = payload.decode('utf-8')
    if kind == 'csv':
        return sum(1 for _ in csv.DictReader(io.StringIO(text)))
    if kind == 'jsonl':
        return sum(1 for line in text.splitlines() if line.strip())
    if kind == 'verdicts':
        return len(json.loads(text)['verdicts'])
    return 1
