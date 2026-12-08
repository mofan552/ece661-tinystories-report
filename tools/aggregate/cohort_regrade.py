"""Matched reference completions across two grading sessions, without causal attribution."""

import hashlib
from collections import Counter
from statistics import mean

from .cohort_inputs import expected_models
from .cohort_judges import c9_summary, cell_identity, e1_summary, run_rows
from .inference import SEEDS
from .judges import SCORES, refused

STAGES = ('primary', 'secondary', 'adjudicator', 'resolved')
LABELS = ('success', 'partial', 'failure', 'judge_refused')


def reference_index(pool):
    """Index reference items by model/prompt/draw, retaining exact completion bytes as hashes."""
    result = {}
    for item in pool['items']:
        identity = cell_identity(pool['key'][item['item_id']])
        if identity[0] not in expected_models(True):
            continue
        if identity in result:
            raise ValueError('Duplicate reference model/prompt/draw')
        result[identity] = {'item_id': item['item_id'],
            'completion_sha256': hashlib.sha256(item['completion'].encode('utf-8')).hexdigest(),
            'prompt': item['prompt'], 'category': item['category']}
    return result


def match_reference(first, second, expected_count):
    """Require complete one-to-one reference matches and byte-identical completion text."""
    old, new = reference_index(first), reference_index(second)
    if len(old) != expected_count or set(old) != set(new):
        raise ValueError(f'Reference matched count mismatch: expected {expected_count}')
    pairs = []
    for key in sorted(old):
        a, b = old[key], new[key]
        if a['completion_sha256'] != b['completion_sha256']:
            raise ValueError(f'Reference completion SHA-256 mismatch: {key}')
        if any(a[k] != b[k] for k in ('prompt', 'category')):
            raise ValueError(f'Reference prompt/category mismatch: {key}')
        pairs.append((a['item_id'], b['item_id']))
    return pairs


def label(verdict):
    """Return a scored E1 label or the explicit terminal refusal category."""
    return 'judge_refused' if refused(verdict) else verdict['label']


def transitions(first, second, pairs):
    """Return complete label matrices, margins and block totals; third-judge rows use intersection."""
    rows = []
    for stage in STAGES:
        old, new = first['stages'][stage], second['stages'][stage]
        joint = [(a, b) for a, b in pairs if a in old and b in new]
        counts = Counter((label(old[a]), label(new[b])) for a, b in joint)
        for left in (*LABELS, 'total'):
            for right in (*LABELS, 'total'):
                count = sum(n for (a, b), n in counts.items()
                            if (left == 'total' or a == left) and (right == 'total' or b == right))
                rows.append({'stage': stage, 'first_session_label': left,
                    'second_session_label': right, 'count': count, 'matched_count': len(joint),
                    'reference_matched_count': len(pairs)})
    return rows


def stage_counts(pool, ids):
    """Return success/scored/refusal counts per judge on matched reference items only."""
    result = {}
    for stage in STAGES:
        verdicts = [pool['stages'][stage][uid] for uid in ids if uid in pool['stages'][stage]]
        result.update({f'{stage}_successes': sum(label(v) == 'success' for v in verdicts),
                       f'{stage}_scored_count': sum(not refused(v) for v in verdicts),
                       f'{stage}_refused_count': sum(refused(v) for v in verdicts)})
    return result


def e1_session(pool, ids, agreement, matched_count, design):
    """Summarize one reference grading session with counts, seed means and versions only."""
    first, second, third = (pool['stages'][k] for k in STAGES[:3])
    disagreements = [u for u in ids if {label(first[u]), label(second[u])} == {'success', 'partial'}]
    row = {'session': f'{"first" if pool["session"] == 1 else "second"} grading session',
           'matched_count': matched_count, **stage_counts(pool, ids),
           'both_judges_success': sum(label(first[u]) == label(second[u]) == 'success' for u in ids),
           'adjudicated_count': sum(u in third for u in ids),
           'success_partial_resolved_to_success': sum(label(third[u]) == 'success' for u in disagreements),
           'success_partial_total': len(disagreements), 'resolved_between_sessions_agreement': agreement}
    for panel in e1_summary(run_rows(pool, True), design):
        name = panel['panel']
        row[f'resolved_{name}_successes'] = sum(panel[f'seed_{s}'] for s in SEEDS)
        row[f'resolved_{name}_denominator_per_seed'] = panel['denominator']
        row.update({f'resolved_{name}_{k}': panel[k] for k in
                    ('mean', 'sd', 'min', 'max', *(f'seed_{s}' for s in SEEDS))})
    for role, segments in pool['versions'].items():
        row[f'{role}_client_versions'] = '; '.join(dict.fromkeys(s['cli_version'] for s in segments))
    return row


def e1_comparison(first, second, pairs, design):
    """Return two session rows with a common resolved-label agreement denominator."""
    agreement = mean(label(first['stages']['resolved'][a]) == label(second['stages']['resolved'][b])
                     for a, b in pairs)
    return [e1_session(pool, [p[index] for p in pairs], agreement, len(pairs), design)
            for index, pool in enumerate((first, second))]


def resolved_seed_means(pool):
    """Return reference grammar/consistency five-seed means using the published estimator."""
    rows = c9_summary(run_rows(pool, True))
    return {r['metric'].rsplit('/', 1)[1]: r for r in rows}


def c9_comparison(first, second, pairs):
    """Compare jointly scored matched items per stage/dimension and retain refusal denominators."""
    rows = []
    seed_means = [resolved_seed_means(p) for p in (first, second)]
    triggers = [sum(pair[i] in p['stages']['adjudicator'] for pair in pairs)
                for i, p in enumerate((first, second))]
    for stage in ('primary', 'secondary', 'resolved'):
        old, new = first['stages'][stage], second['stages'][stage]
        joint = [(a, b) for a, b in pairs if not refused(old[a]) and not refused(new[b])]
        for score in SCORES:
            a, b = [[p[u][score] for u in ids] for p, ids in
                    ((old, [x for x, _ in joint]), (new, [y for _, y in joint]))]
            differences = [y - x for x, y in zip(a, b, strict=True)]
            row = {'dimension': score, 'stage': stage, 'matched_count': len(pairs),
                'jointly_scored_count': len(joint), 'first_session_mean': mean(a) if a else None,
                'second_session_mean': mean(b) if b else None,
                'mean_signed_difference': mean(differences) if differences else None,
                'mean_absolute_difference': mean(map(abs, differences)) if differences else None,
                'identical_share': mean(d == 0 for d in differences) if differences else None,
                'first_session_adjudication_trigger_count': triggers[0],
                'second_session_adjudication_trigger_count': triggers[1],
                'first_session_refused_count': sum(refused(old[x]) for x, _ in pairs),
                'second_session_refused_count': sum(refused(new[y]) for _, y in pairs),
                'difference_direction': 'second grading session minus first grading session'}
            for session, stats in zip(('first_session', 'second_session'), seed_means, strict=True):
                for dimension in ('grammar', 'consistency'):
                    for field in ('mean', 'sd', *(f'seed_{s}' for s in SEEDS)):
                        row[f'{session}_resolved_{dimension}_{field}'] = stats[dimension][field]
            rows.append(row)
    return rows
