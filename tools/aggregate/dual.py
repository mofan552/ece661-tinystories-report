"""Completeness-gated full dual primary reconstructed from staged producer verdicts."""

from .judges import (
    audited_means,
    flatten,
    join_verdicts,
    judge_effects,
    legacy_reliability,
    refused,
    summarize,
    validated_verdicts,
)


def complete_pair(paths, items, key, task):
    """Return full-pool judges only when all original IDs are unique, present and terminal."""
    if not paths.get('secondary'):
        raise ValueError('CLI Sonnet full-pool verdicts pending')
    expected = {i['item_id'] for i in items}
    first, second = [validated_verdicts(paths[k], task) for k in ('primary', 'secondary')]
    if len(items) != len(expected) or set(key) != expected or any(set(v) != expected for v in (first, second)):
        raise ValueError('Dual item/key/verdict IDs mismatch or incomplete')
    return first, second


def sensitivity_rows(paths, items, key, first, second, task, result):
    """Return standalone judges and preserved agy subsets, without mixing harnesses in primary."""
    rows = summarize(join_verdicts(items, key, first), task, 'Flash-only sensitivity')
    if second is not None:
        rows += summarize(join_verdicts(items, key, second), task, 'CLI Sonnet-only sensitivity')
    result['full_pool_effects'] = full_pool_effects(rows)
    if paths.get('agy_secondary'):
        try:
            legacy = validated_verdicts(paths['agy_secondary'], task)
            if set(legacy) - set(key):
                raise ValueError('Unknown agy sensitivity verdict IDs')
            rows += summarize(join_verdicts(items, key, legacy), task, 'agy Sonnet harness sensitivity')
        except (ValueError, KeyError, TypeError) as error:
            result['sensitivities'] = list(flatten({'agy_sonnet': {'status': 'pending', 'reason': str(error)}}))
    return rows


def full_pool_effects(rows):
    """Return independent five-seed effects for each full judge, retaining its own refusals."""
    result = []
    for estimator in ('Flash-only sensitivity', 'CLI Sonnet-only sensitivity'):
        selected = [r for r in rows if r['estimator'] == estimator]
        if not selected:
            continue
        for effect in judge_effects(selected, selected):
            for field in ('audit_effect', 'flash_effect', 'judge_sensitive'):
                effect.pop(field)
            result.append(effect | {'estimator': estimator, 'scope': 'full_pool'})
    return result


def third_verdicts(paths, pending, task):
    """Require exactly the full trigger set; zero triggers need no adjudicator file."""
    if not paths.get('adjudicator'):
        if pending:
            raise ValueError('Dual adjudication pending')
        return {}
    third = validated_verdicts(paths['adjudicator'], task)
    if set(third) != {i['item_id'] for i in pending}:
        raise ValueError('Dual adjudication incomplete or contains foreign IDs')
    return third


def pair_outputs(root, paths, items, key, first, second, task, result):
    """Attach full-pool pre-adjudication reliability and matched effect sensitivity in place."""
    stats = legacy_reliability(root, items, key, first, second, task)
    stats.update(status='complete', scope='full_dual_pool', selected_count=len(items))
    result['reliability'] = list(flatten(stats))
    result['status'].update(audit_coverage_status='complete', audit_status='complete',
                            reliability_status='complete', judge_coverage_status='complete')
    a, b = audited_means(items, key, first, second, task)
    result['effects'] = judge_effects(a, b)
    result['audit_rows'] = sensitivity_rows(paths, items, key, first, second, task, result)


def read_dual_pool(root, pool, paths, items, key, result):
    """Fill primary only after both judges and every trigger are complete; keep pending reasons."""
    from tools.judge import judge
    from tools.judge.dual import resolution_counts, resolve_pool

    task, status = pool['task'], result['status']
    status.update(protocol='dual', judge_coverage_status='pending', adjudication_status='pending')
    try:
        first = validated_verdicts(paths['primary'], task)
        if set(first) != {i['item_id'] for i in items} or set(key) != set(first):
            raise ValueError('Flash item/key/verdict IDs mismatch')
        result['audit_rows'] = sensitivity_rows(paths, items, key, first, None, task, result)
        first, second = complete_pair(paths, items, key, task)
        pair_outputs(root, paths, items, key, first, second, task, result)
        pending = [i for i in items if judge.needs_adjudication(first[i['item_id']], second[i['item_id']], task)]
        status['adjudication_trigger_count'] = len(pending)
        from .runtime import adjudicator_requirement

        adjudicator_requirement(result, pending)
        third = third_verdicts(paths, pending, task)
        verdicts = resolve_pool(items, first, second, third, task, judge.final_verdict)
        result['_resolved_verdicts'] = verdicts
        rows = join_verdicts(items, key, verdicts)
        result['rows'] = summarize(rows, task, 'Dual-judge primary')
        status.update(status='complete', item_count=len(rows), adjudication_status='complete',
                      adjudicated=len(third), **resolution_counts(verdicts, first, second, third, task))
        result['failures'] = [r for r in rows if not refused(r) and (r.get('label') == 'failure' or
                               task == 'c9' and min(r[s] for s in ('grammar', 'creativity',
                                                                 'consistency', 'plot_coherence')) <= 3)][:60]
    except (ValueError, KeyError, TypeError) as error:
        status['reason'] = str(error)
    return result
