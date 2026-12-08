"""Primary-only estimates, pre-adjudication reliability and separately labelled sensitivities."""

import json
from pathlib import Path

from audit import load_audit, private_pool
from protocol import ADJUDICATOR, JUDGES, SCORES, is_refused, needs_adjudication
from reliability import paired_effects, reliability_report

from tinystories.io_utils import atomic_file, read_json, write_json

REPORT_WORDING = (
    'Quota constraints prompted an amendment after released-model E1 evaluation: one LLM '
    'judged all outputs, with blinded second-judge assessment on a prespecified stratified '
    'subset. Agreement measures inter-judge reliability, not human validity; no human audit '
    'was completed. Adjudication remains model-based and may share judge biases. Findings '
    'concern fixed-prompt, LLM-scored performance and qualitative TinyStories trends, not '
    'human-validated ability or numerical equivalence to the original evaluation.')


def joined_rows(items, key, verdicts, repetition_rate):
    """Join private metadata only during reporting; return labelled rows for summaries/export."""
    return [verdicts[i['item_id']] | key[i['item_id']] | {
        'item_id': i['item_id'], 'category': i['category'], 'prompt': i['prompt'],
        'completion': i['completion'], 'repetition_rate': repetition_rate(i['completion'])}
        for i in items]


def audit_context(directory, items, task, secondary, read_verdicts):
    """Choose explicit frozen audit or complete legacy dual pool; return items, verdicts, mode."""
    if (directory / 'audit_subset.json').exists():
        selected, _ = load_audit(directory, task, items)
        second = read_verdicts(directory, secondary, selected, task, 'audit')
        return selected, second, 'audit', 'prespecified_audit_subset'
    path = directory / 'verdicts' / f'{secondary}.json'
    if path.exists() and len(read_json(path)['verdicts']) == len(items):
        return items, read_verdicts(directory, secondary, items, task), None, 'legacy_full_dual_judge'
    return [], {}, None, 'audit_pending'


def adjudicated_items(directory, items, first, second, task, subset, read_verdicts):
    """Load triggered adjudications when present; return trigger list and validated third labels."""
    pending = [i for i in items if needs_adjudication(first[i['item_id']], second[i['item_id']], task)]
    suffix = '__audit' if subset == 'audit' else ''
    path = directory / 'verdicts' / f'{ADJUDICATOR}{suffix}.json'
    third = read_verdicts(directory, ADJUDICATOR, pending, task, subset) if path.exists() else {}
    return pending, third


def model_comparison(primary_rows, audit_rows, task, summarize_models):
    """Return per-model means from identical audited cells, with descriptive paired effects."""
    first, second = [summarize_models(rows, task) for rows in (primary_rows, audit_rows)]
    metrics = ('success_rate',) if task == 'e1' else SCORES
    models = []
    for a, b in zip(first, second, strict=True):
        means = [{m: row[m] if task == 'e1' else row['means'][m] for m in metrics}
                 for row in (a, b)]
        models.append({'model_key': a['model_key'], 'category': a['category'], 'count': a['count'],
                       'refused_count': a['refused_count'],
                       'primary': means[0], 'audit': means[1]})
    return {'per_model_means': models, 'condition_effects': paired_effects(models, task),
            'condition_effects_note': 'Descriptive matched-seed contrasts; confirmatory inference '
                                      'and prespecified contrasts belong to final stage.'}


def sensitivity(items, key, first, second, third, task, row_builder, summarize_models):
    """Compare primary with audit-only and adjudicator overrides without replacing primary."""
    fields = ('label',) if task == 'e1' else (*SCORES, 'age_group')
    comparisons = []
    resolved = {}
    for item in items:
        uid = item['item_id']
        applied = uid in third and not is_refused(third[uid])
        resolved[uid] = third[uid] if applied else first[uid]
        comparisons.append({'item_id': uid, 'primary': {f: first[uid][f] for f in fields},
                            'adjudicated': {f: resolved[uid][f] for f in fields},
                            'adjudication_applied': applied})
    comparison = model_comparison(row_builder(items, first), row_builder(items, second),
                                  task, summarize_models)
    comparison.update(items=comparisons,
                      adjudicated_model_summaries=summarize_models(row_builder(items, resolved), task),
                      pending_adjudication=sum(needs_adjudication(first[i['item_id']],
                                                                 second[i['item_id']], task)
                                               and i['item_id'] not in third for i in items))
    return comparison


def pair_report(directory, items, key, first, second, task, subset, read_verdicts,
                row_builder, summarize_models):
    """Return pre-adjudication reliability and a separate sensitivity for paired items."""
    pending, third = adjudicated_items(directory, items, first, second, task, subset, read_verdicts)
    reliability = reliability_report(items, key, first, second, task)
    paired = [i for i in items if not (is_refused(first[i['item_id']]) or
                                       is_refused(second[i['item_id']]))]
    return {'reliability': reliability,
            'sensitivity': sensitivity(paired, key, first, second, third, task,
                                       row_builder, summarize_models),
            'adjudication_trigger_count': len(pending), 'adjudicated': len(third),
            'adjudication_refused_count': sum(is_refused(v) for v in third.values()),
            'adjudication_rate': len(pending) / len(paired) if paired else 0}


def legacy_report(directory, items, key, first, secondary, task, read_verdicts, final_verdict,
                  row_builder, summarize_models, pair=None):
    """Keep the historical full-pool dual/mean/adjudicated estimator explicitly labelled."""
    path = directory / 'verdicts' / f'{secondary}.json'
    if not path.exists() or len(read_json(path)['verdicts']) != len(items):
        return None
    second = read_verdicts(directory, secondary, items, task)
    pending, third = adjudicated_items(directory, items, first, second, task, None, read_verdicts)
    if pair is None:
        pair = pair_report(directory, items, key, first, second, task, None, read_verdicts,
                           row_builder, summarize_models)
    result = {'label': 'legacy_full_dual_judge', 'count': len(items), **pair}
    if len(third) == len(pending):
        verdicts = {i['item_id']: final_verdict(first[i['item_id']], second[i['item_id']], task,
                                               third.get(i['item_id'])) for i in items}
        result['model_summaries'] = summarize_models(row_builder(items, verdicts), task)
    else:
        result['status'] = 'adjudication_pending'
    return result


def add_audit_sections(summary, directory, items, key, first, task, primary, read_verdicts,
                       row_builder, summarize_models, final_verdict):
    """Attach audit reliability, sensitivity and separate historical full-pool results in place."""
    secondary = next(j for j in JUDGES if j != primary)
    selected, second, subset, mode = audit_context(directory, items, task, secondary, read_verdicts)
    pair = None
    if selected:
        pair = pair_report(directory, selected, key, first, second, task, subset, read_verdicts,
                           row_builder, summarize_models)
        summary.update(pair)
        summary['reliability'].update(status='complete', scope=mode,
                                       selected_count=len(selected))
        if subset:
            audit = read_json(directory / 'audit_subset.json')
            summary['reliability'].update(subset_hash=audit['subset_hash'],
                                          allow_existing_verdicts=audit['allow_existing_verdicts'])
    else:
        summary.update(reliability={'status': mode, 'count': 0, 'refused_count': 0},
                       sensitivity={'status': mode},
                       adjudicated=0, adjudication_rate=0, adjudication_trigger_count=0)
    legacy = legacy_report(directory, items, key, first, secondary, task, read_verdicts,
                            final_verdict, row_builder, summarize_models,
                            pair if mode == 'legacy_full_dual_judge' else None)
    if legacy is not None:
        summary['legacy_dual_judge'] = legacy
    summary['sensitivity']['refusal_substitution'] = refusal_substitution(
        items, first, second, task, row_builder, summarize_models)


def refusal_substitution(items, first, second, task, row_builder, summarize_models):
    """Restore only primary refusals using available audit scores; retain pending exclusions/counts."""
    substituted, pending, verdicts = [], [], dict(first)
    for item in items:
        uid = item['item_id']
        if not is_refused(first[uid]):
            continue
        if uid in second and not is_refused(second[uid]):
            verdicts[uid] = second[uid] | {'primary_judge_refused': True}
            substituted.append(uid)
        else:
            pending.append(uid)
    return {'estimator': 'primary_with_audit_scores_for_primary_refusals',
            'refused_count': len(substituted) + len(pending),
            'substituted_count': len(substituted), 'pending_count': len(pending),
            'substituted_item_ids': substituted, 'pending_item_ids': pending,
            'model_summaries': summarize_models(row_builder(items, verdicts), task)}


def generate_report(directory, task, primary, *, load_items, read_verdicts, summarize_models,
                    final_verdict, repetition_rate):
    """Publish primary-only report and exports; return summary with isolated audit sensitivities."""
    directory = Path(directory)
    items = load_items(directory, task)
    data, _ = private_pool(directory, task, items)
    first = read_verdicts(directory, primary, items, task)

    def row_builder(group, verdicts):
        """Join reporting metadata for supplied public items and labels; return rows."""
        return joined_rows(group, data['key'], verdicts, repetition_rate)

    rows = row_builder(items, first)
    summary = {'task': task, 'count': len(items), 'primary_judge': primary,
               'estimator': 'primary_judge_only', 'judge_ids': list(JUDGES),
               'refused_count': sum(is_refused(v) for v in first.values()),
               'adjudicator_id': ADJUDICATOR, 'protocol_amendment': REPORT_WORDING,
               'human_validation': 'No human audit was completed; inter-judge reliability only.',
               'genuine_empty_generation_count': sum(not i['completion'].strip() for i in items),
               'excluded_count': len(data['excluded']),
               'model_summaries': summarize_models(rows, task, data['excluded'])}
    add_audit_sections(summary, directory, items, data['key'], first, task, primary, read_verdicts,
                       row_builder, summarize_models, final_verdict)
    summary['runtime_segments'] = report_segments(directory, primary, items)
    with atomic_file(directory / 'final.jsonl') as stream:
        for row in rows:
            stream.write(json.dumps(row, ensure_ascii=False) + '\n')
    write_json(directory / 'report.json', summary)
    failures = [r for r in rows if not is_refused(r) and (r.get('label') == 'failure' or
                (task == 'c9' and min(r[s] for s in SCORES) <= 3))]
    write_json(directory / 'failure_examples.json', failures[:60])
    return summary


def report_segments(directory, primary, items):
    """Return segment provenance for primary and selected audit/legacy judge files."""
    from runtime_segments import judge_segments

    secondary = next(j for j in JUDGES if j != primary)
    suffix = '__audit' if (directory / 'audit_subset.json').exists() else ''
    paths = {primary: directory / 'verdicts' / f'{primary}.json',
             secondary: directory / 'verdicts' / f'{secondary}{suffix}.json',
             ADJUDICATOR: directory / 'verdicts' / f'{ADJUDICATOR}{suffix}.json'}
    return judge_segments(paths, items)
