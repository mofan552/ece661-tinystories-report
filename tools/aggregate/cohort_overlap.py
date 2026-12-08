"""Cohort-run overlap sidecar; read staged evidence, never run an evaluation.

The caller supplies the tracked aggregate_inputs_v1.yaml as ``spec``. Its ``ours``
overlap entry binds the historical models; that registry has NO absent entry.
Stored absent evidence is instead under
key-results/p009_diagnostics/absent_ngrams/outputs/<model>/, with one manifest.json
and absent_ngrams.csv per model (two tracks, both roles, k=2..5, three estimators).
All four supplied roots are relative to inputs.root and may include outputs or
contain an outputs layer. Published regression tables keep their key-results paths.
"""

import math
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path

from . import io, overlap
from .inference import SEEDS, describe
from .losses import condition_summaries

CONFIGURATIONS = {'ref': '8x256', 'deep_backbone': '14x192', 'shallow_backbone': '4x368'}
TRACKS = ('train_original_v1', 'train_cleaned', 'val')
DECODINGS = ('greedy', 'temp1')
ABSENT_TRACKS = ('train_original_v1', 'val')
ESTIMATORS = ('occurrence', 'distinct_global', 'distinct_per_story')
PUBLISHED = Path('key-results/p005_reproduction')
STORED_ABSENT = Path('key-results/p009_diagnostics/absent_ngrams/outputs')
NEW_REGISTRY = 'code/main/configs/eval_models_p012.yaml'
# Exact Table2 definitions: code/scratch/report_evaluation_tables.py:required_overlap_rows.
DEFINITIONS = ((14, 'membership', 2, 'own_original', 'Ending precision'),
               (15, 'membership', 2, 'same_run_neighbours', 'Neighbor similarity'),
               (16, 'occurrence_frequency', 4, 'original_v1_train', 'Absent 4-grams'),
               (17, 'membership', 2, 'original_v1_train', 'Nearest-story precision'))
ABSENT_FIELDS = ('model', 'track', 'decoding', 'role', 'k', 'estimator', 'value',
                 'n_generations', 'n_occurrences', 'n_types', 'share_generations_over_half', 'median')
METRIC_FIELDS = ('figure', 'form', 'k', 'corpus', 'role')


def cohort_identities(inputs, spec):
    """Read staged identities; return exactly the fifteen prescribed model tuples."""
    new = inputs.read(NEW_REGISTRY, 'yaml')['model_identities']
    old = spec['model_identities']
    if old.keys() & new.keys():
        raise ValueError('Duplicate model identities across registries')
    combined, result = old | new, {}
    for condition, seed in product(CONFIGURATIONS, SEEDS):
        date = '20261109' if condition == 'ref' else '20261116'
        model = f'exp-{date}-{condition}-s{seed}'
        expected = {'condition': condition, 'seed': seed, 'family': 'ours'}
        if model not in combined or any(combined[model].get(k) != v for k, v in expected.items()):
            raise ValueError(f'Missing or incorrect cohort identity: {model}')
        result[model] = (condition, seed, 'ours')
    if set(new) != {m for m, identity in result.items() if identity[0] != 'ref'}:
        raise ValueError('Incomplete or unexpected new model identities')
    return result


def historical_pool(spec, models):
    """Select the unique historical overlap registry entry containing the five reference models."""
    candidates = [p for p in spec['overlap'] if p['cohort'] == 'ours']
    if len(candidates) != 1:
        raise ValueError('Missing or duplicate historical overlap registry entry')
    pool = candidates[0]
    if (len(pool['models']) != len(set(pool['models'])) or not set(models) <= set(pool['models'])
            or pool['expected_tables_per_model'] != 6):
        raise ValueError('Incomplete or duplicate historical overlap registry models')
    return pool


def model_directory(inputs, root, model):
    """Resolve one model below a relative root, with an optional outputs layer; reject ambiguity."""
    root = Path(root)
    inputs.path(root)
    candidates = [p for p in (root / model, root / 'outputs' / model) if inputs.path(p).is_dir()]
    if len(candidates) != 1:
        raise ValueError(f'Missing or duplicate model directories: {root}/{model}')
    return candidates[0]


def frozen_pin(pool, model, suffix):
    """Return an optional registry file pin, preserving canonical paths after root relocation."""
    relative = (Path(model) / suffix).as_posix()
    canonical = (Path(pool['path']) / relative).as_posix()
    pins = pool.get('frozen_files', {})
    matches = [pins[k] for k in (canonical, relative) if k in pins]
    if len(matches) > 1:
        raise ValueError(f'Duplicate frozen-file pins: {relative}')
    value = matches[0] if matches else None
    return {'sha256': value} if isinstance(value, str) else value


def read_bound_csv(inputs, path, metadata, expected_count, pin=None):
    """Track a CSV against its manifest hash/count and optional registry pin; return rows."""
    digest = metadata['file'].get('sha256')
    if not isinstance(digest, str) or len(digest) != 64:
        raise ValueError(f'Missing manifest SHA-256: {path}')
    if pin and pin.get('sha256') and pin['sha256'] != digest:
        raise ValueError(f'Registry/manifest hash mismatch: {path}')
    rows = inputs.read(path, 'csv', {'sha256': digest, 'kind': 'csv',
                                   'expected_count': expected_count})
    if pin and pin.get('expected_count') is not None and len(rows) != pin['expected_count']:
        raise ValueError(f'Registry row count mismatch: {path}')
    if ('bytes' in metadata['file']
            and inputs.path(path).stat().st_size != metadata['file']['bytes']):
        raise ValueError(f'Manifest byte count mismatch: {path}')
    return rows


def metric_key(row):
    """Return the producer's rows_by_metric key for one raw metric row."""
    return f"fig{row['figure']}:{row['role']}:{row['form']}:{row['k']}:{row['corpus']}"


def validate_metric_rows(rows, metadata, model, sample, decoding):
    """Reject duplicate, incomplete or wrongly identified raw cells before the legacy loader."""
    seen, counts, items = set(), Counter(), defaultdict(set)
    _, seed, _ = io.model_identity(model)
    for row in rows:
        expected = {'model_key': model, 'run_seed': str(seed),
                    'sample_set': sample, 'decoding': decoding}
        if any(row.get(k) != v for k, v in expected.items()):
            raise ValueError(f'Overlap row identity mismatch: {model}/{sample}/{decoding}')
        key = tuple(row[k] for k in METRIC_FIELDS) + (row['item_id'], row.get('gram', ''))
        if key in seen:
            raise ValueError(f'Duplicate overlap metric row: {key}')
        seen.add(key)
        counts[metric_key(row)] += 1
        items[metric_key(row)].add(row['item_id'])
        weight = float(row['weight'])
        if not math.isfinite(weight) or weight < 0:
            raise ValueError('Invalid overlap weight')
        value = float(row['value']) if row['value'] else math.nan
        if not math.isfinite(value) and not (row.get('exclusion') or row.get('undefined') == '1'):
            raise ValueError('Undefined overlap value without an explicit undefined policy')
    if not rows or dict(counts) != metadata['rows_by_metric']:
        raise ValueError('Incomplete overlap rows_by_metric')
    if any(len(ids) != metadata['sample_count'] for ids in items.values()):
        raise ValueError('Incomplete overlap sample coverage')
    if len(set.union(*items.values())) != metadata['sample_count']:
        raise ValueError('Inconsistent overlap item identities across measures')


def sentinel_values(rows, model, sample, decoding):
    """Return exact occurrence shares and a Table2 sentinel summary via summarize_metrics."""
    totals, missing, transformed = Counter(), Counter(), []
    for row in rows:
        if (row['figure'], row['form'], row['corpus']) != (
                '16', 'occurrence_frequency', 'original_v1_train'):
            continue
        value = float(row['value']) if row['value'] else math.nan
        if not row.get('exclusion') and math.isfinite(value):
            if not -10 <= value <= 0 or -10 < value < -10 + 1 / 3:
                raise ValueError('Fig16 first histogram bin must contain only the -10 sentinel')
            key = (row['role'], int(row['k']))
            totals[key] += float(row['weight'])
            missing[key] += float(row['weight']) * (value == -10)
        if row['k'] == '4' and row['role'] == 'generation':
            transformed.append(row | {'value': str(float(value == -10))
                                      if math.isfinite(value) else row['value']})
    summaries, _ = overlap.summarize_metrics(transformed, model, sample, decoding)
    if len(summaries) != 1 or summaries[0]['value'] is None:
        raise ValueError('Missing or undefined Table2 absent-4 sentinel measure')
    masses = {key: missing[key] / total for key, total in totals.items() if total}
    if sample in ABSENT_TRACKS and set(masses) != set(product(('generation', 'original'), range(2, 6))):
        raise ValueError('Incomplete Fig16 occurrence groups for absent comparison')
    return masses, summaries[0] | {'metric': summaries[0]['metric'] + '/sentinel_share',
                                  'bin_left': -10.0, 'bin_right': -10 + 1 / 3}


def track_overlap_model(inputs, directory, model, pool):
    """Track all six manifest/CSV pairs before loader reads; return sentinel rows and masses."""
    sentinels, masses = [], {}
    for sample, decoding in product(TRACKS, DECODINGS):
        cell = directory / f'{sample}_{decoding}'
        suffix = Path(f'{sample}_{decoding}')
        metadata = inputs.read(cell / 'manifest.json', pin=frozen_pin(
            pool, model, suffix / 'manifest.json'))
        rows = read_bound_csv(inputs, cell / 'metrics.csv', metadata,
                              sum(metadata['rows_by_metric'].values()),
                              frozen_pin(pool, model, suffix / 'metrics.csv'))
        validate_metric_rows(rows, metadata, model, sample, decoding)
        values, summary = sentinel_values(rows, model, sample, decoding)
        masses.update({(model, sample, decoding, role, k): value
                       for (role, k), value in values.items()})
        sentinels.append(summary)
    return sentinels, masses


def load_models(inputs, identities, old_pool, old_root, new_root):
    """Use tracked pairs with the existing overlap loader; return summaries, histograms, sentinels."""
    pools, sentinels, masses = [], [], {}
    for model, (condition, _, _) in identities.items():
        historical = condition == 'ref'
        directory = model_directory(inputs, old_root if historical else new_root, model)
        pool = old_pool if historical else {'path': str(directory.parent), 'frozen_files': {}}
        rows, values = track_overlap_model(inputs, directory, model, pool)
        sentinels.extend(rows)
        masses.update(values)
        pools.append(pool | {'path': directory.parent.as_posix(), 'models': [model],
                             'cohort': condition})
    provenance = []
    summaries, histograms, statuses = overlap.load_overlap(inputs.root, pools, provenance)
    if any(r['status'] != 'complete' for r in provenance + statuses):
        raise ValueError('Incomplete or changed overlap inputs in existing loader')
    return summaries, histograms, sentinels, masses


def unique_index(rows, fields):
    """Index row dictionaries by named fields; reject duplicate keys rather than overwriting."""
    result = {}
    for row in rows:
        key = tuple(str(row[f]) for f in fields)
        if key in result:
            raise ValueError(f'Duplicate rows for {fields}: {key}')
        result[key] = row
    return result


def same_value(actual, expected):
    """Compare CSV scalars to decoded values, allowing only floating serialization tolerance."""
    if actual in (None, '') or expected in (None, ''):
        return actual in (None, '') and expected in (None, '')
    try:
        a, b = float(actual), float(expected)
    except (TypeError, ValueError):
        return str(actual) == str(expected)
    return math.isfinite(a) and math.isfinite(b) and math.isclose(a, b, rel_tol=1e-12, abs_tol=1e-12)


def assert_rows(actual, expected, keys, label):
    """Assert complete unique row sets and every stored column; raise on any regression."""
    left, right = unique_index(actual, keys), unique_index(expected, keys)
    if not left or left.keys() != right.keys():
        raise ValueError(f'Missing or incomplete published {label} rows')
    for key, row in right.items():
        for field, value in row.items():
            if field not in left[key] or not same_value(left[key][field], value):
                raise ValueError(f'Published {label} mismatch: {key}/{field}')


def check_published_overlap(inputs, summaries, histograms):
    """Compare reference run/condition rows and all relevant saved sentinel panels to publication."""
    refs = [r for r in summaries if r['condition'] == 'ref']
    published = inputs.read(PUBLISHED / 'overlap_per_run.csv', 'csv')
    assert_rows(refs, [r for r in published if r['condition'] == 'ref'],
                ('model', 'metric'), 'overlap_per_run')
    published = inputs.read(PUBLISHED / 'overlap_condition_summary.csv', 'csv')
    assert_rows(condition_summaries(refs), [r for r in published if r['condition'] == 'ref'],
                ('condition', 'metric'), 'overlap_condition_summary')
    for track, decoding, k in product(TRACKS, DECODINGS, range(2, 6)):
        if track == 'train_cleaned' and k != 4:
            continue
        name = f'fig16_{track}_{decoding}_occurrence_frequency_{k}_original_v1_train.csv'
        saved = inputs.read(PUBLISHED / name, 'csv')
        roles = ('generation',) if track == 'train_cleaned' else ('generation', 'original')
        actual = sentinel_panel(histograms, track, decoding, k, roles)
        expected = [r for r in saved if r['condition'] == 'ref' and r['role'] in roles
                    and float(r['bin_left']) == -10]
        assert_rows(actual, expected, ('condition', 'role', 'bin_left'), name)


def sentinel_panel(histograms, track, decoding, k, roles):
    """Return the published plot schema for selected reference sentinel bins and five seeds."""
    selected = [r for r in histograms if r['condition'] == 'ref'
                and (r['sample_set'], r['decoding'], r['figure'], r['form'], r['k'],
                     r['corpus'], r['bin_left']) ==
                (track, decoding, 16, 'occurrence_frequency', k, 'original_v1_train', -10)
                and r['role'] in roles]
    indexed = unique_index(selected, ('role', 'seed'))
    if set(indexed) != set(product(roles, map(str, SEEDS))):
        raise ValueError('Incomplete reference sentinel bins')
    result = []
    for role in roles:
        values = {s: indexed[role, str(s)]['density'] for s in SEEDS}
        if any(v is None for v in values.values()):
            raise ValueError('Undefined reference sentinel density')
        result.append({'condition': 'ref', 'role': role, 'bin_left': -10.0, **describe(values)})
    return result


def table2_rows(summaries, sentinels, identities):
    """Select four Table2 measures for all 90 model/track/decoder cells; return published columns."""
    indexed = unique_index(summaries, ('model', 'sample_set', 'decoding', *METRIC_FIELDS))
    sentinel_index = unique_index(sentinels, ('model', 'sample_set', 'decoding'))
    result = []
    for model, track, decoding in product(identities, TRACKS, DECODINGS):
        for figure, form, k, corpus, measure in DEFINITIONS:
            key = (model, track, decoding, str(figure), form, str(k), corpus, 'generation')
            if key not in indexed:
                raise ValueError(f'Missing Table2 overlap measure: {key}')
            row = indexed[key] if figure != 16 else sentinel_index[model, track, decoding]
            if row['value'] is None or not math.isfinite(row['value']):
                raise ValueError(f'Incomplete Table2 overlap measure: {key}')
            result.append(row | {'configuration': CONFIGURATIONS[row['condition']],
                                 'measure': measure, 'bin_left': row.get('bin_left'),
                                 'bin_right': row.get('bin_right')})
    return result


def overlap_summary(rows):
    """Return the existing five-seed condition-summary columns plus Table2 selection metadata."""
    metadata = unique_index([r for r in rows if r['seed'] == SEEDS[0]], ('condition', 'metric'))
    fields = ('configuration', 'measure', 'sample_set', 'decoding', *METRIC_FIELDS,
              'bin_left', 'bin_right')
    result = condition_summaries(rows)
    for row in result:
        if row['status'] != 'complete':
            raise ValueError('Incomplete five-seed overlap summary')
        source = metadata[row['condition'], row['metric']]
        row.update({f: source[f] for f in fields})
    if len(result) != len(CONFIGURATIONS) * len(TRACKS) * len(DECODINGS) * len(DEFINITIONS):
        raise ValueError('Incomplete overlap summary cells')
    return result


def validate_absent_rows(rows, metadata, model):
    """Validate all 96 stored-schema rows for a model, preserving undefined optional fields."""
    keys = ('track', 'decoding', 'role', 'k', 'estimator')
    indexed = unique_index(rows, keys)
    expected = set(product(ABSENT_TRACKS, DECODINGS, ('generation', 'original'),
                           map(str, range(2, 6)), ESTIMATORS))
    if set(indexed) != expected:
        raise ValueError(f'Incomplete absent-ngram cells: {model}')
    for row in rows:
        if set(row) != set(ABSENT_FIELDS) or row['model'] != model:
            raise ValueError(f'Absent-ngram identity/schema mismatch: {model}')
        for field in ('value', 'share_generations_over_half', 'median'):
            if row[field] == '' and field != 'value':
                continue
            if row[field] == '' or not math.isfinite(float(row[field])) or not 0 <= float(row[field]) <= 1:
                raise ValueError(f'Undefined or invalid absent-ngram {field}: {model}')
        counts = [int(row[f]) for f in ('n_generations', 'n_occurrences', 'n_types')]
        if min(counts) <= 0 or counts[2] > counts[1]:
            raise ValueError(f'Incomplete absent-ngram denominators: {model}')
        group = metadata['group_counts'][f"{row['track']}/{row['decoding']}"]
        if counts[0] != group['total'] - group['excluded']:
            raise ValueError(f'Absent-ngram generation count mismatch: {model}')
        optional = (row['median'] != '', row['share_generations_over_half'] != '')
        if optional != (row['estimator'] == 'distinct_per_story',) * 2:
            raise ValueError(f'Absent-ngram estimator fields mismatch: {model}')


def load_absent_model(inputs, directory, model):
    """Track and validate one model's saved absent CSV and checksum manifest; return decoded rows."""
    metadata = inputs.read(directory / 'manifest.json')
    rows = read_bound_csv(inputs, directory / 'absent_ngrams.csv', metadata, metadata['rows'])
    validate_absent_rows(rows, metadata, model)
    check = metadata['sentinel_check']
    if (check['compared'] != 32 or check['exact_equal'] is not True
            or check['max_absolute_difference'] != 0):
        raise ValueError(f'Incomplete or mismatched stored sentinel check: {model}')
    return rows


def numeric_absent_row(row):
    """Convert stored CSV numeric fields for JSON output while preserving all published columns."""
    result = dict(row)
    for field in ('k', 'n_generations', 'n_occurrences', 'n_types'):
        result[field] = int(row[field])
    for field in ('value', 'share_generations_over_half', 'median'):
        result[field] = float(row[field]) if row[field] != '' else None
    return result


def absent_tables(inputs, identities, old_root, new_root, masses):
    """Return full stored-schema absent rows and five-seed summaries, checking reference evidence."""
    result = []
    for model, (condition, seed, family) in identities.items():
        root = old_root if condition == 'ref' else new_root
        directory = model_directory(inputs, root, model)
        rows = load_absent_model(inputs, directory, model)
        if condition == 'ref':
            saved = load_absent_model(inputs, STORED_ABSENT / model, model)
            assert_rows(rows, saved, ('model', 'track', 'decoding', 'role', 'k', 'estimator'),
                        'absent_ngrams')
        for row in rows:
            if row['estimator'] == 'occurrence':
                key = (model, row['track'], row['decoding'], row['role'], int(row['k']))
                if key not in masses or not same_value(row['value'], masses[key]):
                    raise ValueError(f'Absent occurrence/sentinel mismatch: {key}')
            result.append(numeric_absent_row(row) | {'condition': condition, 'seed': seed,
                          'family': family, 'configuration': CONFIGURATIONS[condition]})
    grouped = defaultdict(dict)
    fields = ('condition', 'configuration', 'track', 'decoding', 'role', 'k', 'estimator')
    for row in result:
        grouped[tuple(row[f] for f in fields)][row['seed']] = float(row['value'])
    summaries = [dict(zip(fields, key, strict=True)) | describe(values)
                 for key, values in sorted(grouped.items())]
    if any(r['status'] != 'complete' for r in summaries):
        raise ValueError('Incomplete five-seed absent summary')
    return result, summaries


def collect_overlap(inputs, spec, old_overlap_root, new_overlap_root, old_absent_root, new_absent_root):
    """Return four basename-to-row-list tables from tracked relative roots and a decoded registry.

    Args: inputs implements root/read/path/require; spec is the tracked historical
        registry. Four roots select the old/new overlap and absent model parents.
    Returns: cohort_overlap_per_run/summary and cohort_absent_per_run/summary,
        with no absolute paths or manifest free text. Missing evidence is fatal.
    """
    identities = cohort_identities(inputs, spec)
    references = [m for m, identity in identities.items() if identity[0] == 'ref']
    pool = historical_pool(spec, references)
    if old_overlap_root is None:
        old_overlap_root = Path(pool['path'])
        if old_overlap_root.name == 'outputs':
            old_overlap_root = old_overlap_root.parent
    if old_absent_root is None:
        old_absent_root = STORED_ABSENT.parent
    with io.model_identities(identities):
        summaries, histograms, sentinels, masses = load_models(
            inputs, identities, pool, old_overlap_root, new_overlap_root)
        check_published_overlap(inputs, summaries, histograms)
        rows = table2_rows(summaries, sentinels, identities)
        absent, absent_summary = absent_tables(inputs, identities, old_absent_root,
                                               new_absent_root, masses)
        return {'cohort_overlap_per_run': rows, 'cohort_overlap_summary': overlap_summary(rows),
                'cohort_absent_per_run': absent, 'cohort_absent_summary': absent_summary}
