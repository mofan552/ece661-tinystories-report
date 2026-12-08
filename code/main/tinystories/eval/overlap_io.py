"""Corpus provenance, guarded CPU jobs and resumable checksum-bound artifacts."""

import fcntl
import os
import re
import sys
from contextlib import contextmanager
from pathlib import Path

import yaml

from tinystories.eval.samples import json_rows, original_rows
from tinystories.eval.text_ngrams import tokenizer_identity
from tinystories.io_utils import config_hash, file_info, read_json, write_json
from tinystories.paths import DEFAULT_ROOT, get_paths

CORPORA = ('cleaned_train', 'original_v1_train', 'train_topk',
           *(f'train_random_s{s}' for s in range(661, 666)))
DATA_CONFIG = Path(__file__).resolve().parents[2] / 'configs/data.yaml'


@contextmanager
def locked(path):
    """Exclusively lock a publication path for the lifetime of the context."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('a') as stream:
        fcntl.flock(stream, fcntl.LOCK_EX)
        yield


def require_duke(commit_sha):
    """Reject real CLI execution outside a Duke compute allocation or without SHA."""
    if (not os.environ.get('SLURM_JOB_ID') or not os.environ.get('SLURMD_NODENAME')
            or not get_paths().root.is_relative_to(Path(DEFAULT_ROOT))):
        raise ValueError('--apply requires Duke compute allocation and xtmp TS_ROOT')
    if not re.fullmatch('[0-9a-f]{40}', commit_sha):
        raise ValueError('Supply the committed rsync snapshot via --git-sha / TS_GIT_SHA')


def corpus_identity(name, paths=None):
    """Validate a named corpus against pinned P004/P007 files; return provenance."""
    if name not in CORPORA:
        raise ValueError(f'Unknown corpus: {name}')
    paths = paths or get_paths()
    manifest = read_json(paths.processed / 'manifest.json')
    dataset = yaml.safe_load(DATA_CONFIG.read_text())['dataset']
    if manifest['config']['dataset'] != dataset:
        raise ValueError('Corpus dataset revision differs from pinned data.yaml')
    files = {}
    if name == 'original_v1_train':
        path = paths.raw / 'TinyStories-train.txt'
        expected = manifest['source_files'][path.name]
        files[str(path)] = file_info(path)
        if files[str(path)] != expected:
            raise ValueError('Original V1 checksum mismatch')
    else:
        names = ['stories_train.jsonl']
        if name != 'cleaned_train':
            names.append(f'{name}_ids.txt')
        for filename in names:
            path = paths.processed / filename
            files[str(path)] = file_info(path)
            if files[str(path)] != manifest['outputs'].get(filename):
                raise ValueError(f'Corpus checksum mismatch: {filename}')
    return {'corpus': name, 'files': files, 'dataset': dataset,
            'prepared_manifest': file_info(paths.processed / 'manifest.json'),
            'tokenizer': tokenizer_identity()}


def corpus_rows(name, paths=None):
    """Yield named-corpus stories in source order; subset selection uses exact IDs."""
    if name not in CORPORA:
        raise ValueError(f'Unknown corpus: {name}')
    paths = paths or get_paths()
    if name == 'original_v1_train':
        yield from original_rows(paths.raw / 'TinyStories-train.txt')
        return
    wanted = None
    if name != 'cleaned_train':
        lines = (paths.processed / f'{name}_ids.txt').read_text().splitlines()
        wanted = set(lines)
        if len(wanted) != len(lines):
            raise ValueError('Duplicate subset IDs')
    for row in json_rows(paths.processed / 'stories_train.jsonl'):
        if wanted is None or row['id'] in wanted:
            if wanted is not None:
                wanted.remove(row['id'])
            yield row
    if wanted:
        raise ValueError(f'{len(wanted)} subset IDs missing from cleaned corpus')


def identity_content(value):
    """Return a JSON identity copy excluding only prepared_manifest at any depth."""
    if isinstance(value, dict):
        return {key: identity_content(item) for key, item in value.items()
                if key != 'prepared_manifest'}
    if isinstance(value, (list, tuple)):
        return [identity_content(item) for item in value]
    return value


def identity_fingerprint(identity):
    """Hash all material identity fields, excluding additive container provenance."""
    return config_hash(identity_content(identity))


def identity_matches(saved, current, fingerprint=...):
    """Compare identities; if supplied, verify a legacy or stable saved fingerprint too.

    With no saved identity, only an exact legacy/current or stable hash can prove
    compatibility. A stale legacy hash alone cannot safely establish equivalence.
    """
    if fingerprint is not ...:
        reference = current if saved is None else saved
        if fingerprint not in (config_hash(reference), identity_fingerprint(reference)):
            return False
        if saved is None:
            return True
    return identity_content(saved) == identity_content(current)


def checked_artifact(path, identity):
    """Return checksum-validated saved artifact, None if absent; reject stale data."""
    path = Path(path)
    if not path.exists():
        return None
    saved = read_json(path)
    if not identity_matches(saved.get('identity'), identity, saved['fingerprint']):
        raise ValueError(f'Artifact identity changed: {path}')
    payload = saved['payload']
    if config_hash(payload) != saved['payload_sha256']:
        raise ValueError(f'Artifact checksum mismatch: {path}')
    return payload


def save_artifact(path, identity, payload):
    """Publish identity and payload atomically with independent content checksums."""
    write_json(path, {'fingerprint': identity_fingerprint(identity), 'identity': identity,
                      'payload_sha256': config_hash(payload), 'payload': payload})


@contextmanager
def job_record(directory, commit_sha, identity):
    """Record command, seed, SHA and status for a guarded job; reject input drift."""
    directory = Path(directory)
    path = directory / 'run.json'
    record = read_json(path) if path.exists() else {
        'identity': identity, 'fingerprint': identity_fingerprint(identity)}
    if not identity_matches(record.get('identity'), identity, record.get('fingerprint')):
        raise ValueError('Run identity changed; choose a fresh run directory')
    # Keep saved provenance intact, including legacy fingerprint-only records.
    record.update(status='running', command=sys.argv, commit_sha=commit_sha,
                  seed=661, remote_dir=str(directory))
    record.pop('error', None)
    write_json(path, record)
    try:
        yield
    except Exception as error:
        record.update(status='failed', error=f'{type(error).__name__}: {error}')
        raise
    else:
        record['status'] = 'done'
    finally:
        write_json(path, record)
