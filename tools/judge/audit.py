"""Private, frozen audit panels matched across conditions within training seeds."""

import json
import os
import random
import re
from collections import Counter, defaultdict
from pathlib import Path

from tinystories.io_utils import atomic_file, config_hash, file_info, read_json

TRAINING_SEED = re.compile(r'-s(66[1-5])(?=-|$)')
RULE = ('Common prompt/replicate cells within training seed; random panels seeded by '
        'base seed + training seed; released models share base-seed panel; E1 category balanced')


def training_seed(model):
    """Parse a model key; return its training seed, or None for released models."""
    match = TRAINING_SEED.search(model)
    return int(match[1]) if match else None


def private_pool(directory, task, items):
    """Validate preparation key against public items; return key data and pool fingerprint."""
    directory = Path(directory)
    manifest = read_json(directory / 'prepare_manifest.json')
    key_path = directory / 'key.json'
    if file_info(key_path) != manifest['key']:
        raise ValueError('Private key hash mismatch')
    data = read_json(key_path)
    if data['task'] != task or set(data['key']) != {i['item_id'] for i in items}:
        raise ValueError('Private key task/items mismatch')
    fingerprint = config_hash({'task': task, 'items': manifest['items'], 'key': manifest['key']})
    return data, fingerprint


def model_cells(items, key):
    """Index private pool metadata; return category/prompt/replicate cells per model."""
    models = defaultdict(dict)
    for item in items:
        uid = item['item_id']
        row = key[uid]
        replicate = row.get('replicate', row.get('sample_index', row.get('seed')))
        cell = (item['category'], row['prompt_id'], config_hash(replicate))
        if not isinstance(row['prompt_id'], str) or cell in models[row['model_key']]:
            raise ValueError('Missing prompt ID or duplicate model/prompt/replicate cell')
        models[row['model_key']][cell] = uid
    return models


def panel_cells(common, task, per_model, seed):
    """Sample sorted common cells with a local RNG; return a category-balanced E1 panel."""
    rng = random.Random(seed)
    if task == 'c9':
        if len(common) < per_model:
            raise ValueError('Insufficient common cells for audit panel')
        return rng.sample(sorted(common), per_model)
    categories = sorted({c[0] for c in common})
    if len(categories) != 3 or per_model % 3:
        raise ValueError('E1 needs three categories and --per-model divisible by 3')
    selected = []
    for category in categories:
        available = sorted(c for c in common if c[0] == category)
        if len(available) < per_model // 3:
            raise ValueError('Insufficient common cells in E1 category')
        selected.extend(rng.sample(available, per_model // 3))
    return selected


def choose_ids(items, key, task, seed, per_model):
    """Select matched panels; return IDs in frozen public order and per-model counts."""
    models = model_cells(items, key)
    cohorts = defaultdict(list)
    for model in sorted(models):
        cohorts[training_seed(model)].append(model)
    selected = set()
    for train_seed, cohort in cohorts.items():
        common = set.intersection(*(set(models[m]) for m in cohort))
        cells = panel_cells(common, task, per_model, seed + (train_seed or 0))
        selected.update(models[model][cell] for model in cohort for cell in cells)
    ids = [item['item_id'] for item in items if item['item_id'] in selected]
    counts = dict(Counter(key[uid]['model_key'] for uid in ids))
    return ids, counts


def select_audit(directory, task, items, seed=661, per_model=None, allow_existing_verdicts=False):
    """Freeze a private deterministic panel; return manifest, rejecting scores unless overridden."""
    directory = Path(directory)
    per_model = per_model if per_model is not None else (9 if task == 'e1' else 30)
    if type(per_model) is not int or per_model < 1:
        raise ValueError('--per-model must be positive')
    existing = sorted(p.name for p in (directory / 'verdicts').glob('*.json'))
    if existing and not allow_existing_verdicts:
        raise ValueError('Verdicts already exist; select before scores or use --allow-existing-verdicts')
    data, pool = private_pool(directory, task, items)
    ids, counts = choose_ids(items, data['key'], task, seed, per_model)
    body = {'schema_version': 1, 'task': task, 'seed': seed, 'per_model': per_model,
            'selection_rule': RULE, 'pool_fingerprint': pool, 'item_ids': ids,
            'count': len(ids), 'counts_by_model': counts,
            'counts_by_category': dict(Counter(i['category'] for i in items if i['item_id'] in ids)),
            'allow_existing_verdicts': allow_existing_verdicts, 'existing_verdict_files': existing}
    value = body | {'subset_hash': config_hash(body)}
    target = directory / 'audit_subset.json'
    if target.exists():
        if read_json(target) != value:
            raise ValueError('Audit selection is frozen; choose a fresh preparation')
        return value
    with atomic_file(target) as stream:
        os.fchmod(stream.fileno(), 0o600)
        json.dump(value, stream, indent=2, sort_keys=True)
        stream.write('\n')
    return value


def extend_refusals(directory, task, items, judge, verdicts):
    """Extend an existing frozen panel with validated refusal IDs; return recorded new selection."""
    from protocol import is_refused

    directory = Path(directory)
    load_audit(directory, task, items)
    target = directory / 'audit_subset.json'
    previous = read_json(target)
    refused = [i['item_id'] for i in items if is_refused(verdicts[i['item_id']])]
    known = set(previous.get('refused_item_ids', []))
    if set(refused) <= known:
        return previous
    all_refused = known | set(refused)
    wanted = set(previous['item_ids']) | all_refused
    data, _ = private_pool(directory, task, items)
    body = {k: v for k, v in previous.items() if k != 'subset_hash'}
    body.update(refused_item_ids=[i['item_id'] for i in items if i['item_id'] in all_refused],
                item_ids=[i['item_id'] for i in items if i['item_id'] in wanted],
                count=len(wanted),
                counts_by_model=dict(Counter(data['key'][u]['model_key'] for u in wanted)),
                counts_by_category=dict(Counter(i['category'] for i in items
                                                if i['item_id'] in wanted)))
    extension = {'judge': judge, 'refused_item_ids': refused,
                 'verdict_file': file_info(directory / 'verdicts' / f'{judge}.json'),
                 'previous_subset_hash': previous['subset_hash'],
                 'previous_item_ids': previous['item_ids'],
                 'existing_verdict_files': sorted(p.name for p in
                                                  (directory / 'verdicts').glob('*.json')),
                 'reason': 'C5 provider refusal addendum; post-verdict inclusion'}
    body['refusal_extensions'] = [*previous.get('refusal_extensions', []), extension]
    value = body | {'subset_hash': config_hash(body)}
    with atomic_file(target) as stream:
        os.fchmod(stream.fileno(), 0o600)
        json.dump(value, stream, indent=2, sort_keys=True)
        stream.write('\n')
    return value


def load_audit(directory, task, items):
    """Validate a private subset and pool binding; return selected public items and subset hash."""
    value = read_json(Path(directory) / 'audit_subset.json')
    body = {k: v for k, v in value.items() if k != 'subset_hash'}
    data, pool = private_pool(directory, task, items)
    if (value['subset_hash'] != config_hash(body) or value['task'] != task
            or value['pool_fingerprint'] != pool or value['selection_rule'] != RULE):
        raise ValueError('Audit subset hash/task/pool mismatch')
    ids, counts = choose_ids(items, data['key'], task, value['seed'], value['per_model'])
    if 'refused_item_ids' in value:
        refused = value['refused_item_ids']
        recorded = {u for e in value['refusal_extensions'] for u in e['refused_item_ids']}
        if (len(refused) != len(set(refused)) or set(refused) != recorded
                or set(refused) - {i['item_id'] for i in items}):
            raise ValueError('Invalid refused audit IDs')
        wanted = set(ids) | set(refused)
        ids = [i['item_id'] for i in items if i['item_id'] in wanted]
        counts = dict(Counter(data['key'][u]['model_key'] for u in ids))
    if ids != value['item_ids'] or counts != value['counts_by_model'] or len(ids) != value['count']:
        raise ValueError('Audit subset selection mismatch')
    wanted = set(ids)
    return [i for i in items if i['item_id'] in wanted], value['subset_hash']


def resume_extended_audit(directory, saved, identity, items):
    """Rebind only a recorded ancestor panel with unchanged protocol/runtime; return checkpoint."""
    from runtime_segments import validate_checkpoint

    validate_checkpoint(saved, items)
    if saved['fingerprint'] == config_hash(identity):
        return saved
    audit = read_json(Path(directory) / 'audit_subset.json')
    for extension in audit.get('refusal_extensions', []):
        previous = set(extension['previous_item_ids'])
        old_identity = identity | {
            'subset_sha256': extension['previous_subset_hash'],
            'items_sha256': config_hash([i for i in items if i['item_id'] in previous])}
        if saved['identity'] == old_identity and saved['fingerprint'] == config_hash(old_identity):
            return saved | {'identity': identity, 'fingerprint': config_hash(identity)}
    return saved
