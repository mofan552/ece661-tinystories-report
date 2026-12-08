"""Frozen E3 identities and strict denominators for retention comparisons."""

import re

import numpy as np

from tinystories.io_utils import file_info

from .retention_metadata import count_field, read_bound


def frozen_identity(groups):
    """Return the full stored group identity, exempting only sources.manifest."""
    required = {'schema_version', 'fingerprint', 'policy', 'sources', 'val_stories',
                'word_counts_sha256', 'length_edges', 'length_rule'}
    if not isinstance(groups, dict) or not required <= groups.keys():
        raise ValueError('Missing frozen-group identity fields')
    for name in ('fingerprint', 'word_counts_sha256'):
        if not isinstance(groups[name], str) or not re.fullmatch('[0-9a-f]{64}', groups[name]):
            raise ValueError(f'Invalid frozen-group {name}')
    count_field(groups, 'val_stories', 1)
    sources = groups['sources']
    if not isinstance(sources, dict) or not {'outputs', 'train_assets', 'p007_fingerprint',
            'tokenizer', 'dataset', 'policy'} <= sources.keys():
        raise ValueError('Missing frozen-group sources')
    return groups | {'sources': {name: value for name, value in sources.items() if name != 'manifest'}}


def load_frozen_counts(root, policy, provenance):
    """Read the shared freeze and its hash-bound offsets; return identity and expected counts."""
    groups = read_bound(root / 'runs/e3_groups_v1.json', provenance)
    identity = frozen_identity(groups)
    stories = count_field(groups, 'val_stories', 1)
    context = count_field(policy, 'context_tokens', 2)
    if groups['policy'] != policy or stories != count_field(policy, 'val_stories', 1):
        raise ValueError('Frozen-group validation policy/story count mismatch')
    path = root / 'data/processed/val_offsets.npy'
    info = file_info(path)
    if info != groups['sources']['outputs'].get(path.name):
        raise ValueError('Frozen validation offsets checksum mismatch')
    offsets = read_bound(path, provenance, lambda p: np.load(p, allow_pickle=False))
    if (file_info(path) != info or offsets.ndim != 1 or offsets.dtype.kind not in 'iu'
            or len(offsets) != stories + 1 or offsets[0] != 0
            or np.any(offsets[1:] <= offsets[:-1])):
        raise ValueError('Invalid frozen validation offsets')
    lengths = np.diff(offsets.astype(np.int64))
    if (np.any(lengths < 2) or int(offsets[-1]) * 2
            != groups['sources']['outputs'].get('val.bin', {}).get('bytes')):
        raise ValueError('Frozen validation token/story boundaries mismatch')
    truncated = int(np.count_nonzero(lengths > context))
    counts = {'stories': stories, 'targets': int((np.minimum(lengths, context) - 1).sum()),
              'first_tokens_excluded': stories, 'truncated_stories': truncated,
              'tokens_truncated': int(np.maximum(lengths - context, 0).sum()),
              'eos_targets': stories - truncated, 'eos_truncated': truncated}
    return identity, counts


def checked_counts(manifest, expected):
    """Require all completion/denominator integers to equal the frozen validation counts."""
    if count_field(manifest, 'completed_stories', 1, expected['stories']) != expected['stories']:
        raise ValueError('Incomplete E3 validation stories')
    counts = manifest.get('counts')
    if not isinstance(counts, dict):
        raise ValueError('Missing E3 counts')
    for name, value in expected.items():
        if count_field(counts, name, 0, value) != value:
            raise ValueError(f'E3 count differs from frozen validation: {name}')


def csv_count(cell, name, maximum):
    """Parse a required nonnegative decimal CSV integer with an inclusive upper bound."""
    value = cell.get(name)
    if not isinstance(value, str) or not re.fullmatch('[0-9]+', value):
        raise ValueError(f'Invalid or missing marginal count {name}: {value!r}')
    return count_field({name: int(value)}, name, 1, maximum)
