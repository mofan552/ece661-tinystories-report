"""Flash-only primary estimates with separate audit, refusal and legacy sensitivities."""

import importlib.util
import json
import sys
from collections import defaultdict
from pathlib import Path
from statistics import mean

from .io import checked, json_rows, model_identity, read_json
from .losses import ARCHES, contrast_row, seed_maps

FLASH = 'gemini-3.8-flash-high'
SONNET = 'claude-sonnet-5-5-medium'
CLI_SONNET = 'claude-cli/claude-sonnet-5-5'
ARGON = 'gemini-4-argon-high'
SCORES = ('grammar', 'creativity', 'consistency', 'plot_coherence')
WORDING = (
    'Two LLM judges (Gemini Flash; Claude Sonnet) grade every item blind, with Gemini Argon '
    'adjudication. Agreement measures inter-judge reliability, not human validity; no human audit '
    'was completed. Adjudication remains model-based and may share judge biases. Findings '
    'concern fixed-prompt, LLM-scored performance and qualitative TinyStories trends, not '
    'human-validated ability or numerical equivalence to the original evaluation.')


def refused(row):
    """Return whether a terminal provider policy refusal excludes this item from primary means."""
    return row.get('status') == 'judge_refused'


def validated_verdicts(path, task):
    """Return unique terminal verdicts by ID; raise ValueError on unresolved/invalid inputs."""
    payload = read_json(path)
    if not isinstance(payload, dict) or not isinstance(payload.get('verdicts'), list):
        raise ValueError('Expected a verdicts list')
    result = {}
    for row in payload['verdicts']:
        if not isinstance(row, dict):
            raise ValueError('Invalid verdict object')
        uid = row.get('item_id')
        if not isinstance(uid, str) or not uid:
            raise ValueError('Invalid verdict item ID')
        if uid in result:
            raise ValueError(f'duplicate verdict ID: {uid}')
        # The judge producer represents scored verdicts by absence of status.
        if 'status' in row and row['status'] not in ('scored', 'judge_refused'):
            raise ValueError(f'Unresolved verdict: {uid}')
        if refused(row):
            if any(k in row for k in (*SCORES, 'label', 'age_group')):
                raise ValueError(f'Refusal contains scores: {uid}')
        elif task == 'e1':
            if row.get('label') not in ('success', 'partial', 'failure'):
                raise ValueError(f'Invalid E1 label: {uid}')
        elif task == 'c9':
            if any(type(row.get(k)) is not int or not 1 <= row[k] <= 10 for k in SCORES):
                raise ValueError(f'Invalid C9 scores: {uid}')
        else:
            raise ValueError(f'Unknown judge task: {task}')
        result[uid] = row
    return result


def c9_average(rows, metric):
    """Average scored replicates within prompts then prompts within a run; return mean/counts."""
    prompts = defaultdict(list)
    for row in rows:
        if not refused(row):
            prompts[row['prompt_id']].append(float(row[metric]))
    return {'value': mean(mean(v) for v in prompts.values()) if prompts else None,
            'prompt_count': len(prompts), 'scored_count': sum(map(len, prompts.values())),
            'item_count': len(rows), 'refused_count': sum(refused(r) for r in rows)}


def summarize(rows, task, estimator='Flash-only primary'):
    """Return per-run E1 paper/new category rates or C9 ordered dimension means with denominators."""
    groups = defaultdict(list)
    for row in rows:
        panel = ('new' if row['prompt_id'].startswith('new_') else 'paper') if task == 'e1' else 'all'
        category = row['category'] if task == 'e1' else 'all'
        groups[row['model_key'], panel, category].append(row)
    result = []
    for (model, panel, category), group in sorted(groups.items()):
        condition, seed, family = model_identity(model)
        for metric in (('success_rate',) if task == 'e1' else SCORES):
            stats = c9_average(group, metric) if task == 'c9' else e1_average(group)
            result.append({'model': model, 'condition': condition, 'seed': seed, 'family': family,
                           'task': task, 'panel': panel, 'category': category,
                           'metric': f'{task}/{panel}/{category}/{metric}', **stats,
                           'estimator': estimator, 'n_checkpoints': 1,
                           'truncation_rate': mean(bool(r.get('truncated')) for r in group),
                           'repetition_rate': mean(repetition(r.get('completion', '')) for r in group)})
            if any('refused_judges' in r for r in group):
                result[-1].update(one_judge_refused_count=sum(bool(r.get('one_judge_refused')) for r in group),
                    both_judges_refused_count=sum(r.get('resolution') == 'both_judges_refused' for r in group),
                    adjudicator_refused_count=sum(r.get('resolution') == 'adjudicator_refused' for r in group))
    return result


def e1_average(rows):
    """Return successes over non-refused items with explicit refusal and success denominators."""
    scored = [r for r in rows if not refused(r)]
    successes = sum(r['label'] == 'success' for r in scored)
    return {'value': successes / len(scored) if scored else None, 'successes': successes,
            'scored_count': len(scored), 'item_count': len(rows),
            'refused_count': len(rows) - len(scored), 'prompt_count': len(scored)}


def repetition(text):
    """Return repeated whitespace trigram fraction for descriptive output diagnostics."""
    words = text.lower().split()
    grams = list(zip(words, words[1:], words[2:]))
    return 1 - len(set(grams)) / len(grams) if grams else 0.0


def join_verdicts(items, key, verdicts):
    """Join anonymous items to private model metadata and a specified judge, never adjudicate."""
    return [item | key[item['item_id']] | verdicts[item['item_id']]
            for item in items if item['item_id'] in verdicts]


def flatten(value, prefix=''):
    """Yield path/value audit table entries preserving matrices and bootstrap metadata verbatim."""
    if isinstance(value, dict):
        for key, child in value.items():
            yield from flatten(child, f'{prefix}.{key}' if prefix else key)
    else:
        yield {'field': prefix, 'value': json.dumps(value, ensure_ascii=False)}


def legacy_reliability(root, items, key, first, second, task):
    """Compute legacy intervals with deployed code, independently of the staged input root."""
    directory = Path(__file__).resolve().parents[1] / 'judge'
    sys.path.insert(0, str(directory))
    try:
        spec = importlib.util.spec_from_file_location('aggregate_legacy_reliability', directory / 'reliability.py')
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module.reliability_report(items, key, first, second, task)
    finally:
        sys.path.remove(str(directory))


def judge_effects(primary, audit):
    """Return audited-item effects with magnitudes and sign flags; retain five-seed pairing."""
    first, second = seed_maps(primary), seed_maps(audit)
    pairs = [(a, 'ref') for a in ARCHES[1:]] + [(a + '-topk', a) for a in ARCHES]
    pairs += [('ref-rand', 'ref'), ('ref-topk', 'ref-rand')]
    result = []
    expected = {f'c9/all/all/{s}' for s in SCORES}
    expected |= {f'e1/{panel}/{cat}/success_rate' for panel in ('paper', 'new')
                 for cat in ('factual', 'reasoning', 'context_tracking')}
    for metric in sorted(expected | {r['metric'] for r in primary}):
        for a, b in pairs:
            flash, other = [contrast_row(m, metric, a, b) for m in (first, second)]
            complete = flash['status'] == other['status'] == 'complete'
            result.append(flash | {'audit_effect': other['mean'], 'flash_effect': flash['mean'],
                          'judge_sensitive': (flash['mean'] * other['mean'] < 0) if complete else None,
                          'status': 'complete' if complete else 'pending'})
    return result


def read_pool(root, pool, provenance):
    """Load a frozen judge pool; invalid primary judgments leave this pool pending."""
    paths = {k: checked(root, v, provenance) for k, v in pool['files'].items()}
    status = {'task': pool['task'], 'cohort': pool['cohort'], 'status': 'pending',
              'audit_status': 'pending', 'audit_coverage_status': 'pending',
              'reliability_status': 'pending'}
    result = {'status': status, 'rows': [], 'audit_rows': [], 'effects': [], 'reliability': [],
              'sensitivities': [], 'failures': [], 'full_pool_effects': [], 'runtime_segments': {}}
    from .runtime import add_runtime_analysis

    report = read_json(paths['report']) if paths.get('report') else {}
    dual = pool.get('protocol') == 'dual' or report.get('protocol') == 'dual'
    items = json_rows(paths['items']) if paths.get('items') else None
    result['runtime_segments'] = pool_segments(paths, dual, items, pool)
    if not all(paths.get(k) for k in ('items', 'key', 'primary')):
        return result
    key = read_json(paths['key'])['key']
    if pool.get('protocol') == 'dual' or report.get('protocol') == 'dual':
        from .dual import read_dual_pool

        result = read_dual_pool(root, pool, paths, items, key, result)
        add_runtime_analysis(pool, paths, items, key, result)
        return result
    try:
        first = validated_verdicts(paths['primary'], pool['task'])
        expected = {i['item_id'] for i in items}
        if set(first) != expected or set(key) != expected or len(items) != len(expected):
            raise ValueError('item/key/verdict IDs mismatch')
        rows = join_verdicts(items, key, first)
        result['rows'] = summarize(rows, pool['task'])
    except ValueError as error:
        status['reason'] = str(error)
        return result
    result['failures'] = [r for r in rows if not refused(r) and (
        r.get('label') == 'failure' or (pool['task'] == 'c9' and min(r[s] for s in SCORES) <= 3))][:60]
    status.update(status='complete', item_count=len(rows), refused_count=sum(refused(r) for r in rows))
    add_reliability(root, pool, paths, items, key, first, result)
    add_runtime_analysis(pool, paths, items, key, result)
    return result


def pool_segments(paths, dual, items, pool):
    """Return checked actual-judge provenance keyed by role, preserving absent requirements."""
    from .runtime import pool_provenance

    return pool_provenance(paths, items, dual, pool)


def audit_selection(paths, items, key, first, second):
    """Return audit-selected original items only after population and both-judge coverage checks."""
    population = {i['item_id'] for i in items}
    if not set(second).issubset(population):
        raise ValueError('Unknown secondary verdict IDs outside original items/key')
    ids = read_json(paths['audit'])['item_ids'] if paths.get('audit') else list(population)
    selected = set(ids)
    if not selected or len(ids) != len(selected):
        raise ValueError('Empty or duplicate audit IDs')
    if not selected.issubset(population & set(key) & set(first)):
        raise ValueError('Unknown audit IDs outside original items/key/primary')
    if not selected.issubset(second):
        raise ValueError('Incomplete secondary audit verdicts')
    return [i for i in items if i['item_id'] in selected]


def audit_denominators(rows, first, second, task):
    """Return per-model/panel/category counts for the selected and mutually scored populations."""
    groups = defaultdict(list)
    for row in rows:
        panel = ('new' if row['prompt_id'].startswith('new_') else 'paper') if task == 'e1' else 'all'
        category = row['category'] if task == 'e1' else 'all'
        groups[row['model_key'], panel, category].append(row)
    result = {}
    for group_key, group in groups.items():
        joint = [r for r in group if not refused(first[r['item_id']])
                 and not refused(second[r['item_id']])]
        result[group_key] = {
            'audit_selected_count': len(group),
            'audit_selected_prompt_count': len({r['prompt_id'] for r in group}),
            'primary_refused_count': sum(refused(first[r['item_id']]) for r in group),
            'audit_refused_count': sum(refused(second[r['item_id']]) for r in group),
            'jointly_scored_count': len(joint),
            'surviving_prompt_count': len({r['prompt_id'] for r in joint})}
    return result


def audited_means(selected, key, first, second, task):
    """Return both judges' matched means with original audit denominators, including empty groups."""
    selected_rows = join_verdicts(selected, key, first)
    counts = audit_denominators(selected_rows, first, second, task)
    paired_items = [i for i in selected if not refused(first[i['item_id']])
                    and not refused(second[i['item_id']])]
    result = []
    for judge, verdicts in (('Flash', first), ('audit judge', second)):
        label = f'{judge} on mutually non-refused audited items'
        matched = {(r['model'], r['metric']): r for r in
                   summarize(join_verdicts(paired_items, key, verdicts), task, label)}
        rows = summarize(join_verdicts(selected, key, verdicts), task, label)
        for row in rows:
            stats = matched.get((row['model'], row['metric']), {'value': None, 'successes': 0})
            for field in ('value', 'successes'):
                if field in stats:
                    row[field] = stats[field]
            denominators = counts[row['model'], row['panel'], row['category']]
            row.update(denominators, scored_count=denominators['jointly_scored_count'],
                       prompt_count=denominators['surviving_prompt_count'])
        result.append(rows)
    return result


def reliability_complete(reliability, selected, first, second):
    """Validate explicit reliability completion and its count against mutually scored audit IDs."""
    joint_count = sum(not refused(first[i['item_id']]) and not refused(second[i['item_id']])
                      for i in selected)
    return (isinstance(reliability, dict) and reliability.get('status') == 'complete'
            and reliability.get('count') == joint_count
            and reliability.get('selected_count', len(selected)) == len(selected))


def add_reliability(root, pool, paths, items, key, first, result):
    """Keep audit coverage and reliability independent; derive completion from both checks."""
    status = result['status']
    report = read_json(paths['report']) if paths.get('report') else {}
    reliability = report.get('reliability')
    result['reliability'] = list(flatten(reliability)) if reliability is not None else []
    result['sensitivities'] = list(flatten(report.get('sensitivity', {})))
    try:
        if not paths.get('secondary'):
            raise ValueError('Secondary verdicts missing or incomplete')
        if 'audit' in pool['files'] and not paths.get('audit'):
            raise ValueError('Audit manifest missing or invalid')
        second = validated_verdicts(paths['secondary'], pool['task'])
        selected = audit_selection(paths, items, key, first, second)
    except ValueError as error:
        status['audit_reason'] = str(error)
        return
    status['audit_coverage_status'] = 'complete'
    if reliability is None:
        try:
            computed = legacy_reliability(root, selected, key, first, second, pool['task'])
            scope = 'audit_subset' if paths.get('audit') else 'legacy_full_dual_judge'
            reliability = {'scope': scope, **computed, 'status': 'complete'}
        except (ValueError, KeyError) as error:
            status['audit_reason'] = f'Reliability unavailable: {error}'
    result['reliability'] = list(flatten(reliability)) if reliability is not None else [
        {'field': 'status', 'value': 'pending'}]
    if reliability_complete(reliability, selected, first, second):
        status.update(reliability_status='complete', audit_status='complete')
    else:
        status.setdefault('audit_reason', 'Reliability pending or count mismatch')
    primary, other = audited_means(selected, key, first, second, pool['task'])
    result['audit_rows'] = primary + other
    result['effects'] = judge_effects(primary, other)
    if report and 'estimator' not in report:
        result['sensitivities'] += list(flatten({'legacy_adjudicated_report': report}))
    add_substitution(items, key, first, second, pool['task'], result)


def add_substitution(items, key, first, second, task, result):
    """Append a separately labelled refusal replacement sensitivity with original denominators."""
    substitute = dict(first)
    substitute.update({uid: v for uid, v in second.items() if uid in first and refused(first[uid])
                       and not refused(v)})
    replacement = summarize(join_verdicts(items, key, substitute), task,
                            'Flash plus audit scores for Flash refusals (sensitivity)')
    original = {(r['model'], r['metric']): r for r in result['rows']}
    for row in replacement:
        row['primary_refused_count'] = original[row['model'], row['metric']]['refused_count']
        row['audit_substituted_count'] = row['primary_refused_count'] - row['refused_count']
    result['audit_rows'] += replacement
