"""Identify and stream-hash the checkpoint selected for inference."""

import re
from pathlib import Path

from tinystories.io_utils import file_info, read_json


def checked_weights(records):
    """Validate a completed model's nonempty list of unique relative files."""
    if not isinstance(records, list) or not records:
        raise ValueError('Missing or invalid model_weights list')
    names = set()
    for row in records:
        name = row.get('file') if isinstance(row, dict) else None
        if (not isinstance(name, str) or not name or Path(name).is_absolute()
                or '..' in Path(name).parts or name in names or type(row.get('bytes')) is not int
                or row['bytes'] <= 0 or not re.fullmatch('[a-f0-9]{64}', str(row.get('sha256')))):
            raise ValueError(f'Invalid model_weights record: {name}')
        names.add(name)
    return records


def resolved_weight_files(spec, paths):
    """Resolve the immutable local checkpoint or Transformers single/index/shard selection."""
    if spec['kind'] != 'released':
        checkpoint = paths.root / spec['checkpoint'] / 'state.pt'
        return [{'file': str(checkpoint.relative_to(paths.checkpoint)), **file_info(checkpoint)}]
    from transformers.utils.hub import cached_file

    def locate(name):
        """Look up a safe snapshot-relative name at the exact revision used by the loader."""
        if Path(name).is_absolute() or '..' in Path(name).parts:
            raise ValueError(f'Invalid checkpoint filename: {name}')
        return cached_file(spec['name'], name, revision=spec['revision'], local_files_only=True,
                           _raise_exceptions_for_missing_entries=False)

    for base in ('model.safetensors', 'pytorch_model.bin'):
        for name in (base, base + '.index.json'):
            path = locate(name)
            if path is None:
                continue
            records = [{'file': name, **file_info(path)}]
            if name != base:
                mapping = read_json(path).get('weight_map')
                if not isinstance(mapping, dict) or not mapping:
                    raise ValueError(f'Empty checkpoint index: {name}')
                for shard in sorted(set(mapping.values())):
                    path = locate(shard)
                    if path is None:
                        raise FileNotFoundError(f'Missing checkpoint shard: {shard}')
                    records.append({'file': shard, **file_info(path)})
            return checked_weights(records)
    raise FileNotFoundError(f"No checkpoint available for {spec['name']}@{spec['revision']}")


def likelihood_model_weights(manifest):
    """Recover each model's measured files from the flat manifest list and verify complete ownership."""
    records = manifest.get('model_weights')
    groups = manifest.get('model_weight_indices')
    if not isinstance(records, list) or not records or not isinstance(groups, dict) or not groups:
        raise ValueError('Missing likelihood model_weights or model_weight_indices')
    by_model, used = {}, []
    for model, indices in groups.items():
        if (not isinstance(indices, list) or not indices
                or any(type(i) is not int or not 0 <= i < len(records) for i in indices)):
            raise ValueError(f'Invalid model_weights indices for {model}')
        by_model[model] = checked_weights([records[i] for i in indices])
        used.extend(indices)
    if sorted(used) != list(range(len(records))):
        raise ValueError('Unassigned or repeated likelihood model_weights indices')
    if 'specs' in manifest.get('inputs', {}):
        order = [s['key'] for s in manifest['inputs']['specs']]
        if set(order) != set(groups) or [i for m in order for i in groups[m]] != list(range(len(records))):
            raise ValueError('Likelihood model_weights indices disagree with scoring order')
    return by_model
