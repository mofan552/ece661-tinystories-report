"""Full-pool dual primary estimates, pre-adjudication reliability and sensitivities."""

import json
from pathlib import Path

from audit import load_audit, private_pool
from protocol import (
    JUDGES,
    SCORES,
    is_refused,
    needs_adjudication,
    panel,
    primary_judges,
)
from reliability import reliability_report
from reporting import joined_rows, model_comparison
from runtime_segments import judge_segments

from tinystories.io_utils import atomic_file, write_json

REPORT_WORDING = (
    'After a quota-driven amendment, we restored full dual judging using newly available '
    'subscription access. Released-model E1 results and C9 Flash scores had already been '
    "computed (E1 inspected); our models' partially computed Flash scores remained uninspected. "
    'The amendment log records that no one read the 140-item Sonnet audit scores. Every item '
    'was assessed separately by Flash and CLI Sonnet, withholding model identities and the '
    "other judge's scores; specified disagreements underwent Argon adjudication. Earlier "
    'agy-Sonnet ratings were retained only for sensitivity analyses. This amended implementation '
    'measures fixed-prompt, LLM-scored performance. Agreement does not establish human validity; '
    'shared judge biases remain possible, and no human audit was completed.')


def resolve_pool(items, first, second, third, task, final_verdict, panel_name='v1'):
    """Resolve every item with refusal flags and per-dimension adjudication; return verdict map."""
    result = {}
    for item in items:
        uid = item['item_id']
        a, b = first[uid], second[uid]
        verdict = final_verdict(a, b, task, third.get(uid))
        result[uid] = verdict | {'refused_judges': [model for model, value in
                                  zip(primary_judges(panel_name), (a, b), strict=True) if is_refused(value)]}
    return result


def resolution_counts(verdicts, first, second, third, task, panel_name='v1'):
    """Return primary resolution/refusal denominators, including dimension-specific overrides."""
    rows = list(verdicts.values())
    return {'refused_count': sum(is_refused(v) for v in rows),
            'one_judge_refused_count': sum(bool(v.get('one_judge_refused')) for v in rows),
            'both_judges_refused_count': sum(v['resolution'] == 'both_judges_refused' for v in rows),
            'judge_refused_counts': {model: sum(is_refused(v) for v in values.values())
                                    for model, values in zip(primary_judges(panel_name), (first, second), strict=True)},
            'adjudicator_refused_count': sum(is_refused(v) for v in third.values()),
            'resolution_counts': {name: sum(v['resolution'] == name for v in rows) for name in
                                  sorted({v['resolution'] for v in rows})},
            'adjudicated_dimensions': {s: sum(s in v.get('adjudicated_dimensions', []) for v in rows)
                                       for s in SCORES} if task == 'c9' else {}}


def agy_sensitivity(directory, items, task, read_verdicts, row_builder, summarize_models):
    """Keep unavailable/invalid historical ratings pending without blocking complete dual primary."""
    try:
        return read_agy_sensitivity(directory, items, task, read_verdicts, row_builder, summarize_models)
    except (ValueError, KeyError, TypeError, FileNotFoundError) as error:
        return {'status': 'pending', 'count': 0, 'reason': str(error)}


def read_agy_sensitivity(directory, items, task, read_verdicts, row_builder, summarize_models):
    """Read preserved agy Sonnet full/audit outputs as sensitivity only; never mix into primary."""
    model = JUDGES[1]
    full = directory / 'verdicts' / f'{model}.json'
    audit = directory / 'verdicts' / f'{model}__audit.json'
    selected, subset = items, None
    if not full.exists():
        if not audit.exists():
            return {'status': 'pending', 'count': 0}
        selected, _ = load_audit(directory, task, items)
        subset = 'audit'
    values = read_verdicts(directory, model, selected, task, subset, allow_partial=True)
    selected = [i for i in selected if i['item_id'] in values]
    return {'status': 'complete' if len(selected) == len(items) else 'subset',
            'judge_id': model, 'count': len(selected), 'scope': 'agy harness sensitivity only',
            'model_summaries': summarize_models(row_builder(selected, values), task)}


def build_summary(directory, task, items, data, first, second, third, pending, callbacks, panel_name='v1'):
    """Build complete dual estimates and all secondary outputs without writing; return rows/summary."""
    summarize, final, repeat, read = callbacks

    def rows(group, values):
        """Join anonymous items with private identities after judging; return report rows."""
        return joined_rows(group, data['key'], values, repeat)

    primary, secondary = primary_judges(panel_name)
    adjudicator = panel(panel_name)['adjudicator']
    resolved = resolve_pool(items, first, second, third, task, final, panel_name)
    primary_rows = rows(items, resolved)
    reliability = reliability_report(items, data['key'], first, second, task)
    reliability.update(status='complete', scope='full_dual_pool', selected_count=len(items))
    paired = [i for i in items if not is_refused(first[i['item_id']]) and
              not is_refused(second[i['item_id']])]
    sensitivity = {name: {'judge_id': model, 'count': len(items),
                         'model_summaries': summarize(rows(items, values), task, data['excluded'])}
                   for name, model, values in [('flash_only' if panel_name == 'v1' else 'primary_only', primary, first),
                                               ('sonnet_only', secondary, second)]}
    sensitivity['condition_effects'] = model_comparison(rows(paired, first), rows(paired, second),
                                                       task, summarize)
    wording = (f'Independent judges {primary} and {secondary} graded each item. '
               f'{adjudicator} resolved disagreements under the registered dual protocol.')
    if panel_name == 'v1':
        sensitivity['agy_sonnet'] = agy_sensitivity(directory, items, task, read, rows, summarize)
        wording = REPORT_WORDING
    summary = {'task': task, 'protocol': 'dual', 'status': 'complete', 'count': len(items),
               'estimator': 'dual_judge_primary', 'judge_ids': [primary, secondary],
               'adjudicator_id': adjudicator, 'protocol_amendment': wording,
               'human_validation': 'No human audit was completed; inter-judge reliability only.',
               'genuine_empty_generation_count': sum(not i['completion'].strip() for i in items),
               'excluded_count': len(data['excluded']), 'reliability': reliability,
               'adjudication_trigger_count': len(pending), 'adjudicated': len(third),
               'adjudication_rate': len(pending) / len(items) if items else 0,
               'sensitivity': sensitivity,
               'model_summaries': summarize(primary_rows, task, data['excluded']),
               **resolution_counts(resolved, first, second, third, task, panel_name)}
    return primary_rows, summary


def generate_report(directory, task, *, load_items, read_verdicts, summarize_models,
                    final_verdict, repetition_rate, panel_name='v1'):
    """Validate complete dual sources/adjudications, then publish primary rows and report."""
    directory = Path(directory)
    items = load_items(directory, task)
    data, _ = private_pool(directory, task, items)
    judges = primary_judges(panel_name)
    adjudicator = panel(panel_name)['adjudicator']
    first, second = [read_verdicts(directory, model, items, task) for model in judges]
    pending = [i for i in items if needs_adjudication(first[i['item_id']], second[i['item_id']], task)]
    path = directory / 'verdicts' / f'{adjudicator}__dual.json'
    if pending and not path.exists():
        raise ValueError('Missing dual adjudications; run adjudicate --protocol dual')
    third = read_verdicts(directory, adjudicator, pending, task, protocol='dual') if path.exists() else {}
    rows, summary = build_summary(directory, task, items, data, first, second, third, pending,
                                   (summarize_models, final_verdict, repetition_rate, read_verdicts), panel_name)
    summary['runtime_segments'] = judge_segments({
        **{model: directory / 'verdicts' / f'{model}.json' for model in judges},
        adjudicator: path}, items)
    with atomic_file(directory / 'final.jsonl') as stream:
        for row in rows:
            stream.write(json.dumps(row, ensure_ascii=False) + '\n')
    write_json(directory / 'report.json', summary)
    failures = [r for r in rows if not is_refused(r) and (r.get('label') == 'failure' or
                (task == 'c9' and min(r[s] for s in SCORES) <= 3))]
    write_json(directory / 'failure_examples.json', failures[:60])
    return summary
