"""Complete dual cohorts, unchanged published estimators and descriptive five-seed tables."""

import json
import math
from collections import Counter, defaultdict

from .cohort_inputs import CONFIGURATIONS, expected_models, pool_paths
from .dual import read_dual_pool
from .inference import SEEDS, T95, describe
from .io import json_rows, read_json
from .judges import SCORES, join_verdicts, refused, validated_verdicts

STATUS = 'descriptive, within-cohort only, not registered as a decision'
DESIGN = {'e1': {'paper': 24, 'new': 30}, 'c9': {'prompts': 50, 'draws': 3}}


def cell_identity(private):
    """Return model, prompt/story and generation draw; reject missing identifying metadata."""
    draw = next((private[k] for k in ('replicate', 'sample_index', 'seed')
                 if private.get(k) is not None), None)
    if not isinstance(private.get('prompt_id'), str) or draw is None:
        raise ValueError('Missing prompt/story identifier or generation draw')
    return private['model_key'], private['prompt_id'], json.dumps(draw, sort_keys=True)


def validate_population(items, key, models, task, design=DESIGN):
    """Require the exact model/count design and identical prompt/draw cells across models."""
    per_model = sum(design['e1'].values()) if task == 'e1' else math.prod(design['c9'].values())
    if len(items) != per_model * len(models):
        raise ValueError(f'Wrong item count for {task}: {len(items)}; expected {per_model * len(models)}')
    ids = [i['item_id'] for i in items]
    if len(set(ids)) != len(ids) or set(ids) != set(key):
        raise ValueError('Duplicate item or item/key IDs mismatch')
    if {r['model_key'] for r in key.values()} != set(models):
        raise ValueError('Missing or unexpected model keys')
    cells = defaultdict(set)
    for item in items:
        model, prompt, draw = cell_identity(key[item['item_id']])
        cell = (prompt, draw, item['category'])
        if cell in cells[model] or not isinstance(item.get('completion'), str):
            raise ValueError('Duplicate model/prompt/draw or missing completion text')
        cells[model].add(cell)
    common = next(iter(cells.values()))
    if any(c != common or len(c) != per_model for c in cells.values()):
        raise ValueError('Models do not share the complete prompt/draw design')
    if task == 'e1':
        panels = Counter('new' if c[0].startswith('new_') else 'paper' for c in common)
        if dict(panels) != design['e1'] or len({c[0] for c in common}) != per_model:
            raise ValueError('Incorrect E1 paper/new prompt split')
        if design == DESIGN:
            counts = Counter(('new' if p.startswith('new_') else 'paper', c) for p, _, c in common)
            expected = {(p, c): n for p, sizes in (('paper', (9, 9, 6)), ('new', (10, 10, 10)))
                        for c, n in zip(('factual', 'reasoning', 'context_tracking'), sizes, strict=True)}
            if counts != expected:
                raise ValueError('Incorrect E1 category counts')
    else:
        counts = Counter(c[0] for c in common)
        if len(counts) != design['c9']['prompts'] or set(counts.values()) != {design['c9']['draws']}:
            raise ValueError('Incorrect C9 story/draw counts')


def runtime_versions(paths, items, stages, task, session):
    """Validate saved runtime identities; return only per-role version strings and counts."""
    from tools.judge.judge import dual_sources
    from tools.judge.runtime_segments import runtime_segments

    from tinystories.io_utils import config_hash

    versions = {}
    sources = dual_sources(paths['items'].parent)
    expected_judges = {'primary': 'gemini-3.8-flash-high',
                       'secondary': 'claude-cli/claude-sonnet-5-5', 'adjudicator': 'gemini-4-argon-high'}
    for role, judge in expected_judges.items():
        saved = read_json(paths[role])
        population = [i for i in items if i['item_id'] in stages[role]] if role == 'adjudicator' else items
        if saved['identity']['protocol'].get('model_id') != judge:
            raise ValueError(f'Unexpected judge identity: {role}')
        identities = [s['identity'] for s in saved.get('runtime_history', [])] + [saved['identity']]
        if role == 'adjudicator' and any(i.get('source_judges') != sources for i in identities):
            raise ValueError(f'Adjudicator source_judges binding mismatch: {task}')
        if any(i['items_sha256'] != config_hash(population) for i in identities):
            raise ValueError(f'Runtime population hash mismatch: {task}/{role}')
        segments = runtime_segments(saved, population)
        if session == 2 and len({s['cli_version'] for s in segments if s['item_count']}) > 1:
            raise ValueError(f'Second grading session has multiple client versions: {task}/{role}')
        versions[role] = segments
    return versions


def load_pool(inputs, spec, task, session, design=DESIGN):
    """Read a complete pool via read_dual_pool; any missing coverage or trigger is a hard error."""
    paths = pool_paths(inputs, spec, task, session)
    items, private = json_rows(paths['items']), read_json(paths['key'])
    if private.get('task') != task or private.get('excluded'):
        raise ValueError('Pool task mismatch or excluded items in complete design')
    key = private['key']
    models = expected_models() if session == 2 else {
        m for m, v in spec['model_identities'].items() if v['seed'] in SEEDS}
    validate_population(items, key, models, task, design)
    final = json_rows(paths['final'])
    if len(final) != len(items) or {r['item_id'] for r in final} != set(key):
        raise ValueError('Stored final item coverage mismatch')
    result = {'status': {'task': task, 'cohort': 'p012', 'status': 'pending'},
              'rows': [], 'audit_rows': [], 'effects': [], 'reliability': [], 'sensitivities': [],
              'failures': [], 'full_pool_effects': [], 'runtime_segments': {}}
    read_dual_pool(inputs.root, {'task': task}, paths, items, key, result)
    if result['status']['status'] != 'complete':
        raise ValueError(f'{task} session {session} incomplete: {result["status"].get("reason")}')
    stages = {role: validated_verdicts(paths[role], task) for role in
              ('primary', 'secondary', 'adjudicator')}
    stages['resolved'] = result['_resolved_verdicts']
    versions = runtime_versions(paths, items, stages, task, session)
    return {'task': task, 'session': session, 'items': items, 'key': key,
            'stages': stages, 'result': result, 'versions': versions}


def run_rows(pool, reference_only=False):
    """Reuse dual summaries; add configuration and E1 partial/failure counts without changing rates."""
    rows = pool['result']['rows']
    if reference_only:
        rows = [r for r in rows if r['model'] in expected_models(True)]
    labels = Counter()
    if pool['task'] == 'e1':
        for r in join_verdicts(pool['items'], pool['key'], pool['stages']['resolved']):
            panel = 'new' if r['prompt_id'].startswith('new_') else 'paper'
            if not refused(r):
                labels[r['model_key'], panel, r['category'], r['label']] += 1
    result = []
    for row in rows:
        row = row | {'configuration': CONFIGURATIONS[row['condition']]}
        if pool['task'] == 'e1':
            row.update({label: labels[row['model'], row['panel'], row['category'], label]
                        for label in ('partial', 'failure')})
        result.append(row)
    return result


def complete_description(values):
    """Return five-seed mean, SD and range; reject absent, duplicate or undefined seed values."""
    if set(values) != set(SEEDS) or any(v is None or not math.isfinite(v) for v in values.values()):
        raise ValueError('Five finite training-seed values are required')
    return describe(values) | {'min': min(values.values()), 'max': max(values.values()),
                               'range': max(values.values()) - min(values.values())}


def e1_summary(rows, design=DESIGN):
    """Sum category successes per run, then summarize paper/new/all counts across five seeds."""
    grouped = defaultdict(dict)
    for row in rows:
        for panel in (row['panel'], 'all'):
            cell = grouped[row['configuration'], panel]
            cell[row['seed']] = cell.get(row['seed'], 0) + row['successes']
    return [{'configuration': config, 'panel': panel, 'metric': 'successes',
             'denominator': sum(design['e1'].values()) if panel == 'all' else design['e1'][panel],
             **complete_description(values)} for (config, panel), values in sorted(grouped.items())]


def c9_summary(rows):
    """Summarize the published replicate-to-prompt-to-run dimension means across five seeds."""
    grouped = defaultdict(dict)
    for row in rows:
        cell = grouped[row['configuration'], row['metric']]
        if row['seed'] in cell:
            raise ValueError('Duplicate C9 run/dimension')
        cell[row['seed']] = row['value']
    return [{'configuration': config, 'metric': metric, **complete_description(values)}
            for (config, metric), values in sorted(grouped.items())]


def contrast_tables(e1, c9):
    """Return seed-paired control-minus-reference differences and descriptive 95% t4 intervals."""
    indexed = {(r['configuration'], r.get('panel', 'all'), r['metric']): r for r in e1 + c9}
    rows = []
    for (config, panel, metric), row in sorted(indexed.items()):
        if config == '8x256':
            continue
        ref = indexed['8x256', panel, metric]
        values = {s: row[f'seed_{s}'] - ref[f'seed_{s}'] for s in SEEDS}
        stats = complete_description(values)
        half = T95 * stats['sd'] / math.sqrt(5)
        rows.append({'configuration': config, 'reference': '8x256', 'panel': panel,
                     'metric': metric, **stats, 'df': 4, 'ci95_low': stats['mean'] - half,
                     'ci95_high': stats['mean'] + half, 'status': STATUS})
    return rows


def reliability_rows(pool):
    """Select existing overall agreement/kappa, keeping pool trigger and refusal denominators."""
    flat = {r['field']: json.loads(r['value']) for r in pool['result']['reliability']}
    status = pool['result']['status']
    rows = []
    for dimension in ('label',) if pool['task'] == 'e1' else SCORES:
        prefix = 'overall' if dimension == 'label' else f'overall.dimensions.{dimension}'
        rows.append({'pool': pool['task'], 'dimension': dimension,
            **{k: flat[f'{prefix}.{k}'] for k in ('count', 'raw_agreement', 'weighted_kappa')},
            'item_count': len(pool['items']), 'adjudication_trigger_count': status['adjudication_trigger_count'],
            'adjudication_trigger_rate': status['adjudication_trigger_count'] / len(pool['items']),
            **{k: status[k] for k in ('refused_count', 'one_judge_refused_count',
                                     'both_judges_refused_count', 'adjudicator_refused_count')}})
    return rows


def assert_published(actual, published, fields):
    """Require identical reference model/metric coverage and stored numeric values."""
    published = [r for r in published if r['model'] in expected_models(True)]
    expected = {(r['model'], r['metric']): r for r in published}
    selected = {(r['model'], r['metric']): r for r in actual if r['model'] in expected_models(True)}
    if (not expected or set(selected) != set(expected) or len(selected) != len(actual)
            or len(expected) != len(published)):
        raise ValueError('Published reference coverage mismatch')
    for key, row in selected.items():
        for field in fields:
            left, right = row[field], expected[key][field]
            if left is None and right in ('', None):
                continue
            if left is None or right in ('', None) or not math.isclose(float(left), float(right), rel_tol=1e-12, abs_tol=1e-12):
                raise ValueError(f'Published reference mismatch: {key}/{field}: {left} != {right}')
