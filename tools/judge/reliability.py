"""Pre-adjudication ordinal reliability with linked prompt-cluster bootstrap intervals."""

from collections import defaultdict

import numpy as np
from audit import training_seed
from protocol import LABELS, SCORES, is_refused, needs_adjudication


def matrix_statistics(matrix, labels):
    """Summarize a paired ordinal count matrix; return kappa, raw agreement and confusion."""
    matrix = np.asarray(matrix)
    count = int(matrix.sum())
    result = {'labels': list(labels), 'matrix': matrix.tolist(), 'count': count,
              'weighted_kappa': None, 'raw_agreement': None,
              'weighting': 'linear ordinal disagreement'}
    if not count:
        return result
    distance = np.abs(np.arange(len(labels))[:, None] - np.arange(len(labels)))
    observed = float((distance * matrix).sum()) / count
    expected = float((distance * np.outer(matrix.sum(1), matrix.sum(0))).sum()) / count ** 2
    result.update(weighted_kappa=1 - observed / expected if expected else None,
                  raw_agreement=float(np.trace(matrix)) / count)
    return result


def interval(values):
    """Return percentile 95% endpoints and defined-resample count, preserving undefined kappa."""
    defined = [v for v in values if v is not None]
    bounds = np.quantile(defined, [0.025, 0.975]).tolist() if defined else [None, None]
    return {'lower': bounds[0], 'upper': bounds[1], 'defined_resamples': len(defined)}


def paired_statistics(first, second, prompts, labels, resamples=1000, seed=661):
    """Return paired ordinal statistics and intervals; resample prompts with linked rows intact."""
    clusters = sorted(set(prompts))
    positions = {p: n for n, p in enumerate(clusters)}
    size = len(labels)
    counts = np.zeros((len(clusters), size, size), dtype=np.int64)
    for a, b, prompt in zip(first, second, prompts, strict=True):
        counts[positions[prompt], labels.index(a), labels.index(b)] += 1
    result = matrix_statistics(counts.sum(0), labels)
    rng = np.random.default_rng(seed)
    kappas, agreements = [], []
    numeric = {name: [] for name in ('mean_absolute_difference', 'mean_signed_difference',
                                     'gap_gt_2_rate')} if isinstance(labels[0], int) else {}
    for _ in range(resamples if clusters else 0):
        weights = rng.multinomial(len(clusters), np.full(len(clusters), 1 / len(clusters)))
        matrix = np.tensordot(weights, counts, axes=1)
        sample = matrix_statistics(matrix, labels)
        kappas.append(sample['weighted_kappa'])
        agreements.append(sample['raw_agreement'])
        for name, value in numeric_statistics(matrix).items() if numeric else ():
            numeric[name].append(value)
    result['ci95'] = {'weighted_kappa': interval(kappas), 'raw_agreement': interval(agreements)}
    result['ci95'].update({name: interval(values) for name, values in numeric.items()})
    result['bootstrap'] = {'unit': 'prompt_id (all linked models and replicates)',
                           'clusters': len(clusters), 'resamples': resamples, 'seed': seed}
    return result


def numeric_statistics(matrix):
    """Return signed/absolute differences and >2 gap rate from an ordered 1..10 count matrix."""
    count = int(matrix.sum())
    distance = np.arange(matrix.shape[0])[None, :] - np.arange(matrix.shape[0])[:, None]
    return {name: float((values * matrix).sum()) / count if count else None for name, values in
            [('mean_absolute_difference', np.abs(distance)), ('mean_signed_difference', distance),
             ('gap_gt_2_rate', np.abs(distance) > 2)]}


def group_reliability(items, key, first, second, task):
    """Compute one paired subset's reliability; return E1 labels or C9 dimension/age statistics."""
    refusals = {'refused_count': sum(is_refused(first[i['item_id']]) or
                                     is_refused(second[i['item_id']]) for i in items),
                'primary_refused_count': sum(is_refused(first[i['item_id']]) for i in items),
                'audit_refused_count': sum(is_refused(second[i['item_id']]) for i in items)}
    items = [i for i in items if not (is_refused(first[i['item_id']]) or
                                      is_refused(second[i['item_id']]))]
    ids = [i['item_id'] for i in items]
    prompts = [key[uid]['prompt_id'] for uid in ids]
    if task == 'e1':
        return paired_statistics([first[u]['label'] for u in ids],
                                 [second[u]['label'] for u in ids], prompts, LABELS) | refusals
    result = {'count': len(ids), 'dimensions': {}, **refusals}
    for score in SCORES:
        a, b = [first[u][score] for u in ids], [second[u][score] for u in ids]
        stats = paired_statistics(a, b, prompts, tuple(range(1, 11)))
        differences = [y - x for x, y in zip(a, b, strict=True)]
        stats.update(mean_absolute_difference=float(np.mean(np.abs(differences))) if ids else None,
                     mean_signed_difference=float(np.mean(differences)) if ids else None,
                     gap_gt_2_rate=sum(abs(d) > 2 for d in differences) / len(ids) if ids else None)
        result['dimensions'][score] = stats | refusals
    age = paired_statistics([first[u]['age_group'] for u in ids],
                            [second[u]['age_group'] for u in ids], prompts, tuple('ABCDEF'))
    # Age is a separate categorical agreement, not another scored dimension.
    age.pop('weighted_kappa')
    age['ci95'].pop('weighted_kappa')
    age.pop('weighting')
    result.update(age_group=age | refusals, signed_difference_direction='audit minus primary',
                  any_gap_gt_2_rate=sum(needs_adjudication(first[u], second[u], task)
                                        for u in ids) / len(ids) if ids else None)
    return result


def reliability_report(items, key, first, second, task):
    """Return pre-adjudication reliability overall, by category, cohort and their intersections."""
    def calculate(group):
        """Return statistics for a list of paired anonymous items using the supplied private key."""
        return group_reliability(group, key, first, second, task)

    categories = sorted({i['category'] for i in items})
    cohorts = {name: [i for i in items if (training_seed(key[i['item_id']]['model_key']) is None)
                      == (name == 'released')] for name in ('released', 'ours')}
    overall = calculate(items)
    return {'computed_before_adjudication': True, 'overall': overall,
            'count': overall['count'], 'refused_count': overall['refused_count'],
            'primary_refused_count': overall['primary_refused_count'],
            'audit_refused_count': overall['audit_refused_count'],
            'by_category': {c: calculate([i for i in items if i['category'] == c])
                            for c in categories},
            'by_cohort': {c: calculate(group) for c, group in cohorts.items()},
            'by_cohort_category': {c: {cat: calculate([i for i in group if i['category'] == cat])
                                       for cat in categories} for c, group in cohorts.items()}}


def paired_effects(model_means, task):
    """Compare descriptive condition effects across matched training seeds; flag sign reversals."""
    conditions = defaultdict(dict)
    for row in model_means:
        model = row['model_key']
        train_seed = training_seed(model)
        if train_seed is not None:
            condition = model.replace(f'-s{train_seed}', '-s*')
            conditions[(row['category'], condition)][train_seed] = row
    results = []
    groups = sorted(conditions)
    for index, (category, left) in enumerate(groups):
        for other_category, right in groups[index + 1:]:
            if category != other_category:
                continue
            a, b = conditions[(category, left)], conditions[(category, right)]
            seeds = sorted(a.keys() & b.keys())
            if not seeds:
                continue
            for metric in (('success_rate',) if task == 'e1' else SCORES):
                effects = {judge: float(np.mean([b[s][judge][metric] - a[s][judge][metric]
                                                for s in seeds])) for judge in ('primary', 'audit')}
                results.append({'category': category, 'contrast': f'{right} minus {left}',
                                'metric': metric, 'training_seeds': seeds, 'effects': effects,
                                'judge_sensitive': effects['primary'] * effects['audit'] < 0})
    return results
