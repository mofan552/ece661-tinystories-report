"""Deterministic shared E2 samples, preserving exact character boundaries."""

import hashlib
import json
import random
import re
from pathlib import Path

from tinystories.data_prep import source_stories
from tinystories.io_utils import config_hash, file_info, read_json, write_json


def json_rows(path):
    """Yield JSONL records from path, rejecting malformed lines via json.loads."""
    with Path(path).open(encoding='utf-8') as stream:
        for line in stream:
            if line.strip():
                yield json.loads(line)


def prefix_split(text):
    """Return exact prefix, continuation and character offset at floor(40% words)."""
    matches = list(re.finditer(r'\S+', text))
    count = len(matches) * 2 // 5
    if count == 0:
        raise ValueError('Story too short for a nonempty 40% prefix')
    offset = matches[count - 1].end()
    return text[:offset], text[offset:], offset


def reservoir(rows, count=100, seed=661):
    """Return a seed-fixed bounded reservoir of distinct row positions; fail if short."""
    if count < 1:
        raise ValueError('Sample count must be positive')
    rng, chosen = random.Random(seed), []
    for index, row in enumerate(rows):
        if len(chosen) < count:
            chosen.append(row)
        else:
            slot = rng.randrange(index + 1)
            if slot < count:
                chosen[slot] = row
    if len(chosen) != count:
        raise ValueError(f'Need {count} stories; found {len(chosen)}')
    return sorted(chosen, key=lambda row: row['id'])


def original_rows(path):
    """Yield original V1 bodies with the exact source IDs used by P004/P007."""
    for index, text in enumerate(source_stories(path)):
        yield {'id': f'original-train-{index:08d}', 'source_id': f'train-{index:08d}',
               'text': text}


def prompt_seed(key):
    """Return stable per-prompt seed independent of model or batch placement."""
    return int(hashlib.sha256(key.encode()).hexdigest()[:8], 16)


def add_memberships(samples, processed):
    """Stream each P007 subset and annotate sampled source identities; return nothing."""
    by_source = {}
    for row in samples:
        if row['track'] != 'cleaned_val':
            by_source.setdefault(row['source_id'], []).append(row)
    for split in ['train_topk', *(f'train_random_s{s}' for s in range(661, 666))]:
        for matches in by_source.values():
            for row in matches:
                row.setdefault('p007_membership', {})[split] = False
        path = Path(processed) / f'{split}_ids.txt'
        # P007 IDs are cleaned story IDs, so map these through sampled cleaned rows.
        wanted = {row['id']: row['source_id'] for row in json_rows(
            Path(processed) / 'stories_train.jsonl') if row['source_id'] in by_source}
        with path.open() as stream:
            for line in stream:
                source = wanted.get(line.strip())
                for row in by_source.get(source, []):
                    row['p007_membership'][split] = True


def freeze_samples(directory, processed, raw_path, dataset_spec, count=100):
    """Freeze shared E2 reservoir IDs and source hashes; reject stale saved samples."""
    directory, processed, raw_path = Path(directory), Path(processed), Path(raw_path)
    sources = [processed / f'stories_{s}.jsonl' for s in ('train', 'val')]
    sources += [raw_path, processed / 'manifest.json']
    sources += [processed / f'{s}_ids.txt' for s in
                ['train_topk', *(f'train_random_s{s}' for s in range(661, 666))]]
    identity = {'sources': {p.name: file_info(p) for p in sources},
                'dataset': dataset_spec, 'count': count, 'seed': 661,
                'schema_version': 2,
                'prefix': 'floor(0.4 * whitespace_words), exact character offsets'}
    fingerprint = config_hash(identity)
    target = directory / 'e2_samples.json'
    if target.exists():
        saved = read_json(target)
        if saved['fingerprint'] != fingerprint or config_hash(saved['samples']) != saved['sha256']:
            raise ValueError('Shared E2 samples are stale or corrupt; use a fresh run directory')
        return saved
    samples = []
    for track, rows in [('cleaned_train', json_rows(sources[0])),
                        ('cleaned_val', json_rows(sources[1])),
                        ('original_v1_train', original_rows(raw_path))]:
        for row in reservoir(rows, count):
            row = dict(row, track=track, seed=prompt_seed(track + ':' + row['id']))
            try:
                prefix, continuation, offset = prefix_split(row.pop('text'))
            except ValueError:
                row['exclusion'] = 'zero_word_prefix'
            else:
                row.update(prompt=prefix, reference=continuation, prefix_char_end=offset)
            samples.append(row)
    add_memberships(samples, processed)
    saved = {'fingerprint': fingerprint, 'identity': identity, 'samples': samples,
             'sha256': config_hash(samples)}
    write_json(target, saved)
    return saved
