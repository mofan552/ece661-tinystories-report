"""Load training/E3 tables and construct the amended inference families."""

import math
from collections import defaultdict

from .inference import describe, holm, paired
from .io import checked, csv_rows, json_rows, model_identity, read_json
from .overlap_keys import condition_overlap

ARCHES = ('ref', 'deep_narrow', 'shallow_wide')
CONDITIONS = ARCHES + tuple(a + '-topk' for a in ARCHES) + ('ref-rand',)


def metric_name(story='all', target='all', length='all'):
    """Return an unambiguous E3 cell identifier, distinct from packed validation loss."""
    return f'e3/{story}/{target}/{length}'


def loss_row(model, metric, value, **extra):
    """Attach training-run identity to one loss metric; return a tidy record."""
    condition, seed, family = model_identity(model)
    return {'model': model, 'condition': condition, 'seed': seed, 'family': family,
            'metric': metric, 'value': value, 'units': 'nats/token', **extra}


def load_losses(root, spec, provenance):
    """Load validated pulled finals, curves and E3 cells; return rows, curves and metadata."""
    rows, curves, metadata = [], [], []
    path = checked(root, spec['training_final'], provenance)
    if path:
        for row in csv_rows(path):
            for name in ('val_loss', 'dev_loss'):
                rows.append(loss_row(row['run_id'], 'packed_' + name, float(row[name]),
                                     tokens=int(row['tokens'])))
    for entry in spec['curves']:
        path = checked(root, entry, provenance)
        if path:
            # Resume logs can repeat a token position; retain the last recorded measurement.
            latest = {r['tokens']: r for r in json_rows(path) if 'dev_loss' in r}
            curves.extend(loss_row(entry['model'], 'packed_dev_loss', r['dev_loss'],
                                   tokens=r['tokens']) for r in latest.values())
    for entry in spec['e3']:
        path = checked(root, entry, provenance)
        if path:
            rows.extend(loss_row(entry['model'], metric_name(r['story_group'], r['target_group'],
                                   r['length_tercile']), float(r['mean_nll']) if r['mean_nll'] else None,
                                   target_count=int(r['target_count']), story_count=int(r['story_count']),
                                   status='complete' if r['mean_nll'] else 'undefined: empty stratum')
                        for r in csv_rows(path))
        else:
            rows.append(loss_row(entry['model'], metric_name(), None, status='pending'))
    for entry in spec['e3_metadata']:
        path = checked(root, entry, provenance)
        if path:
            metadata.append({'model': entry['model'], **read_json(path)})
    return rows, curves, metadata


def seed_maps(rows):
    """Index valid per-run values by metric/condition/seed, rejecting duplicate measurements."""
    maps = defaultdict(dict)
    for row in rows:
        row = condition_overlap(row)
        if row['seed'] is None or row['value'] is None:
            continue
        key = row['metric'], row['condition']
        if row['seed'] in maps[key]:
            raise ValueError(f'Duplicate metric and training seed: {key}, {row["seed"]}')
        maps[key][row['seed']] = float(row['value'])
    return maps


def condition_summaries(rows):
    """Return all five seed values, mean/SD and n for each condition/metric."""
    rows = [condition_overlap(row) for row in rows]
    issues = defaultdict(set)
    for row in rows:
        if row.get('corpus_warning'):
            issues[row['metric'], row['condition']].add(row['corpus_warning'])
    return [{'metric': m, 'condition': c, **describe(v),
             **({'corpus_warning': '; '.join(sorted(issues[m, c]))} if (m, c) in issues else {})}
            for (m, c), v in sorted(seed_maps(rows).items())]


def contrast_row(maps, metric, left, right, family='', label='exploratory'):
    """Build one seed-level contrast including honest pending status and all differences."""
    result = paired(maps.get((metric, left), {}), maps.get((metric, right), {}))
    if not metric.startswith(('e3/', 'packed_')):
        result.update(practical='not a loss metric', threshold_nats=None,
                      point_estimate_class=None)
    return {'metric': metric, 'contrast': f'{left} - {right}', 'left': left, 'right': right,
            'family': family, 'analysis': label, **result}


def confirmatory(maps):
    """Return four P006 and two P007 tests with frozen family sizes despite pending outcomes."""
    rows = [contrast_row(maps, m, c, 'ref', 'P006', 'confirmatory; specified after outcomes seen')
            for c in ARCHES[1:] for m in ('packed_val_loss', metric_name())]
    rows += [contrast_row(maps, metric_name(s), 'ref-topk', 'ref-rand', 'P007',
                           'confirmatory; specified after outcomes seen')
             for s in ('common_only', 'rare_containing')]
    for family, size in (('P006', 4), ('P007', 2)):
        group = [r for r in rows if r['family'] == family]
        adjusted = holm({str(i): r['p'] for i, r in enumerate(group)}, size)
        for i, row in enumerate(group):
            row.update(family_size=size, alpha=.05, p_holm=adjusted[str(i)],
                       reject_holm=(adjusted[str(i)] < .05 if row['p'] is not None else None))
    return rows


def exploratory(maps):
    """Return E3 decompositions, halving/repetition control and within-seed interaction."""
    metrics = sorted({m for m, _ in maps if m.startswith('e3/')})
    pairs = [(a + '-topk', a) for a in ARCHES] + [('ref-rand', 'ref'), ('ref-topk', 'ref-rand')]
    rows = [contrast_row(maps, m, a, b) for a, b in pairs for m in metrics
            if not (a == 'ref-topk' and b == 'ref-rand'
                    and m in (metric_name('common_only'), metric_name('rare_containing')))]
    common = contrast_row(maps, metric_name('common_only'), 'ref-topk', 'ref-rand')
    rare = contrast_row(maps, metric_name('rare_containing'), 'ref-topk', 'ref-rand')
    values = [{s: r[f'seed_{s}'] for s in range(661, 666) if r[f'seed_{s}'] is not None}
              for r in (common, rare)]
    rows.append({'metric': 'e3/story_interaction', 'contrast':
                 '(topk - rand)_common_only - (topk - rand)_rare_containing',
                 'left': 'ref-topk', 'right': 'ref-rand', 'analysis': 'exploratory',
                 'family': '', **paired(*values)})
    return rows


def build_contrasts(rows):
    """Build amended loss contrasts; return confirmatory plus exploratory tables."""
    maps = seed_maps(rows)
    return confirmatory(maps) + exploratory(maps)


def curve_summary(curves, conditions):
    """Aggregate identical token positions across seeds; return mean/SD with actual n."""
    grouped = defaultdict(dict)
    for row in curves:
        if row['condition'] in conditions:
            grouped[(row['condition'], row['tokens'])][row['seed']] = row['value']
    return [{'condition': c, 'tokens': t, **describe(v)} for (c, t), v in sorted(grouped.items())
            if t > 0 and all(math.isfinite(x) for x in v.values())]
