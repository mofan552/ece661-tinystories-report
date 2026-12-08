"""Aggregate already computed E2 metrics; never construct cross-seed neighbour sets."""

import math
from collections import defaultdict

import matplotlib.pyplot as plt
import numpy as np

from .inference import describe
from .io import checked, csv_rows, model_identity, read_json, sha256
from .overlap_keys import condition_overlap
from .plots import COLORS, pending, save

GROUPS = ('train_cleaned', 'val', 'train_original_v1')


def load_overlap(root, pools, provenance):
    """Read checksum-bound completed metric tables only; return run summaries, histograms, statuses."""
    summaries, histograms, statuses = [], [], []
    for pool in pools:
        found = 0
        for model in pool['models']:
            for sample in GROUPS:
                for decoding in ('greedy', 'temp1'):
                    directory = root / pool['path'] / model / f'{sample}_{decoding}'
                    manifest = directory / 'manifest.json'
                    if not manifest.is_file():
                        continue
                    metadata = read_json(manifest)
                    csv_path = directory / 'metrics.csv'
                    entry = {'path': str(csv_path.relative_to(root)), 'kind': 'csv',
                             'sha256': metadata['file']['sha256'],
                             'expected_count': sum(metadata['rows_by_metric'].values())}
                    path = checked(root, entry, provenance)
                    provenance.append({'path': str(manifest.relative_to(root)), 'sha256': sha256(manifest),
                                       'count': 1, 'expected_count': 1, 'status': 'complete'})
                    if path:
                        a, b = summarize_metrics(csv_rows(path), model, sample, decoding)
                        summaries.extend(a)
                        histograms.extend(b)
                        found += 1
        statuses.append({'source': 'overlap_' + pool['cohort'], 'count': found,
                         'expected_count': len(pool['models']) * 6,
                         'status': 'complete' if found == len(pool['models']) * 6 else 'pending'})
    return summaries, histograms, statuses


def summarize_metrics(rows, model, sample, decoding):
    """Reduce each run separately, retaining forms, baselines, corpus, empty/undefined policies."""
    groups = defaultdict(list)
    for row in rows:
        key = tuple(row[k] for k in ('figure', 'form', 'k', 'corpus', 'role'))
        groups[key].append(row)
    summaries, histograms = [], []
    condition, seed, family = model_identity(model)
    for (figure, form, k, corpus, role), group in groups.items():
        eligible = [r for r in group if not r.get('exclusion')]
        valid = [r for r in eligible if r['value'] and math.isfinite(float(r['value']))]
        weight = sum(float(r['weight']) for r in valid)
        total_weight = sum(float(r['weight']) for r in eligible)
        total = sum(float(r['value']) * float(r['weight']) for r in valid)
        base = {'model': model, 'condition': condition, 'seed': seed, 'family': family,
                'sample_set': sample, 'decoding': decoding, 'figure': int(figure), 'form': form,
                'k': int(k), 'corpus': corpus, 'role': role,
                'metric': f'E2/{sample}/{decoding}/{figure}/{form}/{k}/{corpus}/{role}'}
        summaries.append(base | {'value': total / weight if weight else None,
                          'mean_zero_filled': total / total_weight if total_weight else None,
                          'undefined_count': sum(int(r.get('undefined', 0)) for r in eligible),
                          'excluded_items': len({r['item_id'] for r in group if r.get('exclusion')}),
                          'genuine_empty_items': len({r['item_id'] for r in eligible
                                                       if int(r.get('genuine_empty_generation', 0))}),
                          'eligible_items': len({r['item_id'] for r in eligible})})
        edges = np.linspace(-10, 0, 31) if figure == '16' else np.linspace(0, 1, 21)
        counts, _ = np.histogram([float(r['value']) for r in valid], bins=edges,
                                 weights=[float(r['weight']) for r in valid])
        histograms.extend(base | {'bin_left': float(lo), 'bin_right': float(hi),
                                  'density': float(count / weight) if weight else None}
                          for lo, hi, count in zip(edges[:-1], edges[1:], counts, strict=True))
    return summaries, histograms


def plot_overlap(directory, histograms):
    """Render Figs14–17 panels split by corpus/form/decoding/sample; average run histograms only."""
    histograms = [condition_overlap(row) for row in histograms]
    for figure in range(14, 18):
        data = [r for r in histograms if r['figure'] == figure]
        if not data:
            pending(directory / f'fig{figure}', f'Fig {figure} reconstruction', 'overlap outputs missing')
            continue
        panels = defaultdict(list)
        for row in data:
            key = tuple(row[k] for k in ('sample_set', 'decoding', 'form', 'k', 'corpus'))
            panels[key].append(row)
        for key, rows in panels.items():
            fig, ax = plt.subplots(figsize=(10, 5))
            groups = defaultdict(dict)
            for row in rows:
                groups[row['condition'], row['role'], row['bin_left']][row['seed']] = row['density']
            plotted = []
            for (condition, role, left), values in sorted(groups.items()):
                v = [x for x in values.values() if x is not None]
                if not v:
                    continue
                stats = (describe(values) if None not in values else
                         {'n': 1, 'mean': v[0], 'sd': None})
                issues = sorted({r['corpus_warning'] for r in rows if r.get('corpus_warning')
                                 and (r['condition'], r['role']) == (condition, role)})
                plotted.append({'condition': condition, 'role': role, 'bin_left': left, **stats,
                                **({'corpus_warning': '; '.join(issues)} if issues else {})})
            for condition, role in sorted({(r['condition'], r['role']) for r in plotted}):
                group = [r for r in plotted if r['condition'] == condition and r['role'] == role]
                x, y = [r['bin_left'] for r in group], [r['mean'] for r in group]
                sd = np.array([r['sd'] or 0 for r in group])
                ax.fill_between(x, np.array(y) - sd, np.array(y) + sd, alpha=.1,
                                color=COLORS.get(condition))
                ax.plot(x, y, label=f'{condition}/{role} n={min(r["n"] for r in group)}; SD band',
                        color=COLORS.get(condition), linestyle='--' if role == 'original' else '-')
            ax.set(xlabel='log10 corpus occurrence frequency' if figure == 16 else 'ROUGE overlap (fraction)',
                   ylabel='Within-run occurrence fraction' if figure == 16 else 'Within-run story fraction',
                   title=f'Fig {figure}: ' + ', '.join(map(str, key)))
            ax.legend(fontsize=6, ncol=2)
            save(fig, directory / (f'fig{figure}_' + '_'.join(map(str, key))), plotted)
