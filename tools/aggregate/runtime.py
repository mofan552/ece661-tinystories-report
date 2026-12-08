"""Validated pool provenance and exploratory runtime-stratified judge contrasts."""

from collections import Counter

from tools.judge.runtime_segments import cli_version, runtime_segments, segment_item_ids

from .inference import SEEDS
from .io import model_identity, read_json, write_csv
from .losses import contrast_row, seed_maps

ROLES = ('primary', 'secondary', 'agy_secondary', 'adjudicator')


def pool_provenance(paths, items, dual, pool):
    """Keep role, actual judge ID and required/optional availability separate without collisions."""
    result = {}
    for role in ROLES:
        required = role == 'primary' or dual and role == 'secondary'
        path = paths.get(role)
        entry = {'role': role, 'judge': None, 'status': 'required_missing' if required else 'optional_absent',
                 'required': required, 'segments': []}
        if path and items is None:
            entry['status'] = 'population_missing'
        elif path:
            saved = read_json(path)
            try:
                segments = runtime_segments(saved, items)
            except ValueError as error:
                # Existing invalid non-history verdicts stay visibly pending in scoring.
                if saved.get('runtime_history') or not str(error).startswith(
                        ('Invalid verdict', 'Duplicate verdict', 'Foreign saved verdict')):
                    raise
                entry.update(status='invalid', reason=str(error))
                result[role] = entry
                continue
            judge = saved['identity']['protocol'].get('model_id')
            if not isinstance(judge, str) or not judge:
                raise ValueError('Aggregate provenance requires actual judge model_id')
            entry.update(judge=judge, status='present', segments=segments, path=str(path),
                         switches=[s['ended_at'] for s in saved.get('runtime_history', [])])
        elif role == 'adjudicator':
            entry['status'] = 'requirement_pending'
        elif role in pool.get('files', {}):
            entry['status'] = 'required_missing' if required else 'optional_missing'
        result[role] = entry
    return result


def adjudicator_requirement(result, pending):
    """Resolve conditional provenance requirement after scoring computes the exact trigger set."""
    entry = result['runtime_segments'].get('adjudicator')
    if entry is not None:
        entry['required'] = bool(pending)
        if entry['status'] != 'present':
            entry['status'] = 'required_missing' if pending else 'optional_absent'


def segment_groups(saved):
    """Return closed/current segment identities and their validated member IDs in order."""
    return [(s['identity'], s['item_ids']) for s in saved.get('runtime_history', [])] + [
        (saved['identity'], segment_item_ids(saved))]


def runtime_counts(pool, role, saved, key):
    """Map segment IDs through the private key to condition/seed counts, including zero cells."""
    groups = segment_groups(saved)
    cells = {model_identity(v['model_key'])[:2] for v in key.values()}
    rows = []
    for index, (identity, ids) in enumerate(groups):
        counts = Counter(model_identity(key[u]['model_key'])[:2] for u in ids)
        for condition, seed in sorted(cells, key=lambda c: (c[0], c[1] or 0)):
            rows.append({'pool': pool, 'judge': identity['protocol']['model_id'],
                         'cli_version': cli_version(identity), 'condition': condition, 'seed': seed,
                         'item_count': counts[condition, seed], 'role': role, 'segment_index': index})
    return rows


def per_seed_counts(rows, metric, left, right):
    """Return scored item denominators per condition and seed for one paired endpoint."""
    result = {}
    for side, condition in (('left', left), ('right', right)):
        for seed in SEEDS:
            group = [r for r in rows if r['metric'] == metric and r['condition'] == condition
                     and r['seed'] == seed]
            result[f'n_{side}_{seed}'] = sum(r['scored_count'] for r in group)
            result[f'items_{side}_{seed}'] = sum(r['item_count'] for r in group)
    return result


def segment_contrasts(rows, task):
    """Recompute the existing P006/P007 judge contrasts with five paired seeds and denominators."""
    from .judges import judge_effects

    maps = seed_maps(rows)
    for original in judge_effects(rows, rows):
        if not original['metric'].startswith(task + '/'):
            continue
        metric, left, right = (original[k] for k in ('metric', 'left', 'right'))
        family = 'P006' if left in ('deep_narrow', 'shallow_wide') else 'P007'
        effect = contrast_row(maps, metric, left, right, family, 'exploratory runtime sensitivity')
        denominators = per_seed_counts(rows, metric, left, right)
        if any(denominators[f'n_{side}_{seed}'] == 0 for side in ('left', 'right') for seed in SEEDS):
            effect['status'] = 'insufficient'
        yield effect | denominators


def endpoint_rows(result, items, key, saved, task):
    """Return standalone judge rows and the loaded combined primary endpoint where available."""
    from .judges import join_verdicts

    first = {v['item_id']: v for v in saved['verdicts']}
    endpoints = {'judge_only': join_verdicts(items, key, first)}
    if result.get('_resolved_verdicts'):
        endpoints['dual_primary'] = join_verdicts(items, key, result['_resolved_verdicts'])
    return endpoints


def runtime_sensitivity(pool, role, saved, items, key, result):
    """Yield before/after contrasts at every switch; adjudicators contribute counts only."""
    from .judges import summarize

    if role == 'adjudicator':
        return []
    task = result['status']['task']
    groups = segment_groups(saved)
    endpoints = endpoint_rows(result, items, key, saved, task)
    rows = []
    for boundary, history in enumerate(saved['runtime_history']):
        before = {u for _, ids in groups[:boundary + 1] for u in ids}
        after = {u for _, ids in groups[boundary + 1:] for u in ids}
        for period, ids in (('before', before), ('after', after)):
            for endpoint, joined in endpoints.items():
                subset = summarize([r for r in joined if r['item_id'] in ids], task)
                context = {'pool': pool, 'judge': saved['identity']['protocol']['model_id'],
                           'role': role, 'task': task, 'endpoint': endpoint, 'period': period,
                           'switch_index': boundary, 'switch_timestamp': history['ended_at']}
                rows.extend(context | effect for effect in segment_contrasts(subset, task))
    return rows


def add_runtime_analysis(pool, paths, items, key, result):
    """Attach additive counts/sensitivity from the checked verdict files without changing primary."""
    name = pool.get('name', f'{pool["task"]}_{pool["cohort"]}')
    result['runtime_counts'], result['runtime_sensitivity'] = [], []
    for role, entry in result['runtime_segments'].items():
        if len(entry['segments']) < 2:
            continue
        saved = read_json(paths[role])
        runtime_segments(saved, items)
        result['runtime_counts'].extend(runtime_counts(name, role, saved, key))
        result['runtime_sensitivity'].extend(runtime_sensitivity(name, role, saved, items, key, result))
    result.pop('_resolved_verdicts', None)


def runtime_outputs(directory, pools):
    """Write the two additive runtime tables, retaining a stable schema even when unaffected."""
    counts = [r for p in pools for r in p.get('runtime_counts', [])]
    sensitivity = [r for p in pools for r in p.get('runtime_sensitivity', [])]
    write_csv(directory / 'runtime_segment_counts.csv', counts or [])
    write_csv(directory / 'runtime_segment_sensitivity.csv', sensitivity or [])


def runtime_note(pools):
    """Disclose exact boundaries/counts and evidence limits without asserting no confounding."""
    entries = [(pool, entry) for pool in pools
               for entry in pool.get('runtime_segments', {}).values() if entry['segments']]
    if not any(len(entry['segments']) > 1 for _, entry in entries):
        return ''
    lines = []
    for pool, entry in entries:
        name = f'{pool["status"]["task"]}_{pool["status"]["cohort"]}'
        counts = '; '.join(f'{s["cli_version"]}: {s["item_count"]} items' for s in entry['segments'])
        boundary = ', '.join(entry['switches']) or 'none (single runtime)'
        lines.append(f'- {name}, {entry["role"]}, {entry["judge"]}: {counts}; '
                     f'switch timestamps (UTC ISO): {boundary}.')
    return ('\nCLI runtime changed within judge pools; runtime is confounded with judging order.\n'
            + '\n'.join(lines) + '\nThe amendment decision (2026-11-10 00:20 America/New_York; '
            'design C5 addendum) preceded inspection of own-model scores. The old agy 1.5.3 '
            'binary was unavailable; recorded model IDs and settings were unchanged. '
            'CLI-behaviour equivalence across versions is unverified. Condition/seed exposure '
            'is in runtime_segment_counts.csv; before/after paired contrasts and per-seed '
            'denominators are in runtime_segment_sensitivity.csv. Empty condition/seed cells '
            'are insufficient; these analyses do not establish absence of confounding. '
            'Adjudication segments report counts only because disagreement selects their items. '
            "Released-vs-own comparisons stay descriptive. All pools' versions/counts, including "
            'single-runtime released pools and CLI Sonnet, are in provenance.json.\n')
