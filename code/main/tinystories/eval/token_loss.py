"""E3 independent-story token NLL; Duke GPU execution is opt-in via --apply."""

import argparse
import csv
import hashlib
import json
import os
import re
import sys
from datetime import datetime
from itertools import product
from pathlib import Path

import numpy as np
import torch
import torch.nn.functional as functional

from tinystories.eval.generate import (
    DATA_CONFIG,
    REGISTRY,
    ROOT,
    load_model,
    load_yaml,
    locked,
    model_identity,
    update_job,
)
from tinystories.eval.samples import json_rows
from tinystories.filtering import rank_tokens
from tinystories.io_utils import (
    atomic_file,
    config_hash,
    file_info,
    read_json,
    safe_name,
    write_json,
)
from tinystories.paths import DEFAULT_ROOT, configure_cache, get_paths

POLICY = ROOT / 'references/eval/e3_groups_v1.yaml'
STORY_GROUPS = ('common_only', 'rare_containing')
TARGET_GROUPS = ('common', 'rare_observed', 'unseen_in_train', 'eos')
TERCILES = ('short', 'middle', 'long')
CACHE_NAMES = ('nll', 'offsets', 'target_ids', 'group_sums', 'group_counts',
               'story_group', 'length_tercile', 'word_counts', 'story_max_rank', 'story_ids')


def token_groups(ids, ranks, counts, k, eos):
    """Map target IDs to four disjoint groups; unseen and EOS override rank."""
    ids = np.asarray(ids)
    groups = np.where(ranks[ids] < k, 0, 1)
    groups[counts[ids] == 0] = 2
    groups[ids == eos] = 3
    return groups.astype(np.int8)


def validate_ranks(ranks, counts, k, eos):
    """Reject invalid counts/ranks/K; enforce the exact zero-based P007 ordering."""
    if (ranks.ndim != 1 or counts.shape != ranks.shape or counts.dtype.kind not in 'iu'
            or ranks.dtype.kind not in 'iu' or np.any(counts < 0)
            or not 0 <= eos < len(ranks) or not 0 < k < len(ranks)
            or counts[eos] != 0 or not np.array_equal(ranks, rank_tokens(counts, eos))):
        raise ValueError('Invalid P007 rank/count/EOS contract')


def prepare_stories(stories, ids, words, ranks, counts, k, eos, context, edges):
    """Validate full stories; return target IDs, offsets and full-story group metadata."""
    validate_ranks(ranks, counts, k, eos)
    if context < 2 or len(stories) == 0 or len(stories) != len(ids) or len(words) != len(ids):
        raise ValueError('Invalid stories/context/metadata lengths')
    if len(set(ids)) != len(ids) or any(not isinstance(i, str) or not i for i in ids):
        raise ValueError('Missing or duplicate story IDs')
    lengths = np.asarray([len(story) for story in stories], dtype=np.int64)
    maxima = []
    for story in stories:
        if (len(story) < 1 or np.any(story < 0) or np.any(story >= len(ranks))
                or story[-1] != eos or np.count_nonzero(story == eos) != 1):
            raise ValueError('Expected exactly one terminal EOS per story')
        maxima.append(int(ranks[story[:-1]].max()) if len(story) > 1 else -1)
    sizes = np.minimum(lengths, context) - 1
    offsets = np.concatenate(([0], np.cumsum(sizes, dtype=np.int64)))
    targets = np.concatenate([s[1:context] for s in stories]).astype(np.int32)
    maxima = np.asarray(maxima, dtype=np.int32)
    return {'stories': stories, 'story_ids': np.asarray(ids), 'offsets': offsets,
            'target_ids': targets, 'story_max_rank': maxima,
            'word_counts': np.asarray(words, dtype=np.int64),
            'story_group': (maxima >= k).astype(np.int8),
            'length_tercile': np.searchsorted(edges, words, side='right').astype(np.int8),
            'counts': {'stories': len(stories), 'targets': int(offsets[-1]),
                       'first_tokens_excluded': len(stories),
                       'truncated_stories': int(np.count_nonzero(lengths > context)),
                       'tokens_truncated': int(np.maximum(lengths - context, 0).sum()),
                       'eos_targets': int(np.count_nonzero(targets == eos)),
                       'eos_truncated': int(np.count_nonzero(lengths > context))}}


def score_batch(model, stories, eos, context=512):
    """Return fp32 NLL per shifted target; right padding and first tokens never count."""
    if context < 2 or not stories:
        raise ValueError('Positive batch and context >= 2 required')
    lengths = [min(len(story), context) for story in stories]
    if min(lengths) < 1:
        raise ValueError('Empty story has no input token')
    device = next(model.parameters()).device
    width = max(lengths)
    ids = torch.full((len(stories), width), eos, dtype=torch.long, device=device)
    mask = torch.zeros_like(ids)
    for row, (story, length) in enumerate(zip(stories, lengths, strict=True)):
        ids[row, :length] = torch.as_tensor(np.array(story[:length], copy=True),
                                           dtype=torch.long, device=device)
        mask[row, :length] = 1
    if width == 1:
        return [np.empty(0, dtype=np.float32) for _ in stories]
    with torch.inference_mode():
        logits = model(input_ids=ids, attention_mask=mask, use_cache=False).logits[:, :-1].float()
        losses = functional.cross_entropy(logits.reshape(-1, logits.shape[-1]),
                                           ids[:, 1:].reshape(-1), reduction='none')
        losses = losses.reshape(len(stories), width - 1)
        result = [losses[i, :length - 1].cpu().numpy().copy() for i, length in enumerate(lengths)]
    if any(not np.all(np.isfinite(loss)) or np.any(loss < 0) for loss in result):
        raise ValueError('Nonfinite or negative NLL')
    return result


def make_cache(data, losses, ranks, counts, k, eos):
    """Return fp16 token cache plus exact fp32 per-story/group sufficient statistics."""
    if len(losses) != len(data['story_ids']):
        raise ValueError('Loss/story count mismatch')
    sums = np.zeros((len(losses), 4), dtype=np.float32)
    totals = np.zeros((len(losses), 4), dtype=np.int64)
    for i, loss in enumerate(losses):
        first, stop = data['offsets'][i:i + 2]
        if len(loss) != stop - first:
            raise ValueError('Loss target offsets mismatch')
        groups = token_groups(data['target_ids'][first:stop], ranks, counts, k, eos)
        for group in range(4):
            sums[i, group] = np.sum(loss[groups == group], dtype=np.float32)
            totals[i, group] = np.count_nonzero(groups == group)
    values = np.concatenate(losses).astype(np.float32, copy=False)
    if not np.all(np.isfinite(values)) or np.any(values < 0) or np.any(values > 65504):
        raise ValueError('Loss is not finite nonnegative float16-representable NLL')
    cache = {name: data[name] for name in CACHE_NAMES if name in data}
    return cache | {'nll': values.astype(np.float16), 'group_sums': sums, 'group_counts': totals,
                    '_provenance': ranking_identity(ranks, counts, eos)}


def summarize(cache):
    """Return all cells and marginals; story_count counts distinct contributing stories."""
    rows = []
    for story, target, length in product(range(3), range(5), range(4)):
        selected = np.ones(len(cache['story_ids']), dtype=bool)
        if story < 2:
            selected &= cache['story_group'] == story
        if length < 3:
            selected &= cache['length_tercile'] == length
        counts = cache['group_counts'][selected]
        sums = cache['group_sums'][selected]
        if target < 4:
            counts, sums = counts[:, target], sums[:, target]
        else:
            counts = counts.sum(axis=1)
            sums = sums.sum(axis=1, dtype=np.float32)
        total = int(counts.sum())
        loss = float(sums.sum(dtype=np.float32))
        rows.append({'story_group': (*STORY_GROUPS, 'all')[story],
                     'target_group': (*TARGET_GROUPS, 'all')[target],
                     'length_tercile': (*TERCILES, 'all')[length],
                     'mean_nll': loss / total if total else None,
                     'target_count': total, 'story_count': int(np.count_nonzero(counts))})
    return rows


def save_cache(directory, cache):
    """Atomically save each numeric/Unicode cache array without pickle; return no value."""
    for name in CACHE_NAMES:
        with atomic_file(Path(directory) / f'{name}.npy', 'wb') as stream:
            np.save(stream, cache[name], allow_pickle=False)


def _load_cache_unchecked(directory):
    """Read the exact cached arrays, preserving float32 sufficient statistics."""
    return {name: np.load(Path(directory) / f'{name}.npy', allow_pickle=False)
            for name in CACHE_NAMES}


def load_cache(directory):
    """Return arrays and ranking provenance only after verifying the completed manifest."""
    directory = Path(directory)
    with locked(directory / '.token_loss.lock'):
        path = directory / 'manifest.json'
        if not path.is_file():
            raise ValueError('E3 cache requires a completed manifest')
        manifest = read_json(path)
        verify_completed_cache(directory, manifest)
        return _load_cache_unchecked(directory) | {'_provenance': manifest['cache_provenance']}


def regroup_cache(cache, ranks, counts, k, eos, length_edges=None):
    """Regroup cached fp16 NLL without inference; new sums include fp16 quantization."""
    validate_ranks(ranks, counts, k, eos)
    if cache.get('_provenance') != ranking_identity(ranks, counts, eos):
        raise ValueError('E3 cache ranking/counts/EOS provenance changed')
    data = cache | {'story_group': (cache['story_max_rank'] >= k).astype(np.int8)}
    if length_edges is not None:
        data['length_tercile'] = np.searchsorted(length_edges, cache['word_counts'],
                                                 side='right').astype(np.int8)
    losses = [cache['nll'][a:b].astype(np.float32) for a, b in
              zip(cache['offsets'][:-1], cache['offsets'][1:], strict=True)]
    return make_cache(data, losses, ranks, counts, k, eos)


def freeze_groups(path, policy, sources, words):
    """Freeze source-bound val tercile edges once; reject changes or tampered content."""
    words = np.asarray(words, dtype=np.int64)
    if len(words) == 0 or np.any(words < 0):
        raise ValueError('Missing or invalid validation word lengths')
    identity = {'policy': policy, 'sources': sources, 'words': words.tolist()}
    fingerprint = config_hash(identity)
    frozen = {'schema_version': 1, 'fingerprint': fingerprint, 'policy': policy,
              'sources': sources, 'val_stories': len(words),
              'word_counts_sha256': config_hash(words.tolist()),
              'length_edges': np.quantile(words, [1 / 3, 2 / 3], method='linear').tolist(),
              'length_rule': 'whitespace words; np.quantile linear; edge ties right'}
    with locked(Path(path).with_suffix('.lock')):
        if Path(path).exists():
            saved = read_json(path)
            # Additive split registrations change the container manifest, not E3 inputs.
            candidate = dict(frozen, sources=dict(sources))
            candidate['sources']['manifest'] = saved['sources'].get('manifest')
            if 'manifest' not in saved['sources']:
                candidate['sources'].pop('manifest')
            candidate['fingerprint'] = config_hash({
                'policy': policy, 'sources': candidate['sources'], 'words': words.tolist()})
            if saved != candidate:
                raise ValueError('E3 group freeze changed; do not mix sources or policies')
            return saved
        else:
            write_json(path, frozen)
    return frozen


def checked_sources(processed, policy, data_config):
    """Verify P004 val and P007 ranks/counts against both registered manifests and pins."""
    manifest = read_json(processed / 'manifest.json')
    p007 = manifest['derived_splits']['p007']
    expected_source = {'p004_fingerprint': manifest['fingerprint'],
                       'tokenizer': manifest['tokenizer'],
                       'train_assets': {name: manifest['outputs'].get(name) for name in
                           ('train.bin', 'train_offsets.npy', 'stories_train.jsonl')}}
    if (manifest['tokenizer'] != data_config['tokenizer']
            or manifest['config']['dataset'] != data_config['dataset']
            or p007['k'] != policy['k'] or p007['source'] != expected_source
            or not p007.get('parameters')
            or p007['fingerprint'] != config_hash({'source': p007['source'],
                                                   'parameters': p007['parameters']})):
        raise ValueError('P004/P007 tokenizer, data revision, K or fingerprint mismatch')
    names = ('val.bin', 'val_offsets.npy', 'stories_val.jsonl',
             'token_rank.npy', 'token_counts.npy', 'story_max_rank.npy', 'filter_report.json')
    outputs = {name: file_info(processed / name) for name in names}
    for name, info in outputs.items():
        if info != manifest['outputs'].get(name):
            raise ValueError(f'Source checksum mismatch: {name}')
        if name in names[3:] and info != p007['outputs'].get(name):
            raise ValueError(f'P007 registered checksum mismatch: {name}')
        if name in policy['source_hashes'] and info['sha256'] != policy['source_hashes'][name]:
            raise ValueError(f'Frozen source hash mismatch: {name}')
    for name, info in p007['source']['train_assets'].items():
        if info != manifest['outputs'].get(name) or info != file_info(processed / name):
            raise ValueError(f'P007 cleaned-train source checksum mismatch: {name}')
        if name in policy['source_hashes'] and info['sha256'] != policy['source_hashes'][name]:
            raise ValueError(f'Frozen cleaned-train source hash mismatch: {name}')
    report = read_json(processed / 'filter_report.json')
    if report['k'] != policy['k'] or report['fingerprint'] != p007['fingerprint']:
        raise ValueError('P007 report identity mismatch')
    return {'outputs': outputs, 'manifest': file_info(processed / 'manifest.json'),
            'train_assets': p007['source']['train_assets'], 'p007_fingerprint': p007['fingerprint'],
            'tokenizer': manifest['tokenizer'], 'dataset': data_config['dataset']}


def prepare_job(paths, policy_path=POLICY):
    """Verify official val and frozen ranks; freeze shared definitions before scoring."""
    policy = load_yaml(policy_path)
    data_config = load_yaml(DATA_CONFIG)
    sources = checked_sources(paths.processed, policy, data_config)
    ranks = np.load(paths.processed / 'token_rank.npy', allow_pickle=False)
    counts = np.load(paths.processed / 'token_counts.npy', allow_pickle=False)
    if len(ranks) != data_config['tokenizer']['vocab_size']:
        raise ValueError('Rank vocabulary differs from pinned tokenizer')
    offsets = np.load(paths.processed / 'val_offsets.npy', allow_pickle=False)
    tokens = np.memmap(paths.processed / 'val.bin', dtype='<u2', mode='r')
    metadata = list(json_rows(paths.processed / 'stories_val.jsonl'))
    if (len(metadata) != policy['val_stories'] or offsets.ndim != 1
            or offsets.dtype.kind not in 'iu' or len(offsets) != len(metadata) + 1
            or offsets[0] != 0 or offsets[-1] != len(tokens) or np.any(np.diff(offsets) <= 0)
            or not np.array_equal(np.diff(offsets), [row['n_tokens'] for row in metadata])):
        raise ValueError('Official val story count/offset/metadata mismatch')
    words = [len(row['text'].split()) for row in metadata]
    stories = [tokens[a:b] for a, b in zip(offsets[:-1], offsets[1:], strict=True)]
    data = prepare_stories(stories, [row['id'] for row in metadata], words, ranks, counts,
                           policy['k'], policy['eos'], policy['context_tokens'],
                           np.quantile(words, [1 / 3, 2 / 3], method='linear'))
    frozen = freeze_groups(paths.runs / 'e3_groups_v1.json', policy,
                           sources | {'policy': file_info(policy_path)}, words)
    return data, ranks, counts, frozen, data_config


def verify_outputs(directory, outputs):
    """Fail closed if any registered cache, batch or summary is missing or changed."""
    for name, expected in outputs.items():
        path = Path(directory) / name
        if not path.is_file() or file_info(path) != expected:
            raise ValueError(f'E3 output checksum mismatch: {name}')


def batch_data(data, first, stop):
    """Slice prepared stories and target arrays into an offset-rebased cache batch."""
    begin, end = data['offsets'][[first, stop]]
    result = {name: data[name][first:stop] for name in
              ('story_ids', 'word_counts', 'story_max_rank', 'story_group', 'length_tercile')}
    return result | {'stories': data['stories'][first:stop],
                     'offsets': data['offsets'][first:stop + 1] - begin,
                     'target_ids': data['target_ids'][begin:end]}


def publish_batch(directory, first, stop, cache, manifest):
    """Publish an atomic batch then register it; orphan batches are safely recomputed."""
    name = f'batches/batch_{first:08d}.npz'
    with atomic_file(directory / name, 'wb') as stream:
        np.savez(stream, **{name: cache[name] for name in CACHE_NAMES})
    manifest['batches'].append({'first': first, 'stop': stop, 'name': name,
                                'file': file_info(directory / name)})
    manifest['completed_stories'] = stop
    write_json(directory / 'manifest.json', manifest)


def merge_batches(directory, manifest):
    """Merge completed cache batches in story order; return arrays with global offsets."""
    pieces = {name: [] for name in CACHE_NAMES}
    target_offset = 0
    offsets = [np.array([0], dtype=np.int64)]
    for batch in manifest['batches']:
        with np.load(directory / batch['name'], allow_pickle=False) as saved:
            offsets.append(saved['offsets'][1:] + target_offset)
            target_offset += int(saved['offsets'][-1])
            for name in CACHE_NAMES:
                if name != 'offsets':
                    pieces[name].append(saved[name])
    return {name: np.concatenate(offsets if name == 'offsets' else pieces[name])
            for name in CACHE_NAMES}


def publish_summary(directory, cache):
    """Write deterministic tidy cells/marginals; empty means remain blank, never zero."""
    rows = summarize(cache)
    with atomic_file(directory / 'summary.csv') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def verify_completed_cache(directory, manifest):
    """Require completion, bound provenance, contiguous coverage and all registered hashes."""
    required = {f'{name}.npy' for name in CACHE_NAMES} | {'summary.csv', 'groups.json'}
    if (manifest.get('status') != 'done'
            or manifest.get('completed_stories') != manifest.get('counts', {}).get('stories')
            or set(manifest.get('outputs', {})) != required):
        raise ValueError('Incomplete E3 cache manifest')
    if config_hash(manifest['inputs']) != manifest['fingerprint']:
        raise ValueError('E3 cache input fingerprint changed')
    provenance = {key: manifest['inputs'][key] for key in ('rank_sha256', 'counts_sha256', 'eos')}
    if manifest.get('cache_provenance') != provenance:
        raise ValueError('E3 cache ranking/counts/EOS provenance missing or changed')
    position = 0
    for batch in manifest['batches']:
        if batch['first'] != position or not position < batch['stop'] <= manifest['completed_stories']:
            raise ValueError('Incomplete E3 batch coverage')
        verify_outputs(directory, {batch['name']: batch['file']})
        position = batch['stop']
    if position != manifest['completed_stories']:
        raise ValueError('Incomplete E3 cache coverage')
    verify_outputs(directory, manifest['outputs'])


def resume_state(directory, fingerprint, inputs, data):
    """Validate identity, checksum-bound batches and exact contiguous resume coverage."""
    path = directory / 'manifest.json'
    manifest = read_json(path) if path.exists() else {
        'schema_version': 1, 'fingerprint': fingerprint, 'inputs': inputs, 'status': 'running',
        'counts': data['counts'], 'completed_stories': 0, 'batches': [], 'outputs': {},
        'cache_provenance': {key: inputs[key] for key in ('rank_sha256', 'counts_sha256', 'eos')}}
    if (manifest['fingerprint'] != fingerprint
            or config_hash(manifest['inputs']) != manifest['fingerprint']
            or manifest.get('cache_provenance') != {
                key: inputs[key] for key in ('rank_sha256', 'counts_sha256', 'eos')}):
        raise ValueError('E3 model/inputs changed; choose a fresh run ID')
    if manifest['status'] == 'done':
        verify_completed_cache(directory, manifest)
        if manifest['completed_stories'] != len(data['story_ids']):
            raise ValueError('Incomplete E3 model marked done')
        return manifest
    position = 0
    for batch in manifest['batches']:
        if batch['first'] != position or not position < batch['stop'] <= len(data['story_ids']):
            raise ValueError('Invalid E3 batch resume coverage')
        verify_outputs(directory, {batch['name']: batch['file']})
        position = batch['stop']
    if position != manifest['completed_stories']:
        raise ValueError('Invalid completed story count')
    return manifest


def reconcile_run_record(directory, inputs):
    """Repair the model run record from a verified completed manifest; preserve metadata."""
    path = directory / 'run.json'
    record = read_json(path) if path.exists() else {
        'command': sys.argv, 'commit_sha': inputs.get('commit_sha'), 'seed': 661,
        'remote_dir': str(directory), 'model': inputs.get('model')}
    if record.get('status') != 'done' or 'error' in record:
        record['status'] = 'done'
        record.pop('error', None)
        write_json(path, record)


def evaluate_model(directory, data, ranks, counts, k, eos, inputs, loader,
                   batch_size=8, context=512):
    """Resume one checksum-bound model; loader is called only for missing GPU batches."""
    if batch_size < 1 or context < 2:
        raise ValueError('Invalid batch size or context')
    directory = Path(directory)
    complete_inputs = inputs | {'context': context, 'k': k, 'eos': eos,
        'data_sha256': array_identity([*data['stories'], *(data[name] for name in
            ('target_ids', 'offsets', 'story_ids', 'word_counts', 'story_max_rank',
             'story_group', 'length_tercile'))]),
        'rank_sha256': array_identity([ranks]), 'counts_sha256': array_identity([counts])}
    with locked(directory / '.token_loss.lock'):
        manifest = resume_state(directory, config_hash(complete_inputs), complete_inputs, data)
        if manifest['status'] == 'done':
            reconcile_run_record(directory, manifest['inputs'])
            return 'skipped'
        record = {'status': 'running', 'command': sys.argv, 'commit_sha': inputs.get('commit_sha'),
                  'seed': 661, 'remote_dir': str(directory), 'model': inputs.get('model')}
        write_json(directory / 'run.json', record)
        try:
            run_missing_batches(directory, data, ranks, counts, k, eos, context,
                                batch_size, loader, manifest)
            cache = merge_batches(directory, manifest)
            save_cache(directory, cache)
            publish_summary(directory, cache)
            write_json(directory / 'groups.json', inputs.get('groups', {'k': k, 'eos': eos}))
            manifest.update(status='done', outputs={name: file_info(directory / name) for name in
                [*(f'{n}.npy' for n in CACHE_NAMES), 'summary.csv', 'groups.json']})
            manifest.pop('error', None)
            record['status'] = 'done'
            write_json(directory / 'manifest.json', manifest)
        except Exception as error:
            manifest.update(status='failed', error=f'{type(error).__name__}: {error}')
            record.update(status='failed', error=manifest['error'])
            write_json(directory / 'manifest.json', manifest)
            raise
        finally:
            write_json(directory / 'run.json', record)
    return 'done'


def array_identity(arrays):
    """Hash typed/shape-bound array bytes, including first-token contexts, in bounded memory."""
    digest = hashlib.sha256()
    for array in arrays:
        array = np.asarray(array)
        digest.update(json.dumps([array.dtype.str, array.shape]).encode() + b'\n')
        digest.update(np.ascontiguousarray(array).tobytes())
    return digest.hexdigest()


def ranking_identity(ranks, counts, eos):
    """Return dtype/shape-bound rank and count hashes plus the structural EOS ID."""
    return {'rank_sha256': array_identity([ranks]), 'counts_sha256': array_identity([counts]),
            'eos': int(eos)}


def run_missing_batches(directory, data, ranks, counts, k, eos, context,
                        batch_size, loader, manifest):
    """Load weights once if needed; checkpoint each completed independent story batch."""
    first = manifest['completed_stories']
    if first == len(data['story_ids']):
        return
    model, proof = loader()
    model.eval()
    manifest.update(status='running', tokenizer_verification=proof)
    write_json(directory / 'manifest.json', manifest)
    for start in range(first, len(data['story_ids']), batch_size):
        stop = min(start + batch_size, len(data['story_ids']))
        batch = batch_data(data, start, stop)
        loss = score_batch(model, batch['stories'], eos, context)
        cache = make_cache(batch, loss, ranks, counts, k, eos)
        publish_batch(directory, start, stop, cache, manifest)
    del model


def checkpoint_identity(spec, paths):
    """Bind local state hash or the actual downloaded release weight/config file hashes."""
    identity = model_identity(spec, paths)
    if spec['kind'] != 'released':
        return identity
    from transformers.utils.hub import cached_file

    options = {'revision': spec['revision']}
    config = cached_file(spec['name'], 'config.json', **options)
    weights = cached_file(spec['name'], 'model.safetensors',
                          _raise_exceptions_for_missing_entries=False, **options)
    if weights is None:
        weights = cached_file(spec['name'], 'pytorch_model.bin', **options)
    return identity | {'config': file_info(config), 'weights': file_info(weights)}


def execute_job(models, args):
    """Execute allocated Duke work; no training, corpus downloads, or Git operations."""
    configure_cache()
    paths = get_paths()
    directory = paths.runs / args.run_id
    update_job(directory, args, plan={m['key']: ['e3'] for m in models})
    try:
        data, ranks, counts, frozen, data_config = prepare_job(paths, args.groups)
        execute_models(models, args, paths, directory, data, ranks, counts, frozen, data_config)
    except Exception as error:
        update_job(directory, args, error=f'{type(error).__name__}: {error}')
        raise


def execute_models(models, args, paths, directory, data, ranks, counts, frozen, data_config):
    """Run registered E3 models with per-model failures and shared parent job states."""
    policy = frozen['policy']
    for spec in models:
        try:
            identity = checkpoint_identity(spec, paths)
            inputs = {'model': identity, 'spec': spec, 'commit_sha': args.git_sha,
                  'groups': frozen, 'policy_file': file_info(args.groups),
                  'data_config': data_config, 'batch_size': args.batch_size}

            def loader():
                """Reuse round-two training-tokenizer verification and weight loading."""
                model, tokenizer = load_model(spec, paths, data_config)
                return model, tokenizer._p005_identity

            evaluate_model(directory / safe_name(spec['key']), data, ranks, counts,
                       policy['k'], policy['eos'], inputs, loader,
                       args.batch_size, policy['context_tokens'])
            update_job(directory, args, model=spec['key'])
            torch.cuda.empty_cache()
        except Exception as error:
            update_job(directory, args, model=spec['key'], error=str(error))
            raise


def main(argv=None):
    """Preview without writes; require a Duke GPU allocation and SHA for --apply."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('model_key')
    parser.add_argument('--registry', type=Path, default=REGISTRY)
    parser.add_argument('--groups', type=Path, default=POLICY)
    parser.add_argument('--batch-size', type=int, default=8)
    parser.add_argument('--run-id')
    parser.add_argument('--git-sha', default=os.environ.get('TS_GIT_SHA', ''))
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args(argv)
    if args.apply and not args.run_id:
        parser.error('--apply requires an explicit --run-id for restart stability')
    if args.run_id is None:
        args.run_id = f'eval-{datetime.now():%Y%m%d}-token-loss'
    candidates = [m for m in load_yaml(args.registry)['models'] if m['key'] != 'gpt2_xl']
    models = candidates if args.model_key == 'all' else [
        m for m in candidates if m['key'] == args.model_key]
    if not models or args.batch_size < 1:
        parser.error('Unknown/excluded E3 model or nonpositive batch size')
    safe_name(args.run_id)
    if not args.apply:
        print(json.dumps({'status': 'dry_run', 'run_id': args.run_id,
                          'models': [m['key'] for m in models]}))
        return 0
    if (not os.environ.get('SLURM_JOB_ID') or not os.environ.get('SLURMD_NODENAME')
            or not torch.cuda.is_available()
            or not get_paths().root.is_relative_to(Path(DEFAULT_ROOT))):
        parser.error('--apply requires an allocated Duke SLURM GPU at xtmp; no local experiments')
    if not re.fullmatch('[0-9a-f]{40}', args.git_sha):
        parser.error('--git-sha / TS_GIT_SHA must identify the committed rsync snapshot')
    execute_job(models, args)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
