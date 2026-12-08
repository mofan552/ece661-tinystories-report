"""Logical-cell effects and reconciliation for the crossed paper-prompt experiment."""

from collections import Counter, defaultdict
from pathlib import Path

from tools.paper_figs.common import LABELS, judge, private_pool, write_csv
from tools.paper_figs.scored_pool import paired_label

from tinystories.io_utils import read_json

SESSION_CHANGE = 'combined evaluator and session change'
SENSITIVITIES = ('disputed_lower', 'disputed_higher')


def label_views(pool):
    """Build per-item labels for each estimator, replacing only two defined, differing votes."""
    stages = pool['raters']
    final = {uid: paired_label(row) for uid, row in stages['final'].items()}
    views = {'final_panel': final}
    for role in ('primary', 'secondary'):
        views[role] = {uid: paired_label(v) for uid, v in stages[pool['panel'][role]].items()}
    for name, choose in zip(SENSITIVITIES, (min, max), strict=True):
        adjusted = final.copy()
        for uid in adjusted:
            votes = (views['primary'][uid], views['secondary'][uid])
            if None not in votes and votes[0] != votes[1]:
                adjusted[uid] = choose(votes, key=LABELS.index)
        views[name] = adjusted
    return views


def success_effect(panel, fields, coefficients):
    """Return a signed difference in success counts on jointly defined logical cells."""
    joint = [row for row in panel if all(row[field] is not None for field in fields)]
    value = sum(c * (row[f] == 'success') for row in joint
                for f, c in zip(fields, coefficients, strict=True))
    return {'scheduled': len(panel), 'defined': len(joint), 'missing': len(panel) - len(joint),
            'success_count': value if joint else None}


def column_groups(rows, changed_only):
    """Group each eligible released model-prompt once by column and in the pooled total."""
    groups = defaultdict(list)
    for row in rows:
        if row['column'] and (not changed_only or not row['shared_unchanged']):
            for group in (row['column'], 'pooled'):
                groups[group].append(row)
    return groups


def crossed_table(rows):
    """Compare ASCII minus PDF at fixed display or generation, with complete-quartet interaction."""
    pp, aa = 'full_pdf', 'full_ascii'
    pa, ap = 'crossed_full_pdf', 'crossed_full_ascii'
    metrics = [('cell', 'pdf', 'pdf', [pp], [1]), ('cell', 'pdf', 'ascii', [pa], [1]),
               ('cell', 'ascii', 'pdf', [ap], [1]), ('cell', 'ascii', 'ascii', [aa], [1]),
               ('generation_effect', 'ascii_minus_pdf', 'pdf', [ap, pp], [1, -1]),
               ('generation_effect', 'ascii_minus_pdf', 'ascii', [aa, pa], [1, -1]),
               ('display_effect', 'pdf', 'ascii_minus_pdf', [pa, pp], [1, -1]),
               ('display_effect', 'ascii', 'ascii_minus_pdf', [aa, ap], [1, -1]),
               ('interaction', 'ascii_minus_pdf', 'ascii_minus_pdf', [aa, pa, ap, pp], [1, -1, -1, 1])]
    return [dict(column=col, measure=metric, generation_arm=gen, display_arm=display,
                 **success_effect(panel, fields, signs))
            for col, panel in column_groups(rows, True).items()
            for metric, gen, display, fields, signs in metrics]


def released_contrasts(rows):
    """Report paired full-output success-count differences on all and changed prompts."""
    return [dict(column=col, panel=scope, contrast='ascii_minus_pdf',
                 **success_effect(group, ['full_ascii', 'full_pdf'], [1, -1]))
            for scope in ('all', 'changed')
            for col, group in column_groups(rows, scope == 'changed').items()]


def pool_accounting(pool):
    """Count scheduled slots, aliases, shared-arm reuse, physical ratings and distinct text pairs."""
    keys = pool['key']
    study = [k for k in keys.values() if not k['crossed'] and k['variant'] != 'repeat']
    crossed = sum(k['crossed'] for k in keys.values())
    repeats = sum(k['variant'] == 'repeat' for k in keys.values())
    aliases = sum(len(k['aliases']) for k in study)
    shared = sum(1 + len(k['aliases']) for k in study if k['shared_ascii'])
    slots = len(study) + aliases
    if (slots, repeats, crossed) != (1786, 80, 224):
        raise ValueError('Logical slots differ from registered study, repeat or crossed counts')
    return {'section': 'pool', 'study_slots': slots, 'repeat_slots': repeats, 'crossed_slots': crossed,
            'logical_slots': slots + repeats + crossed, 'physical_items': len(keys),
            'unique_texts': len({(i['prompt'], i['completion']) for i in pool['items']}),
            'aliased_slots': aliases, 'unchanged_arm_reuses': shared, 'reused_ratings': aliases + shared}


def judge_accounting(pool, directory=None):
    """Count observed singleton judgments, refusals, missing verdicts and archived CLI attempts."""
    stages = pool['raters']
    roles = pool['panel']
    first, second = (stages[roles[k]] for k in ('primary', 'secondary'))
    pending = {uid for uid in first.keys() & second.keys() if judge.needs_adjudication(first[uid], second[uid], 'e1')}
    final = stages['final']
    third = pool.get('adjudications')
    if third is None:
        third = {uid: final[uid] for uid in pending
                 if uid in final and final[uid]['resolution'] in ('adjudicated', 'adjudicator_refused')}
    result = []
    for role in ('primary', 'secondary', 'adjudicator', 'final_panel'):
        name = roles.get(role, 'final')
        eligible = pending if role == 'adjudicator' else pool['key'].keys()
        votes = third if role == 'adjudicator' else stages[name]
        refused = sum(paired_label(v) is None for v in votes.values())
        missing = eligible - votes.keys()
        attempts = archived_attempts(directory, role, name) if directory else Counter()
        if attempts.keys() - eligible:
            raise ValueError(f'Archived judge attempt outside scheduled population: {name}')
        attempted = attempts.keys() | votes.keys()
        result.append(dict(section='judge', judge=role, judge_id=name, scheduled=len(eligible),
                           judge_item_calls=len(attempted) if role != 'final_panel' else 0,
                           archived_cli_attempts=sum(attempts.values()) if attempts else None,
                           defined=len(votes) - refused, refusals=refused, missing=len(missing) + refused,
                           missing_verdicts=len(missing), attempted_without_verdict=len(missing & attempts.keys())))
    return result


def archived_attempts(directory, role, name):
    """Count preserved request records by anonymous ID without reading judge-visible text."""
    if role == 'final_panel':
        return Counter()
    suffix = '__dual' if role == 'adjudicator' else ''
    root = Path(directory) / 'raw' / (name + suffix)
    return Counter(p.parent.name for p in root.glob('*/*.json')
                   if p.stem.rpartition('_')[2] in ('plan', 'fallback', 'claude'))


def unfinished_ledger(directory, out):
    """Publish counts only for unfinished grading on a fresh output path, then stop aggregation."""
    directory = Path(directory)
    report = directory / 'report.json'
    if report.is_file() and read_json(report).get('status') == 'complete':
        return
    if out.exists() and any(p.name != 'p013_reconciliation.csv' for p in out.iterdir()):
        raise ValueError('Incomplete grading requires a fresh diagnostic output directory')
    items = judge.load_items(directory, 'e1')
    data, _ = private_pool(directory, 'e1', items)
    roles = judge.panel(judge.registered_panel(directory))
    stages = {'final': {}}
    for role in ('primary', 'secondary', 'adjudicator'):
        name = roles[role]
        dual = 'dual' if role == 'adjudicator' else None
        population = items
        if dual:
            first, second = (stages[roles[r]] for r in ('primary', 'secondary'))
            pending = {uid for uid in first.keys() & second.keys()
                       if judge.needs_adjudication(first[uid], second[uid], 'e1')}
            population = [i for i in items if i['item_id'] in pending]
        stages[name] = (judge.read_verdicts(directory, name, population, 'e1', protocol=dual, allow_partial=True)
                        if judge.verdict_path(directory, name, protocol=dual).exists() else {})
    pool = dict(items=items, key=data['key'], panel=roles, raters=stages, adjudications=stages[roles['adjudicator']])
    rows = [pool_accounting(pool), *judge_accounting(pool, directory)]
    write_csv(out / 'p013_reconciliation.csv', rows, list(dict.fromkeys(k for r in rows for k in r)))
    raise ValueError('Incomplete grading: reconciliation written; judged analysis requires a complete report')


def reconciliation(pool, tables, directory=None):
    """Link each numerical table row to its scheduled and defined analysis denominator."""
    result = [pool_accounting(pool), *judge_accounting(pool, directory)]
    for table, rows in tables.items():
        for i, row in enumerate(rows, 1):
            if table == 'p013_transitions':
                scheduled, defined, unit = 1, 1, 'model-prompt record'
            elif 'denominator_per_seed' in row or row.get('level') == 'configuration_mean':
                scheduled, defined, unit = 5, row['n'], 'paired seeds' if 'contrast' in row else 'seeds'
            else:
                defined = row['defined'] if 'defined' in row else row['count']
                scheduled = row.get('denominator', row.get('scheduled', defined + row.get('refused_count', 0)))
                unit = 'pairs' if 'matrix' in row else 'logical cells'
            record = dict(section='analysis', table=table, data_row=i, judge=row.get('judge'),
                          sensitivity=row.get('sensitivity'), scheduled=scheduled, defined=defined, unit=unit)
            for field in ('denominator_per_seed', 'jointly_defined_with_full', 'panel', 'category',
                          'model', 'column', 'configuration', 'variant', 'arm', 'measure', 'from', 'to'):
                if field in row:
                    record[field] = row[field]
            if row.get('level') == 'configuration_mean':
                record['denominator_per_seed'] = row['denominator']
            result.append(record)
    return result


def measurement_denominators(census, likelihood, provenance):
    """Reconcile the census, sign test, likelihood and provenance denominators in the summary."""
    result = []
    for name in ('cells', 'byte_identity', 'pdf_regeneration', 'own_ascii', 'typography_only'):
        result.append(dict(section='analysis', table='census.' + name, scheduled=len(census[name]),
                           defined=len(census[name]), unit='records'))
    for i, row in enumerate(census['summary'], 1):
        result.append(dict(section='analysis', table='census.summary', data_row=i, panel=row['panel'],
                           arm=row['arm'], scheduled=int(row['total']), defined=int(row['total']), unit='cells'))
    sign = census['sign_test']
    result.append(dict(section='analysis', table='census.sign_test', scheduled=len(sign['delta']),
                       defined=sign['non_tied'], unit='opening-quote prompts'))
    for i, row in enumerate(likelihood['per_column'], 1):
        n = int(row['n_tokens'])
        result.append(dict(section='analysis', table='repaired_likelihood.per_column', data_row=i,
                           column=row['column'], scheduled=int(row['n_cells']), defined=int(row['n_cells']),
                           unit='cells', tokens=n, finite_tokens=n - int(row['out_of_mask_tokens'])))
    result.append(dict(section='analysis', table='release_provenance', scheduled=len(provenance),
                       defined=len(provenance), unit='release repositories'))
    return result
