"""Checked runtime histories and explicitly authorized, atomic CLI migrations."""

import json
import sys
from copy import deepcopy
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT / 'code/main') not in sys.path:
    sys.path.insert(0, str(ROOT / 'code/main'))

from tinystories.io_utils import config_hash, file_info, write_json  # noqa: E402

RUNTIME_VERSION_FIELDS = {'agy_version', 'claude_version', 'executable', 'version_command'}


def cli_version(identity):
    """Return the single recorded CLI version, requiring protocol agreement when present."""
    runtime = identity.get('runtime', {})
    versions = [runtime[k] for k in ('agy_version', 'claude_version') if k in runtime]
    if len(versions) != 1 or not isinstance(versions[0], str) or not versions[0].strip():
        raise ValueError('Judge inputs/settings changed; runtime requires one CLI version string')
    if 'cli_version' in identity['protocol'] and identity['protocol']['cli_version'] != versions[0]:
        raise ValueError('Judge inputs/settings changed; protocol.cli_version disagrees with runtime')
    return versions[0]


def validate_identity(identity, fingerprint):
    """Check saved identity integrity and required frozen population binding; return None."""
    if (not isinstance(identity, dict) or not isinstance(identity.get('items_sha256'), str)
            or not identity['items_sha256']):
        raise ValueError('Checkpoint identity requires items_sha256')
    if fingerprint != config_hash(identity):
        raise ValueError('Checkpoint fingerprint does not match saved identity')
    if not isinstance(identity.get('protocol'), dict) or not isinstance(identity.get('runtime'), dict):
        raise ValueError('Checkpoint requires protocol and runtime objects')
    cli_version(identity)


def unique_ids(ids, label):
    """Return validated unique string IDs or raise a labelled checkpoint error."""
    if not isinstance(ids, list) or any(not isinstance(u, str) or not u for u in ids):
        raise ValueError(f'Invalid {label} IDs')
    if len(ids) != len(set(ids)):
        raise ValueError(f'Duplicate {label} IDs')
    return set(ids)


def validate_checkpoint(saved, items):
    """Validate integrity, disjoint history and membership in verdicts/frozen items on each load."""
    if not isinstance(saved, dict):
        raise ValueError('Invalid checkpoint object')
    validate_identity(saved.get('identity'), saved.get('fingerprint'))
    verdicts = saved.get('verdicts')
    if not isinstance(verdicts, list) or any(not isinstance(v, dict) for v in verdicts):
        raise ValueError('Invalid verdict objects')
    verdict_ids = unique_ids([v.get('item_id') for v in verdicts], 'verdict')
    population = unique_ids([i['item_id'] for i in items], 'frozen item')
    if verdict_ids - population:
        raise ValueError('Foreign saved verdict IDs outside frozen items')
    history = saved.get('runtime_history', [])
    if not isinstance(history, list):
        raise ValueError('Invalid runtime_history')
    previous = set()
    for segment in history:
        if not isinstance(segment, dict):
            raise ValueError('Invalid runtime history segment')
        validate_identity(segment.get('identity'), segment.get('fingerprint'))
        if segment.get('runtime') != segment['identity']['runtime']:
            raise ValueError('Runtime history runtime/identity mismatch')
        ids = unique_ids(segment.get('item_ids'), 'history')
        if ids & previous or ids - verdict_ids or ids - population:
            raise ValueError('Overlapping or foreign runtime history IDs')
        if not isinstance(segment.get('ended_at'), str):
            raise ValueError('Runtime history requires switch timestamp')
        previous.update(ids)
    counts = sum(len(s['item_ids']) for s in history) + len(verdict_ids - previous)
    if counts != len(verdicts):
        raise ValueError('Runtime segment counts do not sum to verdict count')


def frozen_identity(identity):
    """Return identity without known version-derived fields, preserving all other settings."""
    return identity | {
        'runtime': {k: v for k, v in identity['runtime'].items() if k not in RUNTIME_VERSION_FIELDS},
        'protocol': {k: v for k, v in identity['protocol'].items() if k != 'cli_version'}}


def segment_item_ids(saved):
    """Return current-segment IDs after validation, preserving saved verdict order."""
    previous = {uid for segment in saved.get('runtime_history', []) for uid in segment['item_ids']}
    return [v['item_id'] for v in saved['verdicts'] if v['item_id'] not in previous]


def authorize_change(saved, identity, accept, from_version, to_version):
    """Require unchanged frozen settings and an explicit exact version pair for migration."""
    message = 'Judge inputs/settings changed; choose a fresh preparation'
    if not accept:
        raise ValueError(message)
    old, new = frozen_identity(saved['identity']), frozen_identity(identity)
    differing = sorted(k for k in old.keys() | new.keys()
                       if k not in old or k not in new or config_hash(old[k]) != config_hash(new[k]))
    if differing:
        raise ValueError(f'{message}; differing top-level keys: {", ".join(differing)}')
    old_version, new_version = cli_version(saved['identity']), cli_version(identity)
    if old_version == new_version:
        raise ValueError(f'{message}; executable/version_command require a version change')
    if from_version != old_version or to_version != new_version:
        raise ValueError(f'{message}; require exact --runtime-change-from and --runtime-change-to')


def resume_runtime(saved, identity, target, accept_runtime_change=False, *, items,
                   runtime_change_from=None, runtime_change_to=None):
    """Persist a separate migrated candidate before updating saved; a same-runtime flag is a no-op."""
    validate_checkpoint(saved, items)
    fingerprint = config_hash(identity)
    if saved['fingerprint'] == fingerprint:
        return
    validate_identity(identity, fingerprint)
    authorize_change(saved, identity, accept_runtime_change, runtime_change_from, runtime_change_to)
    binary = file_info(identity['runtime']['executable'])
    segment = {'runtime': saved['identity']['runtime'], 'identity': saved['identity'],
               'fingerprint': saved['fingerprint'], 'item_ids': segment_item_ids(saved),
               'ended_at': datetime.now(timezone.utc).isoformat(),
               'to_executable_sha256': binary['sha256'], 'to_executable_size': binary['bytes']}
    candidate = deepcopy(saved)
    candidate['runtime_history'] = [*candidate.get('runtime_history', []), deepcopy(segment)]
    candidate.update(identity=deepcopy(identity), fingerprint=fingerprint)
    validate_checkpoint(candidate, items)
    write_json(target, candidate)
    saved.clear()
    saved.update(candidate)


def runtime_segments(saved, items):
    """Return ordered CLI versions/counts only after checkpoint and membership validation."""
    validate_checkpoint(saved, items)
    segments = [(s['identity'], len(s['item_ids'])) for s in saved.get('runtime_history', [])]
    segments.append((saved['identity'], len(segment_item_ids(saved))))
    return [{'cli_version': cli_version(identity), 'item_count': count} for identity, count in segments]


def judge_segments(paths, items):
    """Return checked per-judge segments for existing report inputs and frozen public items."""
    result = {}
    for model, path in paths.items():
        if path is not None and Path(path).exists():
            saved = json.loads(path.read_text())
            if saved['identity']['protocol'].get('model_id') != model:
                raise ValueError('Report judge identity mismatch')
            result[model] = runtime_segments(saved, items)
    return result
