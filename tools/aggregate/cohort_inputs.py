"""Strict staged inputs and relative-path provenance for the P012 judged cohort."""

import csv
import hashlib
import io
import json
from pathlib import Path

import yaml

from .inference import SEEDS
from .io import payload_count, sha256

REGISTRY = 'references/eval/aggregate_inputs_v1.yaml'
NEW_REGISTRY = 'code/main/configs/eval_models_p012.yaml'
REGISTRATION = 'key-results/p012_backbone_control/preregistration.md'
CONFIGURATIONS = {'ref': '8x256', 'deep_backbone': '14x192', 'shallow_backbone': '4x368'}
POOL_FILES = {'items': 'items.jsonl', 'key': 'key.json', 'report': 'report.json',
              'final': 'final.jsonl', 'primary': 'verdicts/gemini-3.8-flash-high.json',
              'secondary': 'verdicts/claude-cli/claude-sonnet-5-5.json',
              'adjudicator': 'verdicts/gemini-4-argon-high__dual.json'}
RULE = ('Compare grades only within that cohort, including paper/new-prompt breakdowns, '
        'never against historical judge versions.')


def expected_models(reference_only=False):
    """Return the exact planned model keys for five seeds and the requested configurations."""
    conditions = ('ref',) if reference_only else CONFIGURATIONS
    return {f'exp-{20261109 if c == "ref" else 20261116}-{c}-s{s}'
            for c in conditions for s in SEEDS}


def decode(payload, kind):
    """Decode one immutable byte snapshot; return data and its logical row count."""
    text = payload.decode('utf-8')
    if kind == 'text':
        return text, len(text.splitlines())
    if kind == 'csv':
        data = list(csv.DictReader(io.StringIO(text)))
    elif kind == 'jsonl':
        data = [json.loads(line) for line in text.splitlines() if line.strip()]
    elif kind == 'yaml':
        data = yaml.safe_load(text)
    else:
        data = json.loads(text)
    count = len(data) if isinstance(data, list) else 1
    if isinstance(data, dict):
        for field in ('verdicts', 'key'):
            if field in data:
                count = len(data[field])
                break
    return data, count


class TrackedInputs:
    """Read staged files with pinned checks and a deduplicated relative-path manifest."""

    def __init__(self, root):
        """Set the staging root and initialize an empty input ledger."""
        self.root = Path(root).resolve()
        self.records = {}

    def path(self, relative_path):
        """Resolve a relative input under staging; reject absolute paths and escaping symlinks."""
        relative = Path(relative_path)
        if relative.is_absolute() or '..' in relative.parts:
            raise ValueError(f'Input path must be relative: {relative_path}')
        path = (self.root / relative).resolve()
        if not path.is_relative_to(self.root):
            raise ValueError(f'Input escapes staging: {relative_path}')
        return path

    def read(self, relative_path, kind='json', pin=None):
        """Read bytes once, enforce any registry pin, and return decoded data without exporting it."""
        name = Path(relative_path).as_posix()
        path = self.path(name)
        if not path.is_file():
            raise ValueError(f'Missing staged input: {name}')
        payload = path.read_bytes()
        digest = hashlib.sha256(payload).hexdigest()
        data, count = decode(payload, kind)
        if pin and pin.get('sha256') and digest != pin['sha256']:
            raise ValueError(f'Pinned SHA-256 mismatch: {name}')
        if pin and pin.get('expected_count') is not None:
            if payload_count(payload, pin.get('kind', 'file')) != pin['expected_count']:
                raise ValueError(f'Pinned row count mismatch: {name}')
        record = {'path': name, 'sha256': digest, 'row_count': count}
        if name in self.records and record != self.records[name]:
            raise ValueError(f'Input changed during aggregation: {name}')
        self.records[name] = record
        return data

    def require(self, relative_path, kind='json', pin=None):
        """Record and validate an input, returning its path for the existing loaders."""
        self.read(relative_path, kind, pin)
        return self.path(relative_path)

    def verify_unchanged(self):
        """Reject mutations since tracking so downstream loader reads bind to the recorded bytes."""
        for name, record in self.records.items():
            if sha256(self.path(name)) != record['sha256']:
                raise ValueError(f'Input changed during aggregation: {name}')


def staged_registry(inputs):
    """Load both identity registries and the quoted rule; return spec and explicit identity tuples."""
    spec = inputs.read(REGISTRY, 'yaml')
    new = inputs.read(NEW_REGISTRY, 'yaml')['model_identities']
    identities = dict(spec['model_identities'])
    if identities.keys() & new.keys() or set(new) != expected_models() - expected_models(True):
        raise ValueError('P012 identity registry does not match the ten planned controls')
    identities.update(new)
    result = {m: (r['condition'], r['seed'], r['family']) for m, r in identities.items()}
    for model in expected_models():
        condition, seed, _ = result[model]
        if condition not in CONFIGURATIONS or model.rsplit('-s', 1)[1] != str(seed):
            raise ValueError(f'Incorrect cohort identity: {model}')
    registration = ' '.join(inputs.read(REGISTRATION, 'text').split())
    if RULE not in registration:
        raise ValueError('Within-cohort rule missing from staged registration')
    return spec, result


def pool_name(task, session):
    """Return the fixed relative pool directory for a task and grading session."""
    return f'runs/eval-{20261109 if session == 1 else 20261116}-judge_{task}_{"ours" if session == 1 else "p012"}'


def pool_paths(inputs, spec, task, session):
    """Track all seven required pool files, enforcing historical registry pins where present."""
    pins = next(p['files'] for p in spec['judges'] if p['task'] == task and p['cohort'] == 'ours')
    paths = {}
    for role, filename in POOL_FILES.items():
        name = f'{pool_name(task, session)}/{filename}'
        kind = 'jsonl' if role in ('items', 'final') else 'verdicts' if role in (
            'primary', 'secondary', 'adjudicator') else 'json'
        pin = pins.get(role) if session == 1 else None
        if pin and pin['path'] != name:
            raise ValueError(f'Historical registry path mismatch: {name}')
        paths[role] = inputs.require(name, kind, pin)
    return paths
