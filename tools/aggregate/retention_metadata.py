"""Small, checksum-bound publication metadata for retention aggregation."""

import math

from tinystories.io_utils import config_hash, file_info, read_json
from tinystories.train import derived_registration

RETENTIONS = {'r50': .5, 'r75': .75, 'r90': .90}


def read_bound(path, provenance, reader=read_json):
    """Read an input with reader and append its stable file identity to provenance."""
    info = file_info(path)
    result = reader(path)
    if file_info(path) != info:
        raise ValueError(f'Input changed during read: {path}')
    provenance.append({'path': str(path), **info})
    return result


def finite_number(value, name):
    """Return a nonnegative finite measurement or reject invalid recorded values."""
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value < 0:
        raise ValueError(f'Invalid {name}: {value!r}')
    return value


def count_field(source, name, minimum=0, maximum=None):
    """Require a present JSON integer in the inclusive bounds; return its value."""
    value = source.get(name)
    if type(value) is not int or value < minimum or (maximum is not None and value > maximum):
        raise ValueError(f'Invalid or missing count {name}: {value!r}')
    return value


def registered_asset_identity(manifest, split):
    """Return the trainer's asset hash from registered metadata, without reading large bins."""
    registered = derived_registration(manifest, split)
    names = [f'{name}.bin' for name in (split, 'dev', 'val')]
    names += [f'eval_windows_{name}.npy' for name in ('dev', 'val')]
    names += [f'{split}_offsets.npy', f'{split}_ids.txt']
    hashes = {}
    for name in names:
        info = manifest['outputs'].get(name)
        if (not isinstance(info, dict) or not info.get('sha256')
                or (name in registered and info != registered[name])):
            raise ValueError(f'Invalid registered training asset: {name}')
        hashes[name] = info['sha256']
    return config_hash(hashes)


def cutoff_summary(report, registration, tag, retention):
    """Validate report counts/fractions against registration; return the actual cutoff metadata."""
    split = 'train_topk' if tag == 'r50' else f'train_topk_{tag}'
    raw = count_field(report, 'raw_train_stories', 1)
    cleaned = count_field(report, 'cleaned_train_stories', 1, raw)
    k = count_field(report, 'k', 1, 50256)
    floor = (raw + 1) // 2 if retention == .5 else math.ceil(raw * retention)
    if (report.get('raw_retention_floor') != floor
            or registration['parameters'].get('raw_train_stories') != raw):
        raise ValueError(f'Retention denominator/floor mismatch: {tag}')
    for name, stats in report['splits'].items():
        stories = count_field(stats, 'stories', 1, cleaned)
        count_field(stats, 'tokens', stories)
    kept = report['splits'][split]
    if (kept['stories'] < floor or report['splits']['train']['stories'] != cleaned
            or kept['tokens'] > report['splits']['train']['tokens']
            or report.get('retained_tokens') != kept['tokens']):
        raise ValueError(f'Retention story/token counts mismatch: {tag}')
    for name, denominator in (('retained_fraction_raw', raw), ('retained_fraction_cleaned', cleaned)):
        fraction = finite_number(report.get(name), name)
        if fraction > 1 or not math.isclose(fraction, kept['stories'] / denominator, rel_tol=1e-12):
            raise ValueError(f'Retention fraction mismatch: {tag}/{name}')
    return {'registration': 'p007' if tag == 'r50' else f'p011_{tag}',
            'fingerprint': registration['fingerprint'], 'retention_target': retention, 'k': k,
            'raw_train_stories': raw, 'cleaned_train_stories': cleaned,
            'retained_fraction_raw': report['retained_fraction_raw'],
            'retained_fraction_cleaned': report['retained_fraction_cleaned'],
            'retained_stories': kept['stories'], 'retained_tokens': kept['tokens'],
            'splits': report['splits']}


def load_publications(root, provenance):
    """Bind all three tags to reports/registrations; return manifest and cutoff summaries."""
    processed = root / 'data/processed'
    manifest = read_bound(processed / 'manifest.json', provenance)
    cutoffs = {}
    for tag, retention in RETENTIONS.items():
        key = 'p007' if tag == 'r50' else f'p011_{tag}'
        registration = manifest.get('derived_splits', {}).get(key)
        if not isinstance(registration, dict):
            raise ValueError(f'Missing registration: {key}')
        parameters = registration.get('parameters', {})
        if tag != 'r50' and (parameters.get('retention') != retention or parameters.get('tag') != tag
                or parameters.get('p007_fingerprint') != manifest['derived_splits']['p007']['fingerprint']):
            raise ValueError(f'Retention/tag registration mismatch: {key}')
        name = 'filter_report.json' if tag == 'r50' else f'filter_report_{tag}.json'
        report = read_bound(processed / name, provenance)
        info = file_info(processed / name)
        if (info != registration.get('outputs', {}).get(name) or info != manifest['outputs'].get(name)
                or any(report.get(field) != registration.get(field)
                       for field in ('source', 'parameters', 'fingerprint', 'k', 'splits'))):
            raise ValueError(f'Filter report/registration mismatch: {key}')
        if tag == 'r50' and report.get('k') != 5598:
            raise ValueError('Original report must retain K=5598')
        if tag != 'r50' and (report.get('retention_target') != retention or report.get('tag') != tag):
            raise ValueError(f'Filter report retention/tag mismatch: {key}')
        suffix = '' if tag == 'r50' else '_' + tag
        splits = {f'train_topk{suffix}', *(f'train_random{suffix}_s{s}' for s in range(661, 666))}
        if set(registration.get('splits', {})) != {'train', *splits}:
            raise ValueError(f'Incomplete registered split inventory: {key}')
        for split in splits:
            registered_asset_identity(manifest, split)
        cutoffs[tag] = cutoff_summary(report, registration, tag, retention)
    return manifest, cutoffs
