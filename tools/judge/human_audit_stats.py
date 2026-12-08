"""Descriptive student-audit statistics; no model invocation or rating imputation."""

from collections import Counter
from itertools import combinations

import numpy as np
from protocol import DUAL_JUDGES, LABELS
from reliability import interval, matrix_statistics, paired_statistics

DIMENSIONS = ('grammar', 'creativity', 'consistency', 'plot')
SCORE_MAP = dict(zip(DIMENSIONS, ('grammar', 'creativity', 'consistency', 'plot_coherence')))


def fleiss(votes):
    """Compute unweighted Fleiss kappa for complete three-rater ordinal votes; return float/None."""
    if not votes:
        return None
    counts = np.asarray([[row.count(i) for i in range(3)] for row in votes], dtype=float)
    observed = float(((counts ** 2).sum(1) - 3).mean() / 6)
    expected = float(((counts.sum(0) / counts.sum()) ** 2).sum())
    return (observed - expected) / (1 - expected) if expected < 1 else None


def ordinal_pair(first, second, labels):
    """Return raw agreement and linear weighted kappa for paired labels with explicit n."""
    matrix = np.zeros((len(labels), len(labels)), dtype=int)
    for a, b in zip(first, second, strict=True):
        matrix[labels.index(a), labels.index(b)] += 1
    result = matrix_statistics(matrix, labels)
    return {'n': len(first), 'raw_agreement': result['raw_agreement'],
            'linear_weighted_kappa': result['weighted_kappa']}


def human_pairs(votes, labels):
    """Compare the three named student pairs; return statistics per pair."""
    return {f'{"ABC"[a]}–{"ABC"[b]}': ordinal_pair([v[a] for v in votes], [v[b] for v in votes], labels)
            for a, b in combinations(range(3), 2)}


def majority(votes):
    """Return a label only when at least two students agree; otherwise return None."""
    label, count = Counter(votes).most_common(1)[0]
    return label if count >= 2 else None


def e1_statistics(entries, ratings, resamples):
    """Compute human agreement and judge-versus-majority estimates; return summary and item rows."""
    ids = [uid for uid, entry in entries.items() if entry['task'] == 'e1']
    votes = [[r[uid]['label'] for r in ratings] for uid in ids]
    majorities = {uid: majority(v) for uid, v in zip(ids, votes, strict=True)}
    result = {'n': len(ids), 'majority_n': sum(v is not None for v in majorities.values()),
              'no_majority_n': sum(v is None for v in majorities.values()),
              'pairwise': human_pairs(votes, LABELS),
              'fleiss_kappa': {'n': len(ids), 'value': fleiss(
                  [[LABELS.index(v) for v in row] for row in votes])}, 'llm_vs_majority': {}}
    for judge in (*DUAL_JUDGES, 'final'):
        pairs = [(uid, entries[uid]['final'] if judge == 'final' else entries[uid]['judges'][judge])
                 for uid in ids if majorities[uid] is not None]
        pairs = [(uid, v) for uid, v in pairs if v.get('label') in LABELS]
        humans, models = [majorities[u] for u, _ in pairs], [v['label'] for _, v in pairs]
        prompts = [entries[u]['prompt_id'] for u, _ in pairs]
        stats = paired_statistics(humans, models, prompts, LABELS, resamples=resamples)
        stats.update(n=len(pairs), excluded_no_majority=result['no_majority_n'],
                     excluded_judge_unavailable=result['majority_n'] - len(pairs),
                     confusion_rows='human majority', confusion_columns='LLM',
                     success_rate_difference=(models.count('success') - humans.count('success'))
                     / len(pairs) if pairs else None, difference_direction='LLM minus human')
        result['llm_vs_majority'][judge] = stats
    rows = [{'audit_id': u, 'task': 'e1', 'dimension': 'label', 'n': 1, 'raters_n': 3,
             'human_majority': majorities[u] or 'no_majority', 'human_mean': '',
             'llm_final': entries[u]['final']['label']} for u in ids]
    return result, rows


def average_ranks(values):
    """Return one-based average ranks, handling ties exactly without an optional dependency."""
    values = np.asarray(values)
    order = np.argsort(values, kind='stable')
    ranks = np.empty(len(values), dtype=float)
    start = 0
    while start < len(order):
        end = start + 1
        while end < len(order) and values[order[end]] == values[order[start]]:
            end += 1
        ranks[order[start:end]] = (start + 1 + end) / 2
        start = end
    return ranks


def spearman(first, second):
    """Return average-rank Spearman correlation, or None for fewer than two/constant values."""
    if len(first) < 2:
        return None
    a, b = average_ranks(first), average_ranks(second)
    if np.ptp(a) == 0 or np.ptp(b) == 0:
        return None
    return float(np.corrcoef(a, b)[0, 1])


def correlation_ci(first, second, prompts, resamples=1000):
    """Return Spearman and percentile 95% CI from linked prompt-cluster bootstrap, seed 661."""
    groups = {p: [i for i, v in enumerate(prompts) if v == p] for p in sorted(set(prompts))}
    clusters = list(groups)
    rng = np.random.default_rng(661)
    values = []
    for _ in range(resamples if clusters else 0):
        positions = [i for c in rng.integers(0, len(clusters), len(clusters))
                     for i in groups[clusters[c]]]
        values.append(spearman([first[i] for i in positions], [second[i] for i in positions]))
    return {'n': len(first), 'value': spearman(first, second), 'ci95': interval(values),
            'clusters': len(clusters), 'unit': 'prompt_id (all linked items)',
            'resamples': resamples, 'seed': 661}


def c9_statistics(entries, ratings, resamples):
    """Compute per-dimension human pair kappa and final-LLM minus mean-human scores."""
    ids = [uid for uid, entry in entries.items() if entry['task'] == 'c9']
    prompts = [entries[u]['prompt_id'] for u in ids]
    result, rows = {'n': len(ids), 'dimensions': {}}, []
    for dimension in DIMENSIONS:
        votes = [[r[u][dimension] for r in ratings] for u in ids]
        means = [sum(v) / 3 for v in votes]
        final = [entries[u]['final'][SCORE_MAP[dimension]] for u in ids]
        differences = [m - h for m, h in zip(final, means, strict=True)]
        pairs = human_pairs(votes, tuple(range(1, 11)))
        kappas = [v['linear_weighted_kappa'] for v in pairs.values()]
        defined = [v for v in kappas if v is not None]
        result['dimensions'][dimension] = {
            'n': len(ids), 'pairwise': pairs, 'mean_pairwise_linear_weighted_kappa':
            sum(defined) / 3 if len(defined) == 3 else None, 'defined_pairs': len(defined),
            'mean_human_score': sum(means) / len(ids) if ids else None,
            'mean_signed_difference': sum(differences) / len(ids) if ids else None,
            'mean_absolute_difference': sum(map(abs, differences)) / len(ids) if ids else None,
            'difference_direction': 'LLM final minus mean human',
            'spearman': correlation_ci(final, means, prompts, resamples)}
        rows.extend({'audit_id': u, 'task': 'c9', 'dimension': dimension, 'n': 1, 'raters_n': 3,
                     'human_majority': '', 'human_mean': h, 'llm_final': m}
                    for u, h, m in zip(ids, means, final, strict=True))
    return result, rows
