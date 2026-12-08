#!/usr/bin/env python3
"""Render frozen aggregate CSVs; no fitting, inference, raw data or model calls.

Run from any directory. Outputs include report displays and the derived consistency-share CSV. Existing render
outputs are deterministically replaced; canonical evidence is read-only.
"""
import csv
import hashlib
import json
import os
import re
import runpy
import tempfile
from pathlib import Path

os.environ.setdefault('MPLCONFIGDIR', str(Path(tempfile.gettempdir()) / 'p008_matplotlib'))
import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import yaml
from matplotlib.colors import PowerNorm

ROOT = Path(__file__).resolve().parents[3]
PROMPT_DISPLAY = runpy.run_path(str(ROOT / 'code/scratch/build_prompt_completion_fixture.py'))
EVALUATION_TABLES = runpy.run_path(str(ROOT / 'code/scratch/report_evaluation_tables.py'))
BACKBONE = runpy.run_path(str(ROOT / 'code/scratch/report_backbone_displays.py'))
COHORT = runpy.run_path(str(ROOT / 'code/scratch/report_cohort_displays.py'))
OUT = Path(__file__).resolve().parent
TABLES = OUT.parent / 'tables'
P5 = 'key-results/p005_reproduction'
P6 = 'key-results/p006_architecture'
P7 = 'key-results/p007_vocab_filtering'
P9 = 'key-results/p009_diagnostics'
P10 = 'key-results/p010_report_support/training_cost/outputs'
P11 = 'key-results/p011_retention_curve'
ALIGN = 'verify/P009/scoring_alignment'
MATCH = 'verify/P010/matched_length'
BLUE, ORANGE, GREEN, PURPLE = ('#0072B2', '#D55E00', '#009E73', '#CC79A7')
CONDITIONS = ['ref', 'deep_narrow', 'shallow_wide', 'ref-topk', 'deep_narrow-topk', 'shallow_wide-topk', 'ref-rand']
RELEASED = ['released_1m', 'released_3m', 'released_8m', 'released_28m', 'released_33m', 'released_1layer_21m', 'released_2layers_33m']
LABELS = dict(zip(RELEASED, ['1M', '3M', '8M', '28M', '33M / 4L', '21M / 1L', '33M / 2L']))
LABELS.update({'ref': 'Ref', 'deep_narrow': 'Deep-narrow', 'shallow_wide': 'Shallow-wide', 'ref-topk': 'Ref top-k', 'deep_narrow-topk': 'Deep-narrow top-k', 'shallow_wide-topk': 'Shallow-wide top-k', 'ref-rand': 'Ref random', 'gpt2_xl': 'GPT2-XL'})
TABLE_LABELS = dict(LABELS)
for condition, shape in [('deep_narrow', r'$14\times224$'), ('shallow_wide', r'$4\times304$')]:
    TABLE_LABELS[condition] = shape
    TABLE_LABELS[condition + '-topk'] = shape + ' top-k'
DATA = {'sources': {}, 'figures': {}, 'arithmetic': {}, 'style': {'font_pt': 9, 'palette': [BLUE, ORANGE, GREEN, PURPLE]}}
LEDGER = []
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 9, 'axes.labelsize': 9, 'xtick.labelsize': 8, 'ytick.labelsize': 8, 'legend.fontsize': 8, 'pdf.fonttype': 42, 'ps.fonttype': 42, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.linewidth': 0.6})

def read(path):
    """Load CSV rows with source-line identities; return a list of mappings."""
    p = ROOT / path
    DATA['sources'][path] = hashlib.sha256(p.read_bytes()).hexdigest()
    with p.open(newline='') as stream:
        return [dict(row, _source=path, _line=i) for i, row in enumerate(csv.DictReader(stream), 2)]

def one(rows, **criteria):
    """Return exactly one row matching named columns, raising on drift."""
    found = [r for r in rows if all((str(r[k]) == str(v) for k, v in criteria.items()))]
    if len(found) != 1:
        raise ValueError(f'Expected one row: {criteria}; found {len(found)}')
    return found[0]

def value(row, col='mean'):
    """Return a floating CSV cell; reject missing values naturally."""
    return float(row[col])

def record(name, rows, extra=None):
    """Bind displayed data and derived values to a named output in numbers.json."""
    DATA['figures'][name] = {'rows': rows, 'derived_or_axes': extra or {}}
    grouped = {}
    for row in rows:
        if '_source' in row and '_line' in row:
            grouped.setdefault(row['_source'], []).append(row['_line'])
    locations = '; '.join((f'{p} lines {min(v)}--{max(v)}; exact selected line per row in figures/numbers.json' for p, v in grouped.items()))
    fields = sorted({r['_source'] + ': ' + r['_field'] for r in rows if '_field' in r})
    if fields:
        locations += '; '.join(fields)
    if extra and 'displayed_rows' in extra:
        for i, cells in enumerate(extra['displayed_rows'], 1):
            LEDGER.append((f'{name}, row {i}', '; '.join(map(str, cells)), locations))
    else:
        LEDGER.append((name, 'All unrounded plotted values: figures/numbers.json figures.' + name + '.rows', locations))
        if extra and 'axes' in extra:
            for i, axis in enumerate(extra['axes'], 1):
                LEDGER.append((f'{name}, axis {i}', json.dumps(axis), 'Presentation coordinates in make_figures.py; not empirical estimates'))

def save(fig, name, rows, extra=None):
    """Save an all-vector PDF with tight bounds and log all plotted data."""
    # Matplotlib otherwise rasterizes long colorbar gradients automatically.
    for axis in fig.axes:
        for collection in axis.collections:
            collection.set_rasterized(False)
    fig.savefig(OUT / (name + '.pdf'), bbox_inches='tight',
                pad_inches=0.02 if name == 'fig1_filtering' else 0.04,
                metadata={'Creator': 'matplotlib', 'CreationDate': None})
    plt.close(fig)
    axes_data = [{'xlim': [float(x) for x in ax.get_xlim()], 'ylim': [float(x) for x in ax.get_ylim()], 'xticks': [float(x) for x in ax.get_xticks()], 'yticks': [float(x) for x in ax.get_yticks()], 'xtick_labels': [t.get_text() for t in ax.get_xticklabels()], 'ytick_labels': [t.get_text() for t in ax.get_yticklabels()], 'xlabel': ax.get_xlabel(), 'ylabel': ax.get_ylabel()} for ax in fig.axes]
    record(name, rows, dict(extra or {}, axes=axes_data))

def seed_points(ax, row, y, color):
    """Overlay the five recorded paired differences as hollow, vertically offset dots."""
    xs = [value(row, f'seed_{s}') for s in range(661, 666)]
    ax.scatter(xs, y + np.linspace(-0.13, 0.13, 5), s=11, facecolors='none',
               edgecolors=color, linewidths=0.65, zorder=2)


def forest(ax, rows, labels, color=BLUE, band=True):
    """Draw paired estimates and stored intervals; return no statistics."""
    if band:
        ax.axvspan(-0.03, 0.03, color=GREEN, alpha=0.1, zorder=0)
        for x in [-0.03, 0.03]:
            ax.axvline(x, color=GREEN, lw=0.65, ls='--')
    ax.axvline(0, color='.35', lw=0.7)
    colors = color if isinstance(color, (list, tuple)) else [color] * len(rows)
    for i, (r, row_color) in enumerate(zip(rows, colors, strict=True)):
        m, lo, hi = [value(r, k) for k in ['mean', 'ci95_low', 'ci95_high']]
        seed_points(ax, r, i, row_color)
        ax.errorbar(m, i, xerr=[[m - lo], [hi - m]], fmt='o', color=row_color, capsize=3, ms=4, zorder=3)
    ax.set_yticks(range(len(rows)), labels)
    ax.set_ylim(len(rows) - 0.5, -0.5)
    ax.grid(axis='x', alpha=0.16)

def label_bar_counts(ax, positions, heights):
    """Place count labels above their bars with fixed headroom; return the labels."""
    return [ax.text(x, h + 0.45, str(h), ha='center', va='bottom', fontsize=8)
            for x, h in zip(positions, heights, strict=True)]


def retention_metadata():
    """Return saved cutoff metadata; bind JSON field paths and input digests."""
    path = P11 + '/summary.json'
    DATA['sources'][path] = hashlib.sha256((ROOT / path).read_bytes()).hexdigest()
    cutoffs = json.loads((ROOT / path).read_text())['cutoffs']
    for tag, cutoff in cutoffs.items():
        cutoff['_source'], cutoff['_field'] = path, 'cutoffs.' + tag
        if tag != 'r50':
            path = P11 + f'/data_evidence/filter_report_{tag}.json'
            DATA['sources'][path] = hashlib.sha256((ROOT / path).read_bytes()).hexdigest()
            report = json.loads((ROOT / path).read_text())
            for field in ['k', 'retained_fraction_raw', 'retained_fraction_cleaned', 'retained_tokens', 'splits']:
                assert cutoff[field] == report[field], (tag, field)
            cutoff['_source'], cutoff['_field'] = path, ''
    return cutoffs


def retention_curve(ax, rows, cutoffs):
    """Plot stored paired contrasts; return no estimates or inference."""
    tags = ['r50', 'r75', 'r90']
    xs = [int(tag[1:]) for tag in tags]
    margins = {value(row, 'threshold_nats') for row in rows}
    if len(margins) != 1:
        raise ValueError('Retention rows must share one practical margin')
    margin = margins.pop()
    ax.axhspan(-margin, margin, color=GREEN, alpha=.1, zorder=0)
    for y in [-margin, margin]:
        ax.axhline(y, color=GREEN, lw=.65, ls='--')
    ax.axhline(0, color='.35', lw=.7)
    for metric, label, color, marker, offset in [('overall', 'Overall', BLUE, 'o', 0),
            ('common_only', 'Common-only', ORANGE, 's', -1.2),
            ('rare_containing', 'Rare-containing', PURPLE, '^', 1.2)]:
        selected = [one(rows, tag=tag, metric=metric) for tag in tags]
        means = [value(r) for r in selected]
        errors = [[value(r) - value(r, 'ci95_low') for r in selected],
                  [value(r, 'ci95_high') - value(r) for r in selected]]
        shifted = np.asarray(xs) + offset
        ax.errorbar(shifted, means, yerr=errors, fmt=marker + '-', color=color,
                    lw=.7, capsize=2, ms=3.5, label=label, zorder=3)
        for x, row in zip(shifted, selected, strict=True):
            ax.scatter(x + np.linspace(-.45, .45, 5),
                       [value(row, f'seed_{s}') for s in range(661, 666)],
                       marker=marker, s=10, facecolors='none', edgecolors=color,
                       linewidths=.55, zorder=2)
    ax.set_xticks(xs, [f'{x}%\nK={cutoffs[tag]["k"]:,}' for x, tag in zip(xs, tags)])
    ax.set_xlim(46, 94)
    ax.set_ylim(-.045, .275)
    ax.set_yticks([0, .1, .2])
    ax.tick_params(labelsize=8)
    ax.set_xlabel('Share of raw stories kept', fontsize=8, labelpad=2)
    ax.set_ylabel('Δ NLL\n(nats/token)', fontsize=8, labelpad=2)
    ax.set_title('Three cutoffs', loc='left', fontsize=8, weight='bold', pad=4)
    ax.legend(frameon=False, fontsize=8, loc='upper right', bbox_to_anchor=(1.0, 1.16), handlelength=1.0,
              handletextpad=.3, borderaxespad=.1, labelspacing=.2)
    # Nudge the two close cutoff labels apart (75% shifted left) so 'K=8,222' and 'K=12,087' do not touch.
    for label, shift in zip(ax.get_xticklabels()[1:], [-6 / 72, 0]):
        label.set_transform(label.get_transform()
                            + matplotlib.transforms.ScaledTranslation(shift, 0, ax.figure.dpi_scale_trans))


def main_figures():
    """Render the three main-text figures from canonical estimates."""
    c7, c6 = (read(P7 + '/contrasts.csv'), read(P6 + '/contrasts.csv'))
    metrics = ['e3/common_only/all/all', 'e3/rare_containing/all/all', 'e3/all/all/all']
    rows = [one(c7, left='ref-topk', right='ref-rand', metric=m) for m in metrics]
    rows += [one(c7, left='ref-rand', right='ref', metric=metrics[-1])]
    for row, expected in zip(rows, [-0.008, 0.248, 0.127, 0.009]):
        assert round(value(row), 3) == expected, (row, expected)
    assert round(value(one(c6, left='deep_narrow', metric='packed_val_loss')), 3) == -0.012
    assert round(value(one(c6, left='shallow_wide', metric=metrics[-1])), 3) == 0.041
    assert round(value(rows[0]), 6) == -0.007662
    assert round(value(one(c6, left='shallow_wide', metric=metrics[-1])), 6) == 0.041340
    for path, tokens in [(P7 + '/summary.md', ['0.247939', '0.126525']),
                         (P6 + '/summary.md', ['-0.012252'])]:
        text = (ROOT / path).read_text()
        assert all((token in text for token in tokens)), path
    fig = plt.figure(figsize=(5.45, 1.35))
    ax = fig.add_axes([.22, .34, .30, .515])
    forest(ax, rows, ['Common-only (47.5%)', 'Rare-containing (52.5%)', 'Overall', 'Random − full (overall)'],
           color=[ORANGE, PURPLE, BLUE, '0.3'])
    ax.axhline(2.5, color='.6', lw=0.6, ls=':')
    ax.set_xlim(-0.045, 0.34)
    ax.set_title('50% retained (K=5,598)', loc='left', pad=4, fontsize=8, weight='bold')
    ax.set_xlabel('Δ validation NLL (nats/token)', fontsize=8, labelpad=2)
    ax.set_xticks([0, .15, .3])
    ax.tick_params(labelsize=8)
    for i, r in enumerate(rows):
        right = max(value(r, 'ci95_high'), *[value(r, f'seed_{s}') for s in range(661, 666)])
        ax.annotate(f'{value(r):+.3f}'.replace('-', '−'), (max(right, 0.035), i), xytext=(4, 0),
                    textcoords='offset points', va='center', fontsize=8)
    curve = read(P11 + '/contrasts.csv')
    cutoffs = retention_metadata()
    retention_curve(fig.add_axes([.665, .34, .322, .515]), curve, cutoffs)
    save(fig, 'fig1_filtering', rows + curve, {'margin': [-0.03, 0.03],
         'story_target_weights': [2194114 / 4619045, 2424931 / 4619045],
         'cutoff_ticks': {tag: {k: c[k] for k in ['k', '_source', '_field']} for tag, c in cutoffs.items()},
         'series_x_offsets_percent': {'overall': 0, 'common_only': -1.2, 'rare_containing': 1.2},
         'seed_x_offsets_percent': np.linspace(-.45, .45, 5).tolist()})
    arch = [one(c6, left=c, metric=metrics[-1]) for c in ['deep_narrow', 'shallow_wide']]
    backbone = BACKBONE['load'](read, ROOT, DATA)
    dims = ['grammar', 'creativity', 'consistency', 'plot_coherence']
    quality = [one(c6, left=c, metric='c9/all/all/' + d)
               for c in ['deep_narrow', 'shallow_wide'] for d in dims]
    fig = plt.figure(figsize=(5.45, 1.80))
    axes = [fig.add_axes([.09, .26, .39, .61]), fig.add_axes([.70, .26, .29, .61])]
    extra = BACKBONE['architecture_panel'](axes[0], backbone, seed_points, BLUE, GREEN, shallow=ORANGE)
    axes[0].tick_params(labelsize=8)
    for label in axes[0].texts:
        label.set_fontsize(8)
    axes[0].text(.105, -.95, 'time', fontsize=8, va='center', ha='right')
    extra['loss_rows'] = backbone['contrasts']
    record('fig2_followup', backbone['contrasts'][2:], extra)
    ax = axes[1]
    ax.axvline(0, color='.35', lw=0.7)
    for j, (label, col, marker) in enumerate([('14×224', BLUE, 'o'), ('4×304', ORANGE, 's')]):
        for i, row in enumerate(quality[j * 4:(j + 1) * 4]):
            y = i + (j - 0.5) * 0.38
            m, lo, hi = [value(row, k) for k in ['mean', 'ci95_low', 'ci95_high']]
            seed_points(ax, row, y, col)
            ax.errorbar(m, y, xerr=[[m - lo], [hi - m]], fmt=marker, color=col,
                        capsize=2.5, ms=4, zorder=3, label=label if i == 0 else None)
    ax.set_yticks(range(4), ['Grammar', 'Creativity', 'Consistency', 'Plot'])
    ax.set_ylim(3.55, -0.55)
    ax.grid(axis='x', alpha=0.16)
    ax.set_xlabel('Δ story-quality scores\n(score points)')
    ax.set_xlim(-0.40, 0.26)
    ax.set_xticks([-0.2, 0, 0.2])
    ax.legend(frameon=False, loc='lower center', bbox_to_anchor=(0.5, 1.05), fontsize=8, ncol=2, borderaxespad=0, columnspacing=1.0)
    save(fig, 'fig2_architecture', arch + quality, extra)
    four = read(MATCH + '/column_success_4way.csv')
    cols = ['1M 8 layers', '2.5M 8 layers', '8.3M 8 layers', '28M 8 layers',
            '33M 4 layers', '21M 1 layer', '33M 2 layers', 'GPT2-XL (1.5B)']
    rows = [one(four, figure='all', column=c) for c in cols]
    keys = ['a_paper_printed', 'b_ours_printed', 'c_ours_truncated', 'd_ours_full']
    assert [int(rows[4][k + '_success']) for k in keys] == [24, 22, 14, 6]
    assert [int(rows[7][k + '_success']) for k in keys] == [7, 9, 8, 1]
    assert sum(int(row['d_ours_full_success']) for row in rows) == 26
    assert sum(int(row['c_ours_truncated_success']) for row in rows) == 54
    fig, ax = plt.subplots(figsize=(5.45, 1.9), layout='constrained')
    for j, (key, label, color) in enumerate(zip(keys, ['Authors / printed', 'Our judges / printed', 'Our judges / cut to printed length', 'Our judges / full greedy'], [BLUE, GREEN, PURPLE, ORANGE])):
        x = np.arange(len(cols)) + (j - 1.5) * 0.24
        heights = [int(r[key + '_success']) for r in rows]
        ax.bar(x, heights, width=0.22, label=label, color=color,
               hatch=['', '///', 'xxx', '...'][j], edgecolor='.2', linewidth=0.35)
        label_bar_counts(ax, x, heights)
    ax.set_xticks(range(len(cols)), ['1M\n8L', '2.5M / 3M\n8L', '8.3M / 8M\n8L', '28M\n8L', '33M\n4L', '21M\n1L', '33M\n2L', 'GPT2-XL\n1.5B'], fontsize=8)
    ax.set_ylabel('Successful prompts (of 24)')
    ax.set_ylim(0, 27)
    ax.set_yticks([0, 6, 12, 18, 24])
    handles, labels = ax.get_legend_handles_labels()
    order = [0, 2, 1, 3]  # Matplotlib fills legend columns first.
    ax.legend([handles[i] for i in order], [labels[i] for i in order],
              ncol=2, frameon=False, loc='lower left', bbox_to_anchor=(0, 1.02), fontsize=8)
    save(fig, 'fig3_fourway', rows, {'denominator': 24, 'full_model_token_cap': 64})

def loss_curves():
    """Render stored means and seed SDs for all seven conditions."""
    rows = read(P7 + '/dev_loss_curves.csv')
    fig, axes = plt.subplots(1, 2, figsize=(5.45, 2.65), layout='constrained')
    colors = [BLUE, GREEN, ORANGE, BLUE, GREEN, ORANGE, PURPLE]
    for cond, col in zip(CONDITIONS, colors):
        rr = sorted([r for r in rows if r['condition'] == cond], key=lambda r: int(r['tokens']))
        x = np.array([int(r['tokens']) / 1000000000.0 for r in rr])
        y = np.array([value(r) for r in rr])
        s = np.array([value(r, 'sd') for r in rr])
        for ax in axes:
            ax.plot(x, y, label=LABELS[cond], color=col, ls='--' if 'topk' in cond else '-', lw=1)
            ax.fill_between(x, y - s, y + s, color=col, alpha=0.08)
    axes[0].set_ylim(1.5, 11)
    axes[1].set_ylim(1.55, 2.3)
    axes[1].set_xlim(0.2, 1.01)
    for ax in axes:
        ax.set_xlabel('Training tokens (billions)')
        ax.set_ylabel('Packed dev NLL')
    axes[0].legend(frameon=False, fontsize=7.5)
    save(fig, 'supp_loss_curves', rows, {'bands': 'across-seed SD', 'tokens_scale': 1000000000.0})

def distributions(figure, k, corpus, form):
    """Plot finished histogram masses as vector heatmaps for four protocols."""
    fig, axes = plt.subplots(2, 2, figsize=(5.45, 7.25), layout='constrained')
    used = []
    order = RELEASED + CONDITIONS + ['reference']
    for ax, (track, dec) in zip(axes.flat, [(t, d) for t in ['train_original_v1', 'val'] for d in ['greedy', 'temp1']]):
        filename = f'fig{figure}_{track}_{dec}_{form}_{k}_{corpus}.csv'
        rows = read(P5 + '/' + filename)
        used.extend(rows)
        bins = sorted({float(r['bin_left']) for r in rows})
        matrix = []
        for cond in order:
            rr = [r for r in rows if r['condition'] == cond and r['role'] == 'generation']
            if cond == 'reference':
                rr = [r for r in rows if r['condition'] == 'released_33m' and r['role'] == 'original']
            assert len(rr) == len(bins), (filename, cond, len(rr), len(bins))
            matrix.append([value(one(rr, bin_left=str(b)), 'mean') for b in bins])
        image = ax.pcolormesh(np.arange(len(bins) + 1), np.arange(len(order) + 1), matrix, cmap='cividis', norm=PowerNorm(gamma=0.5, vmin=0, vmax=1), shading='flat', rasterized=False)
        ax.set_yticks(np.arange(len(order)) + 0.5, [LABELS.get(c, 'Reference endings') for c in order], fontsize=8)
        ax.invert_yaxis()
        ticks = list(range(0, len(bins), max(1, len(bins) // 5)))
        ax.set_xticks(np.array(ticks) + 0.5, [f'{bins[i]:g}' for i in ticks], fontsize=7)
        ax.set_xlabel(('Train' if track == 'train_original_v1' else 'Validation') + ' / ' + ('greedy' if dec == 'greedy' else 'temperature 1') + '\nBin left edge')
    fig.colorbar(image, ax=axes, shrink=0.4, label='Probability mass', ticks=[0, 0.05, 0.1, 0.25, 0.5, 1])
    save(fig, f'supp_overlap_{figure}_k{k}', used, {'model_order': order, 'panels': ['train/greedy', 'train/temp1', 'val/greedy', 'val/temp1'], 'colour_range': [0, 1], 'colour_gamma': 0.5})

def tex(text):
    """Escape plain text for generated table cells."""
    return str(text).replace('\\', '\\textbackslash{}').replace('_', '\\_').replace('%', '\\%').replace('&', '\\&').replace('#', '\\#')

def table(name, caption, headers, rows, spec=None, source_rows=None, *, midrules_before=()):
    """Write a wrapping longtable and register the exact displayed cells."""
    spec = spec or 'l' + 'r' * (len(headers) - 1)
    head = ' & '.join(headers) + ' \\\\'
    padding = '3'
    content = ['{\\small', '\\setlength{\\tabcolsep}{' + padding + 'pt}', '\\begin{longtable}{' + spec + '}', '\\caption{' + caption + '}\\\\', '\\toprule', head, '\\midrule\\endfirsthead', '\\toprule', head, '\\midrule\\endhead', '\\bottomrule\\endfoot']
    for index, row in enumerate(rows):
        if index in midrules_before:
            content.append(r'\midrule')
        content.append(' & '.join(map(str, row)) + r' \\')
    content += ['\\end{longtable}', '}']
    if name.endswith('_differences') or name in {'absent_estimators', 'slurm_jobs', 'cohort_absent'}:
        content = ['\\begin{landscape}'] + content + ['\\end{landscape}']
    (TABLES / (name + '.tex')).write_text('\n'.join(content) + '\n')
    record('table_' + name, source_rows or [], {'displayed_headers': headers, 'displayed_rows': rows})

def shortmetric(metric):
    """Return a compact, defined endpoint label for a table."""
    return tex(metric.replace('e3/', '').replace('c9/all/all/', 'C9: ').replace('e1/', 'E1: ').replace('/success_rate', '').replace('context_tracking', 'context').replace('rare_containing', 'rare stories').replace('common_only', 'common stories').replace('rare_observed', 'rare targets').replace('unseen_in_train', 'unseen').replace('packed_val_loss', 'packed val'))

def contrast_tables():
    """Export every complete paired difference, with all five seeds and intervals."""
    for prefix, base in [('architecture', P6), ('filtering', P7)]:
        rr = [r for r in read(base + '/contrasts.csv') if r['status'] == 'complete']
        data = []
        for r in rr:
            label = tex(r['contrast'].replace('deep_narrow', 'DN').replace('shallow_wide', 'SW').replace('ref-topk', 'T').replace('ref-rand', 'R').replace('ref', 'F')) + '\\newline ' + shortmetric(r['metric'])
            data.append([label] + [f"{value(r, 'seed_' + str(s)):z.6f}" for s in range(661, 666)] + [f'{value(r):z.6f}', f"[{value(r, 'ci95_low'):z.6f}, {value(r, 'ci95_high'):z.6f}]"])
        if prefix == 'architecture':
            glossary = r'F=reference full ($8\times256$)'
            family = 'Architecture Holm family (four tests)'
        else:
            glossary = 'T=reference top-k, R=reference random, F=reference full'
            family = 'Matched-filtering Holm family (two tests)'
        table(prefix + '_differences', f'All complete {prefix} contrasts. {glossary}; DN/SW=$14\\times224$/$4\\times304$. E3 labels are story group / target group / length group. Entries: nats/token for loss, score points for C9, success fractions for E1. All intervals are stored pointwise 95\\% paired-t CIs across five seeds. Paper-prompt E1 endpoints use the original PDF-prompt protocol (first grading session).', ['Contrast / endpoint'] + [str(s) for s in range(661, 666)] + ['Mean', '95\\% CI'], data, 'p{2.1in}rrrrrrp{1.45in}', rr)
        primary = [r for r in rr if r.get('family') in ['P006', 'P007']]
        table(prefix + '_tests', family + ' and pointwise equivalence results.', ['Contrast / endpoint', 'Raw $p$', 'Holm $p$', '90\\% CI', 'Classification'], [[tex(r['contrast']) + '\\newline ' + shortmetric(r['metric']), f"{value(r, 'p'):.5g}", f"{value(r, 'p_holm'):.5g}", f"[{value(r, 'ci90_low'):.6f}, {value(r, 'ci90_high'):.6f}]", tex(r['practical'])] for r in primary], 'p{1.6in}rrp{1.1in}p{1.1in}', primary)


def retention_label(row):
    """Return a cutoff or adjacent-step label plus the unchanged metric name."""
    label = row.get('tag', row['contrast']).replace('delta(r75) - delta(r50)', '75% - 50%').replace('delta(r90) - delta(r75)', '90% - 75%')
    if label.startswith('r'):
        label = label[1:] + '%'
    return tex(label) + r'\newline ' + tex(row['metric'].replace('_', '-'))


def retention_contrasts():
    """Copy stored seed differences, intervals, classifications and adjusted p-values."""
    for stem, filename in [('retention', 'contrasts'), ('retention_adjacent', 'adjacent')]:
        rows = read(P11 + '/' + filename + '.csv')
        seeds = [[retention_label(r)] + [f"{value(r, f'seed_{s}'):.6f}" for s in range(661, 666)]
                 + [f'{value(r):.6f}', f"[{value(r, 'ci95_low'):.6f}, {value(r, 'ci95_high'):.6f}]"] for r in rows]
        if filename == 'contrasts':
            difference = 'Differences are filtered minus matched random at each retention target.'
            interpretation = (r'Practical readings are copied verbatim; equivalence uses the pointwise 90\% CI inside $\pm0.03$. '
                              'Holm applies only to the two new overall contrasts; a dash means outside that family.')
        else:
            difference = 'Differences are filtered minus matched random; adjacent rows subtract the earlier cutoff effect from the later one.'
            interpretation = (r'Practical readings are copied verbatim from the stored CSV: \emph{practically equivalent} '
                              r'when the 90\% CI lies strictly inside $\pm0.03$, \emph{meaningful decrease} when the 95\% CI '
                              r'lies wholly below $-0.03$. '
                              'No adjacent contrast belongs to the two-test Holm family (all Holm $p$ entries are dashes).')
        table(stem + '_differences', f'Milder-cutoff follow-up: {filename}, seed panel. {difference} Nats/token; stored pointwise 95\\% paired-t CIs, five paired seeds.',
              ['Cutoff / metric'] + [str(s) for s in range(661, 666)] + ['Mean', '95\\% CI'],
              seeds, 'p{1.5in}rrrrrrp{1.45in}', rows)
        inference = [[retention_label(r), f'{value(r):.6f}']
                     + [f"[{value(r, f'ci{level}_low'):.6f},\\newline {value(r, f'ci{level}_high'):.6f}]" for level in [95, 90]]
                     + [tex(r['practical']), f"{value(r, 'p_holm'):.7g}" if r.get('p_holm') else '---'] for r in rows]
        table(stem + '_inference', f'Milder-cutoff follow-up: {filename}, inference panel. {interpretation}',
              ['Cutoff / metric', 'Mean', '95\\% CI', '90\\% CI', 'Practical reading', 'Holm $p$'],
              inference, 'p{.8in}rp{1.02in}p{1.02in}p{.85in}r', rows)
        for r in rows:
            columns = ['tag'] if 'tag' in r else ['contrast']
            columns += ['metric', 'n'] + [f'seed_{s}' for s in range(661, 666)]
            columns += ['mean', 'ci95_low', 'ci95_high', 'ci90_low', 'ci90_high', 'practical', 'threshold_nats']
            columns += ['p_holm'] if r.get('p_holm') else []
            LEDGER.append((stem + ' exact source cells', '; '.join(f'{k}={r[k]}' for k in columns),
                           f"{r['_source']} line {r['_line']}; columns " + ', '.join(columns)))


def retention_subsets():
    """Tabulate saved subset sizes and matching residuals, preserving small nonzero gaps."""
    cutoffs = retention_metadata()
    subset_rows, ranges, matches, source_rows = [], [], [], []
    for tag, c in cutoffs.items():
        label = tex(tag[1:] + '%')
        topkey = 'train_topk' + ('' if tag == 'r50' else '_' + tag)
        top = c['splits'][topkey]
        subset_rows.append([label, f"{c['k']:,}", f"{top['stories']:,}",
            f"{100*c['retained_fraction_raw']:.6f}\\%", f"{100*c['retained_fraction_cleaned']:.6f}\\%", f"{c['retained_tokens']:,}"])
        source = {'_source': c['_source'], '_field': c['_field'],
                  **{k: c[k] for k in ['k', 'retention_target', 'retained_fraction_raw', 'retained_fraction_cleaned', 'retained_tokens']}, 'splits': c['splits']}
        source_rows.append(source)
        controls = [s for k, s in c['splits'].items() if k.startswith('train_random')]
        assert len(controls) == 5
        token_counts = [s['tokens'] for s in controls]
        residuals = [s['residual']['relative_token_difference'] * 100 for s in controls]
        ranges.append([label, f'{min(token_counts):,}--{max(token_counts):,}',
                       f'{min(residuals):.6f}--{max(residuals):.6f}\\%',
                       '/'.join(f"{top['length_percentiles'][p]:g}" for p in ['p10', 'p50', 'p90'])])
        for s in controls:
            residual = s['residual']
            matches.append([label, s['seed'], f"{residual['tokens']:,}",
                f"{100*residual['relative_token_difference']:.6f}\\%",
                '/'.join(str(residual[k]) for k in ['stories', 'unique_families']),
                '/'.join(str(v) for v in residual['multiplicity_histogram'].values()),
                '/'.join(f"{residual['length_percentiles'][p]:g}" for p in ['p10', 'p50', 'p90'])])
        LEDGER.append((f'retention subset {tag}: exact fields and residuals', json.dumps({'subset': subset_rows[-1], 'control_range': ranges[-1], 'matching': matches[-5:]}),
            c['_source'] + ': ' + c['_field'] + '; fields k, retention_target, retained_fraction_raw, retained_fraction_cleaned, retained_tokens; '
            f'splits.{topkey}.stories/length_percentiles; splits.train_random*.seed/tokens/residual (tokens, relative_token_difference, stories, unique_families, multiplicity_histogram, length_percentiles); percentages = fraction * 100; ranges = min/max over five saved controls'))
    table('retention_subsets', 'Milder-cutoff subsets. Targets refer to raw stories; percentages show achieved retention. K follows the same minimal-cutoff rule.',
          ['Target', '$K$', 'Stories kept', 'Raw share', 'Cleaned share', 'Tokens kept'], subset_rows, source_rows=source_rows)
    table('retention_control_ranges', 'Matched-random token ranges over five seeds; relative residual is (random minus filtered)/filtered. Length quantiles describe filtered stories, in tokens.',
          ['Target', 'Random tokens', 'Relative token residual', 'Filtered p10/50/90'], ranges, source_rows=source_rows)
    table('retention_matching', 'Matching residuals: random minus filtered. S/F=story/family counts; multiplicity entries correspond to family sizes 1/2/3; length entries are p10/p50/p90 in tokens. Zeros are stored exact matches; the 90\\% seed-664 p10 residual is 0.1 token.',
          ['Target', 'Seed', 'Tokens', 'Relative tokens', 'S/F', 'Multiplicity', 'Length'], matches, source_rows=source_rows)


def retention_absolute():
    """Average only the five stored run summaries; copy the saved full-data reference."""
    rows = read(P11 + '/per_run.csv')
    columns = ['overall_nll', 'common_only_nll', 'rare_containing_nll']
    data, means = [], []
    for tag in ['r50', 'r75', 'r90']:
        for condition in ['filtered', 'random']:
            selected = [r for r in rows if r['tag'] == tag and r['condition'] == condition]
            assert len(selected) == 5 and {r['seed'] for r in selected} == {str(s) for s in range(661, 666)}
            assert all(r['status'] == 'complete' for r in selected)
            values = [sum(value(r, k) for r in selected) / len(selected) for k in columns]
            means.append(dict(tag=tag, condition=condition, **dict(zip(columns, values))))
            data.append([tex(tag[1:] + '%'), condition] + [f'{v:.6f}' for v in values])
            LEDGER.append((f'retention absolute {tag} {condition}', json.dumps(means[-1]),
                P11 + '/per_run.csv; tag=' + tag + ', condition=' + condition + '; seeds 661--665; columns ' + ', '.join(columns) + '; sum/5 before rounding'))
    full = [one(read(P7 + '/condition_summary.csv'), condition='ref', metric='e3/' + m + '/all/all') for m in ['all', 'common_only', 'rare_containing']]
    data.append(['Full data', 'reference'] + [f'{value(r):.6f}' for r in full])
    DATA['arithmetic']['retention_absolute_means'] = means
    table('retention_absolute', 'Absolute original-validation NLL, nats/token. Means of five saved seed summaries; the full-data reference is copied from the original condition-summary mean column. All story partitions retain K=5,598.',
          ['Target', 'Condition', 'Overall', 'Common-only', 'Rare-containing'], data, source_rows=rows + full)
    LEDGER.append(('retention full-data reference', '; '.join(f"{r['metric']} mean={r['mean']}" for r in full),
                   P7 + '/condition_summary.csv; condition=ref, metric=e3/{all,common_only,rare_containing}/all/all; columns mean,n'))


def retention_tables():
    """Generate follow-up tables and registration provenance through the common ledger."""
    retention_contrasts()
    retention_subsets()
    retention_absolute()
    LEDGER.append(('retention registration', '2026-11-16; original 35 runs; targets 75%,90%; 20 new runs; reference 8 layers, width 256; seeds 661--665; K=5,598 evaluation; tolerance +/-0.03; 90% equivalence CI; 95% descriptive CI; Holm family size 2',
        P11 + '/preregistration.md paragraphs 1--5; code/main/configs/main_ref.yaml model.n_layer/model.d_model; contrasts.csv columns n,threshold_nats,family_size,ci90_low,ci90_high,ci95_low,ci95_high'))

def decomposition():
    """Exactly reweight frozen per-target means; no uncertainty is recomputed."""
    rare = read(P7 + '/e3_rare_containing_targets.csv')
    alltarget = read(P7 + '/e3_target_groups.csv')
    common = read(P7 + '/e3_common_only_targets.csv')
    con = read(P7 + '/contrasts.csv')
    per_seed = []
    used = []
    for seed in range(661, 666):
        components = {}
        for group in ['common', 'rare_observed', 'unseen_in_train', 'eos']:
            metric = 'e3/rare_containing/' + group + '/all'
            a = one(rare, condition='ref-topk', seed=seed, metric=metric)
            b = one(rare, condition='ref-rand', seed=seed, metric=metric)
            used += [a, b]
            count = int(a['target_count'])
            assert count == int(b['target_count'])
            delta = value(a, 'value') - value(b, 'value')
            components[group] = {'count': count, 'weight': count / 2424931,
                                 'random_nll': value(b, 'value'), 'topk_nll': value(a, 'value'),
                                 'delta': delta, 'contribution': count * delta / 2424931}
        total = sum((v['contribution'] for v in components.values()))
        expected = value(one(con, left='ref-topk', right='ref-rand', metric='e3/rare_containing/all/all'), 'seed_' + str(seed))
        assert abs(total - expected) < 1e-06, (total, expected)
        per_seed.append({'seed': seed, 'components': components, 'total': total, 'stored_total': expected, 'residual': total - expected})
    avg = {g: {k: sum((s['components'][g][k] for s in per_seed)) / 5 for k in
               ['count', 'weight', 'random_nll', 'topk_nll', 'delta', 'contribution']}
           for g in per_seed[0]['components']}
    total = sum((v['contribution'] for v in avg.values()))
    for v in avg.values():
        v['share_of_penalty'] = v['contribution'] / total
    DATA['arithmetic']['rare_story_decomposition'] = {'per_seed': per_seed, 'means': avg, 'total': total}
    compact_decomposition(avg, used)
    table('decomposition', 'Target-level decomposition within rare-containing validation stories. Contributions are target-weight times paired target NLL change; shares divide contributions by the whole-story penalty. Means use unrounded per-seed inputs.', ['Target group', 'Count', 'Weight', 'Target $\\Delta$', 'Contribution', 'Penalty share'], [[tex(g), f"{int(v['count']):,}", f"{v['weight']:.8f}", f"{v['delta']:.6f}", f"{v['contribution']:.6f}", f"{100 * v['share_of_penalty']:.3f}\\%"] for g, v in avg.items()], source_rows=used)
    table('decomposition_seeds', 'Arithmetic for each paired seed, nats per scored target in the rare-containing partition.', ['Seed', 'Common', 'Rare observed', 'Unseen', 'EOS', 'Sum'], [[s['seed']] + [f"{s['components'][g]['contribution']:.9f}" for g in avg] + [f"{s['total']:.9f}"] for s in per_seed], source_rows=used)
    for name, rr, partition in [('targets_all', alltarget, 'across all validation stories'),
                                ('targets_common', common, 'within common-only validation stories'),
                                ('targets_rare', rare, 'within rare-containing validation stories')]:
        data = []
        for cond in ['ref', 'ref-rand', 'ref-topk']:
            for metric in sorted({r['metric'] for r in rr}):
                rs = [r for r in rr if r['condition'] == cond and r['metric'] == metric]
                n = int(rs[0]['target_count'])
                defined = [float(r['value']) for r in rs if r['value']]
                data.append([TABLE_LABELS[cond], shortmetric(metric), f'{n:,}', f'{sum(defined) / len(defined):.6f}' if defined else 'Undefined'])
        table(name, f'Target-level absolute NLL means {partition} (five seeds); zero-target populations are undefined.', ['Condition', 'Population', 'Targets', 'NLL'], data, 'lp{2.4in}rr', rr)
    story = read(P7 + '/e3_story_groups.csv')
    weights = [2194114 / 4619045, 2424931 / 4619045]
    effects = [value(one(con, left='ref-topk', right='ref-rand', metric='e3/' + g + '/all/all')) for g in ['common_only', 'rare_containing']]
    DATA['arithmetic']['overall_decomposition'] = {'counts': [2194114, 2424931, 4619045], 'weights': weights, 'effects': effects, 'contributions': [w * d for w, d in zip(weights, effects)], 'total': sum((w * d for w, d in zip(weights, effects)))}
    record('decomposition_inputs', story + con + alltarget + common + rare)


def compact_decomposition(groups, source_rows):
    """Write rounded main cells and precise supplement cells from identical inputs."""
    names = ['Common targets', 'Training-observed rare targets', 'Training-unseen targets', 'EOS']
    base = sum(g['weight'] * g['random_nll'] for g in groups.values())
    filtered = sum(g['weight'] * g['topk_nll'] for g in groups.values())
    for suffix, precision in [('', 3), ('_full', 6)]:
        rows = []
        for name, group in zip(names, groups.values()):
            contribution = group['contribution']
            printed = f'{contribution:+.{precision}f}'
            if precision == 3 and 0 < abs(contribution) < .0005:
                printed = '$<0.001$' if contribution > 0 else '$>-0.001$'
            rows.append([name, rf"{100 * group['weight']:.4f}\%",
                         f"{group['random_nll']:.3f}", f"{group['topk_nll']:.3f}",
                         f"{group['delta']:+.3f}", printed])
        rows.append(['Total', r'100.0000\%', f'{base:.3f}', f'{filtered:.3f}',
                     f'{filtered - base:+.3f}', f'{filtered - base:+.{precision}f}'])
        lines = [r'\begin{tabular}{@{}lrrrrr@{}}', r'\toprule',
                 r'Target group & Share & Random & Top-$K$ & $\Delta$ & Weighted $\Delta$\\',
                 r'\midrule']
        lines += [' & '.join(row) + r' \\' for row in rows[:-1]]
        lines += [r'\midrule', ' & '.join(rows[-1]) + r' \\', r'\bottomrule', r'\end{tabular}']
        name = 'decomposition_compact' + suffix
        (TABLES / (name + '.tex')).write_text('\n'.join(lines) + '\n')
        record('table_' + name, source_rows, {'displayed_rows': rows})


def transition_counts(rows):
    """Count paired rescues and regressions, retaining failure versus partial origins."""
    pairs = [(r['d_ours_full'], r['c_ours_truncated']) for r in rows]
    if any(a not in ['failure', 'partial', 'success'] or b not in
           ['failure', 'partial', 'success'] for a, b in pairs):
        raise ValueError('Transitions require scored, non-refused paired labels')
    return {'items': len(pairs),
            'failure_to_success': sum(a == 'failure' and b == 'success' for a, b in pairs),
            'partial_to_success': sum(a == 'partial' and b == 'success' for a, b in pairs),
            'success_to_non_success': sum(a == 'success' and b != 'success' for a, b in pairs),
            'full_success': sum(a == 'success' for a, b in pairs),
            'matched_success': sum(b == 'success' for a, b in pairs)}


def paired_transitions():
    """Tabulate the requested deterministic counts from the frozen transition ledger."""
    rows = read(MATCH + '/transitions.csv')
    groups = [('33M / 4 layers', [r for r in rows if r['column'] == '33M 4 layers']),
              ('Overall (including GPT2-XL)', rows)]
    counts = {name: transition_counts(group) for name, group in groups}
    DATA['arithmetic']['paired_transitions'] = counts
    table('transitions', 'Full greedy to length-matched paired labels. Non-success means failure or partial. Original PDF-prompt protocol, first grading session.',
          ['Column', '$n$', 'Failure $\\to$ success', 'Partial $\\to$ success',
           'Success $\\to$ non-success', 'Full', 'Matched'],
          [[tex(name)] + [str(v) for v in counts[name].values()] for name, _ in groups],
          'p{1.25in}rp{.7in}p{.7in}p{.8in}rr', rows)


def training_curves():
    """Plot recorded seed-661 batch losses without smoothing, refitting or pooling."""
    fig, axes = plt.subplots(1, 2, figsize=(5.45, 2.8), layout='constrained')
    used = []
    for c, col in zip(CONDITIONS, [BLUE, GREEN, ORANGE, BLUE, GREEN, ORANGE, PURPLE]):
        date = '20261110' if c.endswith(('-topk', '-rand')) else '20261109'
        path = f'runs/train-final-pull/exp-{date}-{c}-s661/metrics.jsonl'
        raw = ROOT / path
        DATA['sources'][path] = hashlib.sha256(raw.read_bytes()).hexdigest()
        rows = [dict(json.loads(line), _source=path, _line=i)
                for i, line in enumerate(raw.read_text().splitlines(), 1)
                if json.loads(line)['kind'] == 'train']
        used += rows
        for ax in axes:
            ax.plot([r['tokens'] / 1e9 for r in rows], [r['train_loss'] for r in rows],
                    color=col, ls='--' if 'topk' in c else '-', lw=.5, alpha=.8, label=LABELS[c])
    axes[0].set_ylim(1, 11)
    axes[1].set_xlim(.2, 1.01)
    axes[1].set_ylim(1.3, 2.5)
    for ax in axes:
        ax.set_xlabel('Training tokens (billions)')
        ax.set_ylabel('Recorded batch training NLL')
    axes[0].legend(frameon=False, fontsize=7)
    save(fig, 'supp_training_curves', used, {'training_seed': 661, 'smoothing': 'none'})


def sample_generations():
    """Copy fixed prompts/draws verbatim and join existing scores; never generate text."""
    base = 'runs/eval-20261109-generate-ours/outputs'
    score_path = 'runs/eval-20261109-judge_c9_ours/final.jsonl'
    scores = [dict(json.loads(line), _source=score_path, _line=i)
              for i, line in enumerate((ROOT / score_path).read_text().splitlines(), 1)]
    DATA['sources'][score_path] = hashlib.sha256((ROOT / score_path).read_bytes()).hexdigest()
    output, used, displayed = [], [], []
    for prompt in ['ev_01', 'ev_02']:
        for c in ['ref', 'deep_narrow', 'shallow_wide', 'ref-topk', 'ref-rand']:
            date = '20261110' if c.endswith(('-topk', '-rand')) else '20261109'
            run = f'exp-{date}-{c}-s661'
            path = f'{base}/{run}/c9.jsonl'
            raw = ROOT / path
            DATA['sources'][path] = hashlib.sha256(raw.read_bytes()).hexdigest()
            rows = [dict(json.loads(line), _source=path, _line=i)
                    for i, line in enumerate(raw.read_text().splitlines(), 1)]
            row = one(rows, prompt_id=prompt, sample_index=0)
            score = one(scores, model_key=run, source_item_id=row['item_id'])
            assert score['prompt'] == row['prompt'] and score['completion'] == row['completion']
            if c == 'ref':
                output += [r'\subsection{Prompt ' + tex(prompt) + '}',
                           r'\begin{Verbatim}[breaklines=true,fontsize=\small]', row['prompt'], r'\end{Verbatim}']
            samples = [(TABLE_LABELS[c], row, score)]
            if prompt == 'ev_01' and c == 'ref-rand':
                samples.append(('Released 8M', *released_sample(row['prompt'])))
            for name, generation, grade in samples:
                used.extend((generation, grade))
                scores_text = '/'.join(str(grade[d]) for d in ('grammar', 'creativity', 'consistency', 'plot_coherence'))
                displayed.append([prompt, name, generation['prompt'], generation['completion'], scores_text])
                output += [r'\paragraph{' + name + r'.} Scores (grammar/creativity/consistency/plot): '
                           + scores_text + '. Resolution: ' + tex(grade['resolution']) + '.',
                           r'\begin{Verbatim}[breaklines=true,fontsize=\small]', generation['completion'], r'\end{Verbatim}']
    (TABLES / 'sample_generations.tex').write_text('\n'.join(output) + '\n')
    record('sample_generations', used, {'prompts': ['ev_01', 'ev_02'], 'training_seed': 661,
                                      'draw_seed': 0, 'displayed_rows': displayed})


def prompt_completions():
    """Read the tracked fixture, write its two greedy panels and register their source."""
    raw = (ROOT / PROMPT_DISPLAY['OUTPUT']).read_bytes()
    DATA['sources'][PROMPT_DISPLAY['OUTPUT']] = hashlib.sha256(raw).hexdigest()
    fixture = json.loads(raw)
    table_text, evidence = PROMPT_DISPLAY['render_tables'](fixture, tex)
    (TABLES / 'prompt_completions.tex').write_text(table_text)
    record('prompt_completions', evidence, {'rule_selected': fixture['rule_selected']})
    example, display = prompt_example(fixture)
    (TABLES / 'prompt_example.tex').write_text(example)
    record('prompt_example', [one(evidence, prompt_id=display['prompt_id'])], display)


def prompt_example(fixture):
    """Return the main table and display ledger for the first rule-selected fixture prompt."""
    selected = one(fixture['prompts'], prompt_id=fixture['rule_selected'][0])
    cells = selected['texts']
    printed, cut = cells['printed'], cells['cut']
    assert selected['prompt_id'] == 'f9_03' and selected['prefix_match']['printed_matches_prefix'] is True
    assert printed['completion'].strip() == cut['completion'].strip()
    assert printed['author_label'] == printed['label'] == cut['label'] == 'success'
    boundary = r'(?<=[.!?])\s+'
    prompt = re.split(boundary, ' '.join(selected['prompt'].split()))[-1]
    prompt = r'[\ldots] ' + tex(prompt)
    rows = []
    for role, name, limit in [('printed', 'Printed; 33M/4L cut to it', None),
                              ('released_33m', '33M/4L, full output', 5),
                              ('trained_8x256', r'$8\times256$ (seed 661), full', 2)]:
        cell = cells[role]
        text = ' '.join(cell['completion'].split())
        if limit is None:
            shown = tex(text)
        else:
            sentences = re.split(boundary, text, maxsplit=limit)
            assert len(sentences) == limit + 1, role
            shown = tex(' '.join(sentences[:limit])) + r' [\ldots]'
        rows.append([name, shown, cell['label']])
    lines = [r'\begin{tabularx}{\linewidth}{@{}p{1.22in}>{\raggedright\arraybackslash}Xl@{}}',
             r'\toprule', r'\multicolumn{3}{@{}l}{\emph{Prompt:} ' + prompt + r'}\\', r'\midrule',
             *[' & '.join(row) + r'\\' for row in rows], r'\bottomrule', r'\end{tabularx}']
    return '\n'.join(lines) + '\n', dict(prompt_id=selected['prompt_id'], prompt=prompt, displayed_rows=rows)


def verbatim_prefix(completion, words=50):
    """Return an exact saved prefix ending at word N, with marked truncation.

    Args: completion is saved text; words is the requested whitespace-word count.
    Returns: the unchanged prefix plus a truncation marker; rejects short inputs.
    """
    spans = list(re.finditer(r'\S+', completion))
    if len(spans) <= words:
        raise ValueError('Saved continuation must exceed the excerpt word count')
    return completion[:spans[words - 1].end()] + ' […]'


def generation_excerpt(source):
    """Read Supplement H; return its prompt and reference/top-K 50-word excerpts.

    Args: source is saved sample_generations.tex, not a new generation.
    Returns: prompt and scored excerpts; rejects missing or ambiguous comparators.
    """
    section = source.split(r'\subsection{Prompt ev\_01}', 1)[1].split(r'\subsection', 1)[0]
    blocks = re.findall(r'\\begin\{Verbatim\}[^\n]*\n(.*?)\\end\{Verbatim\}', section, re.S)
    paragraphs = re.findall(r'\\paragraph\{([^}]+)\.\} Scores .*?: ([0-9./]+)\.', section)
    if len(blocks) != len(paragraphs) + 1:
        raise ValueError('Missing or mismatched saved generation blocks')
    rows = []
    for label in ['Ref', 'Ref top-k']:
        indices = [i for i, (name, _) in enumerate(paragraphs) if name == label]
        if len(indices) != 1:
            raise ValueError(f'Expected one saved example for {label}')
        i = indices[0]
        rows.append((label, verbatim_prefix(blocks[i + 1].rstrip('\n')), paragraphs[i][1]))
    return blocks[0].rstrip('\n'), rows


def released_sample(prompt):
    """Read the portable released sample, checking prompt, identity and scored text.

    Args: prompt is the fixed ev_01 own-model beginning.
    Returns: generation and score rows with fixture and original source provenance.
    """
    path = 'key-results/p010_report_support/released_8m_ev01_sample.json'
    raw = (ROOT / path).read_bytes()
    DATA['sources'][path] = hashlib.sha256(raw).hexdigest()
    fixture = json.loads(raw)
    rows = []
    for role in ['generation', 'score']:
        item = fixture[role]
        line = next(i for i, text in enumerate(raw.decode().splitlines(), 1)
                    if text.strip() == '"' + role + '": {')
        rows.append(dict(item['row'], _source=path, _line=line,
                         _original_source=item['source_path'],
                         _original_line=item['source_line'],
                         _original_sha256=item['source_sha256']))
    generation, score = rows
    if generation['prompt'] != prompt or score['prompt'] != prompt:
        raise ValueError('Released and reference beginnings differ')
    if (generation['prompt_id'] != 'ev_01' or generation['sample_index'] != 0
            or score['model_key'] != 'released_8m'
            or score['source_item_id'] != generation['item_id']):
        raise ValueError('Released sample selection or score identity differs')
    if score['completion'] != generation['completion']:
        raise ValueError('Released generation and scored text differ')
    return generation, score


def saved_release_example(prompt):
    """Return the released sample's exact scored 50-word prefix and fixture provenance."""
    generation, score = released_sample(prompt)
    values = '/'.join(str(score[d]) for d in ['grammar', 'creativity', 'consistency', 'plot_coherence'])
    return ('Released 8M', verbatim_prefix(generation['completion']), values), [generation, score]


def compact_generation():
    """Copy reference/released excerpts programmatically, recording exact source lines."""
    path = 'delivery/report/tables/sample_generations.tex'
    prompt, own_rows = generation_excerpt((ROOT / path).read_text())
    released, evidence = saved_release_example(prompt)
    rows = [own_rows[0], released]
    beginning = prompt[:prompt.index('.') + 1] + ' […] ' + prompt[prompt.rfind('. ') + 2:]
    beginning_tex = tex(beginning).replace('[…]', r'[\ldots]')
    output = [r'{\small\setlength{\tabcolsep}{5pt}',
              r'\begin{tabularx}{\linewidth}{@{}XX@{}}',
              r'\multicolumn{2}{@{}p{\linewidth}@{}}{Beginning: ' + beginning_tex + r'}\\',
              ' & '.join(tex(label) + ' (G/Cr/Co/P: ' + scores + ')'
                         for label, _, scores in rows) + r'\\\midrule',
              ' & '.join(tex(excerpt).replace('[…]', r'[\ldots]') for _, excerpt, _ in rows) + r'\\',
              r'\end{tabularx}}']
    (TABLES / 'generation_compact.tex').write_text('\n'.join(output) + '\n')
    record('generation_compact', evidence, {'prompt': beginning, 'rows': rows})
    LEDGER.append(('Supplement H illustrative example', beginning + '; ' + '; '.join(' / '.join(row) for row in rows),
                   path + ' lines 1--3 (prompt), 5--9 (reference full score/text); '
                   + '; '.join(f"{r['_source']} line {r['_line']}" for r in evidence)
                   + '; ev_01, draw seed 0, own training seed 661; first 50 words, illustrative only'))

def exposure_and_losses():
    """Export exposure and absolute terminal losses without altering estimates."""
    rr = read(P7 + '/filtering_exposure.csv')
    table('exposure', 'Training exposure. Passes = processed tokens / retained tokens, a token-equivalent ratio for sampled windows.', ['Split', 'Stories', 'Tokens', 'Families', 'Passes'], [[tex(r['split']), f"{int(r['stories']):,}", f"{int(r['tokens']):,}", f"{int(r['unique_families']):,}", f"{1000079360 / int(r['tokens']):.6f}"] for r in rr], source_rows=rr)
    rr = read(P7 + '/condition_summary.csv')
    metrics = ['packed_val_loss', 'e3/all/all/all', 'e3/common_only/all/all', 'e3/rare_containing/all/all']
    used = [one(rr, condition=c, metric=m) for c in CONDITIONS for m in metrics]
    table('absolute_losses', 'Terminal NLL means in nats/token, five seeds per condition. Packed val and story-reset E3 are different estimands.', ['Condition', 'Packed val', 'E3 overall', 'Common stories', 'Rare stories'], [[TABLE_LABELS[c]] + [f'{value(one(rr, condition=c, metric=m)):.6f}' for m in metrics] for c in CONDITIONS], source_rows=used)
    rr = read(P10 + '/per_condition.csv')
    table('throughput', "Mean across five seeds of each run's median logged tokens/s; ranges are across runs, not CIs. Logged intervals may include evaluation/checkpoints.", ['Condition', 'Tokens/s', 'Min', 'Max', 'Ratio', 'FLOPs/token (M)'], [[TABLE_LABELS[r['condition']]] + [f'{value(r, k):,.0f}' for k in ['median_tokens_per_sec_mean', 'median_tokens_per_sec_min', 'median_tokens_per_sec_max']] + [f"{value(r, 'median_tokens_per_sec_ratio_to_ref'):.2f}", f"{value(r, 'flops_per_token_mean') / 1000000.0:.1f}"] for r in rr], source_rows=rr)
    rr = read(P10 + '/per_run.csv')
    table('throughput_runs', 'Per-run logged throughput and final-session elapsed time. Whole-job wall-clock and the common A5000 allocation are independently verified by SLURM accounting below.', ['Condition', 'Seed', 'Median tokens/s', 'Session seconds', 'Session tokens/s'], [[TABLE_LABELS[r['condition']], r['seed'], f"{value(r, 'median_tokens_per_sec'):,.0f}", f"{value(r, 'session_elapsed_seconds'):,.2f}", f"{value(r, 'session_tokens_per_sec'):,.0f}"] for r in rr], source_rows=rr)


def accounting_rows(text):
    """Parse the two accounting tables, retaining literal cells and source lines."""
    blocks, rows = [], []
    for line_number, line in enumerate(text.splitlines(), 1):
        if line.startswith('|'):
            cells = [cell.strip() for cell in line.strip('|').split('|')]
            if not all(set(cell) <= set('-:') for cell in cells):
                rows.append((line_number, cells))
        elif rows:
            blocks.append(rows)
            rows = []
    if rows:
        blocks.append(rows)
    if len(blocks) != 2 or blocks[0][0][1][0] != 'Condition' or blocks[1][0][1][0] != 'Job':
        raise ValueError('Expected condition and per-job accounting tables')
    return [block[1:] for block in blocks]


def slurm_accounting():
    """Transcribe supplied accounting; do not recompute elapsed-time statistics."""
    path = 'verify/P010/slurm_training_accounting.md'
    source = ROOT / path
    DATA['sources'][path] = hashlib.sha256(source.read_bytes()).hexdigest()
    conditions, jobs = accounting_rows(source.read_text())
    assert len(conditions) == 7 and len(jobs) == 35
    assert len({cells[0] for _, cells in jobs}) == 35
    assert all(cells[2] == 'a5000' for _, cells in jobs)
    for name, records, headers, caption, spec in [
            ('slurm_conditions', conditions,
             ['Condition', 'Jobs', 'Mean hours', 'Min--max hours', 'Ratio to ref'],
             'Whole-job wall-clock from SLURM accounting queried 2026-11-10. '
             'All jobs completed with one A5000 GPU, 8 CPUs and 64 GB; one job per run, '
             'no resubmissions. Elapsed time includes start-up, evaluation and checkpointing. '
             'Nodes are shared-cluster machines of the same GPU type.', 'lrrrr'),
            ('slurm_jobs', jobs,
             ['Job', 'Run', 'GPU', 'Node', 'Seconds', 'Start', 'End'],
             'All 35 main training jobs, transcribed from the accounting evidence. '
             'All completed; each allocated one A5000 GPU, 8 CPUs and 64 GB. '
             'Start/end timestamps retain the accounting query format.',
             'rp{2.35in}lp{1.55in}rp{1.4in}p{1.4in}')]:
        rows = [[tex(cell).replace('–', '--') for cell in cells] for _, cells in records]
        if name == 'slurm_conditions':
            for row, (_, cells) in zip(rows, records, strict=True):
                row[0] = TABLE_LABELS[cells[0]]
        provenance = [dict(zip(headers, cells), _source=path, _line=line)
                      for line, cells in records]
        table(name, caption, headers, rows, spec, provenance)

def own_prompt_success():
    """Display stored own E1 five-seed rates and implied mean success counts.

    Args: none; reads the finished seven-condition filtering summary.
    Returns: none; writes one table and records every selected source row.
    """
    rows = [r for r in read(P7 + '/condition_summary.csv')
            if r['metric'].startswith(('e1/paper/', 'e1/new/'))
            and r['metric'].endswith('/success_rate')]
    displayed = []
    for condition in ['deep_narrow', 'ref', 'shallow_wide', *CONDITIONS[3:]]:
        for panel, sizes in [('paper', [9, 9, 6]), ('new', [10, 10, 10])]:
            cells, total = [], 0.
            for category, count in zip(['factual', 'reasoning', 'context_tracking'], sizes, strict=True):
                row = one(rows, condition=condition, metric=f'e1/{panel}/{category}/success_rate')
                if row['status'] != 'complete' or int(row['n']) != 5 or int(row['expected_n']) != 5:
                    raise ValueError('Own prompt rates require five complete seeds')
                rate = value(row)
                cells.append(f'{rate:.3f} ({rate * count:.1f}/{count})')
                total += rate * count
            displayed.append([TABLE_LABELS[condition], panel.title(), *cells, f'{total:.1f}/{sum(sizes)}'])
    table('e1_ours', 'Own-condition E1 five-seed mean success rates (implied mean counts/scored) for all seven original conditions. '
          'Partial labels are not successes. For category $g$, the mean count is '
          '$n_g\\bar r_g$, where $\\bar r_g$ is the stored five-seed mean rate; '
          'panel totals sum these unrounded counts before display rounding. '
          'Paper categories have 9/9/6 prompts; new categories have 10/10/10. '
          'Fractional counts are seed means, not individual prompt outcomes. Paper-prompt numbers use the original PDF-prompt protocol (first grading session).',
          ['Condition', 'Panel', 'Factual', 'Reasoning', 'Context', 'Mean total'],
          displayed, source_rows=rows)


SHARES_CSV = 'key-results/p010_report_support/consistency_threshold_shares.csv'


def consistency_shares(items, lower, upper):
    """Summarize resolved story scores at two inclusive calibration cutoffs per condition."""
    groups = {}
    for item in items:
        if item.get('status') == 'judge_refused':
            continue
        model = item['model_key']
        run = re.fullmatch(r'exp-\d+-(.+)-s(\d+)', model)
        condition, seed = run.groups() if run else (model, None)
        groups.setdefault(condition, {}).setdefault(seed, []).append(float(item['consistency']))
    summaries = {}
    for condition, by_seed in groups.items():
        scores = [score for values in by_seed.values() for score in values]
        n = len(scores)
        low_count = sum(s >= lower for s in scores)
        high_count = sum(s >= upper for s in scores)
        rates = [sum(s >= lower for s in values) / len(values)
                 for seed, values in by_seed.items() if seed is not None]
        summaries[condition] = dict(condition=condition, n=n, mean=sum(scores) / n,
                                    count_ge6=low_count, share_ge6=low_count / n,
                                    count_ge9=high_count, share_ge9=high_count / n,
                                    seed_min_ge6=min(rates, default=''),
                                    seed_max_ge6=max(rates, default=''))
    return summaries


def consistency_threshold_table():
    """Read first-session resolved items and calibration anchors, then write CSV and TeX."""
    calibration = 'references/eval/calibration_v1.yaml'
    raw = (ROOT / calibration).read_bytes()
    DATA['sources'][calibration] = hashlib.sha256(raw).hexdigest()
    anchors = [r for r in yaml.safe_load(raw)['c9'] if r['category'] == 'consistency']
    lower = one(anchors, completion='a friend. They played. They played. Then they went home.')
    upper = one(anchors, completion='a small mouse. He helped her find a path home. At sunset they waved goodbye.')
    thresholds = lower['verdict']['consistency'], upper['verdict']['consistency']
    assert thresholds == (6, 9)
    rows = []
    for pool, conditions in [('ours', CONDITIONS), ('released', RELEASED)]:
        path = f'runs/eval-20261109-judge_c9_{pool}/final.jsonl'
        raw = (ROOT / path).read_bytes()
        DATA['sources'][path] = hashlib.sha256(raw).hexdigest()
        group = consistency_shares(map(json.loads, raw.splitlines()), *thresholds)
        assert set(group) == set(conditions)
        rows.extend(group[c] for c in conditions)
    with (ROOT / SHARES_CSV).open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
    shown = []
    for row in rows:
        lo, hi = row['seed_min_ge6'], row['seed_max_ge6']
        shown.append([TABLE_LABELS[row['condition']], str(row['n']), f"{row['mean']:.3f}",
                      f"{100 * row['share_ge6']:.1f}", f"{100 * row['share_ge9']:.1f}",
                      f'{100 * lo:.1f}--{100 * hi:.1f}' if lo != '' else '---'])
    table('consistency_shares', 'First-session resolved story consistency. Percentages use scored stories; '
          'the final column spans the five training seeds for each own condition.',
          ['Condition', 'Scored', 'Mean', r'$\geq6$ (\%)', r'$\geq9$ (\%)',
           r'$\geq6$ seed range (\%)'], shown, source_rows=read(SHARES_CSV))


def checkpoint_tables():
    """Export released E1 grid, C9 means and all own condition means."""
    rr = read(P5 + '/e1_success_grid.csv')
    cats = ['factual', 'reasoning', 'context_tracking']
    used = [r for r in rr if r['model'] in RELEASED + ['gpt2_xl']]
    table('e1_released', 'Released-checkpoint E1 successes/scored; partial labels are not successes. Paper-prompt counts use the original PDF-prompt protocol (first grading session).', ['Model', 'Paper fact.', 'Paper reason.', 'Paper context', 'New fact.', 'New reason.', 'New context'], [[TABLE_LABELS[c]] + [f"{one(used, model=c, panel=p, category=g)['successes']}/{one(used, model=c, panel=p, category=g)['scored_count']}" for p in ['paper', 'new'] for g in cats] for c in RELEASED + ['gpt2_xl']], source_rows=used)
    rr = read(P5 + '/c9_dimension_means.csv')
    dims = ['grammar', 'creativity', 'consistency', 'plot_coherence']
    used = [r for r in rr if r['model'] in RELEASED]
    table('c9_released', 'C9 mean LLM scores, 150 continuations per checkpoint (50 beginnings, three draws). Score points.', ['Model', 'Grammar', 'Creativity', 'Consistency', 'Plot'], [[TABLE_LABELS[c]] + [f"{value(one(used, model=c, metric='c9/all/all/' + d), 'value'):.3f}" for d in dims] for c in RELEASED], source_rows=used)
    rr = read(P7 + '/condition_summary.csv')
    used = [one(rr, condition=c, metric='c9/all/all/' + d) for c in CONDITIONS for d in dims]
    table('c9_ours', 'Own-condition C9 mean scores over five seeds; each seed has 150 continuations.', ['Condition', 'Grammar', 'Creativity', 'Consistency', 'Plot'], [[TABLE_LABELS[c]] + [f"{value(one(rr, condition=c, metric='c9/all/all/' + d)):.6f}" for d in dims] for c in CONDITIONS], source_rows=used)


def required_evaluation_rows(*args):
    """Select saved required-evaluation cells; args/return follow the shared selector."""
    return EVALUATION_TABLES['required_evaluation_rows'](
        *args, one=one, value=value, conditions=CONDITIONS, labels=LABELS)


def required_overlap_rows(*args):
    """Select saved overlap cells; args/return follow the shared selector."""
    return EVALUATION_TABLES['required_overlap_rows'](*args, one=one)


def required_evaluations():
    """Write the main-text evaluation table and exact source rows for every model.

    Args: none; reads completed aggregate tables.
    Returns: none; writes a compact tabular and adds its evidence to the ledger.
    """
    rows, evidence = required_evaluation_rows(
        read(P6 + '/condition_summary.csv'), read(P5 + '/e1_success_grid.csv'),
        read(P5 + '/c9_dimension_means.csv'), read(P5 + '/overlap_condition_summary.csv'),
        read(P5 + '/overlap_per_run.csv'))
    headers = ['Model', 'Paper /24', 'New /30', 'Grammar', 'Consistency']
    content = [r'\begin{tabular}{@{}lrrrr@{}}', r'\toprule',
               r' & \multicolumn{2}{c}{Mean successes} & \multicolumn{2}{c}{Mean score (1--10)} \\',
               ' & '.join(headers) + r' \\', r'\midrule']
    for i, (row, sources) in enumerate(zip(rows, evidence, strict=True)):
        if row[0] == 'Released 8M':
            row = [r'Released 8M ($8\times256$)', *row[1:]]
        if i == 3:
            content.append(r'\midrule')
        content.append(' & '.join(row[:5]) + r' \\')
        record('required_evaluations_' + str(i + 1), sources, {'displayed_rows': [row[:5]]})
    content += [r'\bottomrule', r'\end{tabular}']
    required_content = content[:-2]
    overlap_rows, overlap_sources = required_overlap_rows(
        read(P5 + '/overlap_condition_summary.csv'), read(P5 + '/overlap_per_run.csv'),
        {track: read(P5 + f'/fig16_{track}_greedy_occurrence_frequency_4_original_v1_train.csv')
         for track in ['train_original_v1', 'val']})
    content = [r'\begin{tabular}{@{}lrrrr@{}}', r'\toprule',
               r'Measure & $8\times256$ & $14\times224$ & $4\times304$ & 33M/4L \\', r'\midrule']
    for i, (row, sources) in enumerate(zip(overlap_rows, overlap_sources, strict=True), 1):
        content.append(' & '.join(row) + r' \\')
        record(f'required_overlap_{i}', sources, {'displayed_rows': [row]})
    content += [r'\bottomrule', r'\end{tabular}']
    (TABLES / 'required_overlap.tex').write_text('\n'.join(content) + '\n')
    combined = required_content + [r'\midrule[\heavyrulewidth]',
                                   content[2].replace('Measure', r'\textbf{Greedy overlap} (train / val.)'),
                                   *content[3:]]
    (TABLES / 'required_evaluations.tex').write_text('\n'.join(combined) + '\n')

def likelihood_table():
    """Render the three full-vocabulary, BOS-off arms from archived column summaries."""
    columns = ['1M 8 layers', '2.5M 8 layers', '21M 1 layer', '28M 8 layers',
               '33M 2 layers', '33M 4 layers', '8.3M 8 layers', 'GPT2-XL (1.5B)']
    arms = [('As printed, B1', 'as_printed_B1'), ('As printed, B2', 'as_printed_B2'),
            ('ASCII, B1', 'ascii_B1')]
    displayed, evidence, breaks = [], [], []
    for arm, variant in arms:
        rows = read(f'key-results/p013_repro_fix/likelihood/{variant}_bos_off_full/per_column.csv')
        if displayed:
            breaks.append(len(displayed))
        for column in columns:
            scopes = ['all', 'excluding_editorial'] if column == '8.3M 8 layers' else ['all']
            for scope in scopes:
                row = one(rows, source='printed', column=column, cell_scope=scope)
                label = column if scope == 'all' else r'8.3M (no \texttt{f10\_r05\_c03})'
                full = (f"{row['fully_argmax_cells']}/{row['eligible_all_argmax_cells']} "
                        f"({value(row, 'share_all_argmax'):.3f})")
                displayed.append([arm, label, f"{value(row, 'share_argmax'):.3f}",
                                  f"{value(row, 'share_top5'):.3f}", full,
                                  f"{value(row, 'mean_logprob'):.3f}"])
                evidence.append(row)
    caption = (
        'Printed-token likelihood under the released weights (beginning-of-sequence token, BOS, off, full '
        '50,257-entry vocabulary). Prompt, separator and continuation are encoded jointly, '
        r'scoring all tokens after \texttt{len(encode(prompt))}. Separator \texttt{B1} inserts '
        r'no space before \texttt{,} and one space otherwise (primary); \texttt{B2} inserts '
        r'a blank line between prompt and printed continuation for the five sentence-ending prompts (\texttt{f9\_05}, \texttt{f9\_06}, '
        r'\texttt{f11\_01}, \texttt{f11\_03}, \texttt{f11\_05}). \texttt{ASCII, B1} maps '
        'curly quotes and apostrophes in prompts and continuations to ASCII. Shares pool BPE '
        'positions; All-argmax counts cells out of 24 (23 when excluding editorial marker '
        r'\texttt{f10\_r05\_c03} in 8.3M), with rounded ratios in parentheses. Log probabilities '
        'are nats/token. All 21/21 strict greedy-prefix spans pass the all-argmax gate with '
        'identical token IDs.')
    table('likelihood', caption, ['Arm', 'Column', 'Argmax', 'Top-5', 'All-argmax', 'Printed log-p'],
          displayed, 'p{1.05in}p{1.35in}rrrr', evidence, midrules_before=breaks)


def diagnostic_tables():
    """Export estimator, label alignment and likelihood finished summaries."""
    used = []
    data = []
    for c in RELEASED:
        rr = read(P9 + '/absent_ngrams/outputs/' + c + '/absent_ngrams.csv')
        used += rr
        for dec in ['greedy', 'temp1']:
            cells = []
            for track in ['train_original_v1', 'val']:
                for k in [4, 5]:
                    cells.append('/'.join((f"{value(one(rr, role='generation', track=track, decoding=dec, k=k, estimator=e), 'value'):.4f}" for e in ['occurrence', 'distinct_global', 'distinct_per_story'])))
            data.append([TABLE_LABELS[c], dec] + cells)
    table('absent_estimators', 'Absent fractions as O/G/S: pooled occurrences / global distinct types / mean per-story distinct types. Each track/decoding has 100 stories; original V1 training corpus.', ['Model', 'Decoding', 'Train $k=4$', 'Train $k=5$', 'Val $k=4$', 'Val $k=5$'], data, source_rows=used)
    rr = read(ALIGN + '/confusion.csv')
    used = [r for r in rr if r['rater'] == 'final' and r['category'] == 'overall']
    labels = ['failure', 'partial', 'success']
    table('confusion', 'All 192 printed cells, first grading session, PDF prompts: rows are author labels, columns final model labels.', ['Author / final'] + [x.title() for x in labels], [[a.title()] + [one(used, paper_label=a, our_label=b)['count'] for b in labels] for a in labels], source_rows=used)
    rr = read(MATCH + '/column_success_4way.csv')
    used = [r for r in rr if r['figure'] == 'all']
    table('fourway', 'Four-way success counts; all 24 prompts per model, 192 overall. a=author/printed; b=ours/printed; c=ours/length-matched greedy; d=ours/full greedy. Original PDF-prompt protocol, first grading session.', ['Paper column', 'a', 'b', 'c', 'd', '$c-d$', '$b-c$'], [[tex(r['column'])] + [r[k] for k in ['a_paper_printed_success', 'b_ours_printed_success', 'c_ours_truncated_success', 'd_ours_full_success', 'c_minus_d_success', 'b_minus_c_success']] for r in used], source_rows=used)
    likelihood_table()
    rr = read(ALIGN + '/agreement.csv')
    table('agreement', 'Linear-weighted kappa versus author labels on printed text (first grading session, PDF prompts); stored 95\\% prompt-cluster bootstrap CIs (1,000 draws, seed 661; linked model columns kept together).', ['Rater', 'Category', '$n$', '$\\kappa$', '95\\% CI', 'Agreement'], [[tex(r['rater']), tex(r['category']), r['count'], f"{value(r, 'weighted_kappa'):.3f}", f"[{value(r, 'ci_lower'):.3f}, {value(r, 'ci_upper'):.3f}]", f"{value(r, 'agreement'):.3f}"] for r in rr], source_rows=rr)

def judge_tables():
    """Render reliability, refusal and judge-only sensitivities from CSVs."""
    rr = read(P5 + '/judge_reliability.csv')
    data = []
    used = []
    for task in ['e1', 'c9']:
        for cohort in ['released', 'ours']:
            dims = ['overall'] if task == 'e1' else ['grammar', 'creativity', 'consistency', 'plot_coherence']
            for d in dims:
                prefix = 'overall' if task == 'e1' else 'overall.dimensions.' + d
                rs = [one(rr, task=task, cohort=cohort, field=prefix + suffix) for suffix in ['.weighted_kappa', '.ci95.weighted_kappa.lower', '.ci95.weighted_kappa.upper', '.raw_agreement']]
                used += rs
                vals = [value(r, 'value') for r in rs]
                data.append([task, cohort, tex(d), f'{vals[0]:.3f}', f'[{vals[1]:.3f}, {vals[2]:.3f}]', f'{vals[3]:.3f}'])
    table('reliability', 'Pre-adjudication linear-weighted agreement between separately scoring judges, with stored 95\\% CIs.', ['Task', 'Cohort', 'Dimension', '$\\kappa$', '95\\% CI', 'Raw agreement'], data, source_rows=used)
    rr = read(P5 + '/judge_status.csv')
    table('refusals', 'Final dual-pool coverage. All one-judge refusals are Flash; CLI Sonnet has none. A remaining judge supplies flagged final scores.', ['Task', 'Cohort', 'Items', 'Adjudicated', 'One refused', 'Both refused', 'Final refused'], [[r[k] for k in ['task', 'cohort', 'item_count', 'adjudicated', 'one_judge_refused_count', 'both_judges_refused_count', 'refused_count']] for r in rr], source_rows=rr)
    rr = read(P5 + '/runtime_segment_counts.csv')
    groups = {}
    for r in rr:
        key = (r['pool'], r['judge'], r['cli_version'], r['role'])
        groups[key] = groups.get(key, 0) + int(r['item_count'])
    table('runtime', 'Judge item counts by Antigravity client version, summed over condition/seed rows.', ['Pool', 'Judge', 'Version', 'Role', 'Items'], [[tex(k[0]), tex(k[1].replace('gemini-3.8-flash-high', 'Flash').replace('gemini-4-argon-high', 'Argon').replace('claude-cli/claude-sonnet-5-5', 'CLI Sonnet')), k[2], tex(k[3]), n] for k, n in sorted(groups.items())], 'p{1.05in}p{1.5in}llr', rr)
    rr = read(P5 + '/judge_full_pool_effects.csv')
    used = [r for r in rr if r['cohort'] == 'ours' and r['status'] == 'complete' and ((r['left'], r['right']) in [('deep_narrow', 'ref'), ('shallow_wide', 'ref'), ('ref-topk', 'ref-rand')])]
    data = []
    for r in used:
        data.append([tex(r['left'].replace('deep_narrow', 'DN').replace('shallow_wide', 'SW').replace('ref-topk', 'T')) + ' - ' + tex(r['right'].replace('ref-rand', 'R')), shortmetric(r['metric']), tex(r['estimator'].replace('-only sensitivity', '')), f'{value(r):.6f}', f"[{value(r, 'ci95_low'):.6f}, {value(r, 'ci95_high'):.6f}]"])
    table('single_judge', 'Complete full-pool single-judge sensitivity contrasts for all architecture and matched filtering E1/C9 endpoints. Five paired seeds; pointwise 95\\% CIs; DN/SW = $14\\times224$/$4\\times304$, ref = $8\\times256$ full data, T-R = reference top-$K$ minus matched random. Paper-prompt E1 endpoints use the original PDF-prompt protocol (first grading session).', ['Contrast', 'Endpoint', 'Judge', 'Difference', '95\\% CI'], data, 'p{.7in}p{1.6in}p{1.0in}rp{1.1in}', used)
    rr = read(P5 + '/runtime_segment_sensitivity.csv')
    used = [r for r in rr if r['status'] == 'complete']
    runtime_caption = ('Runtime-segment sensitivities on the first-session own C9 pool: all complete before/after estimates across five paired seeds. '
                       r'\texttt{before}/\texttt{after} split items at the 2026-11-10 05:26:06.752454 UTC Antigravity 1.5.3$\to$1.5.4 switch for Flash; '
                       r'\texttt{judge\_only} uses Flash-only ratings and \texttt{dual\_primary} uses the resolved dual-judge primary estimator on those same item segments. '
                       'Neither order nor runtime exposure was randomized.')
    table('runtime_sensitivity', runtime_caption, ['Endpoint / contrast', 'Estimator / period', 'Mean', '95\\% CI'], [[shortmetric(r['metric']) + '\\newline ' + tex(r['contrast']), tex(r['endpoint']) + '\\newline ' + tex(r['period']), f'{value(r):.6f}', f"[{value(r, 'ci95_low'):.6f}, {value(r, 'ci95_high'):.6f}]"] for r in used], 'p{1.9in}p{1.0in}rp{1.3in}', used)

def retention_accounting():
    """Copy scheduler summaries and record hours arithmetic, without raw-data analysis.

    Args: none; reads the supplied whole-job accounting file.
    Returns: no value; appends source-bound display and arithmetic records.
    """
    path = P11 + '/data_evidence/p011_training_accounting.psv'
    DATA['sources'][path] = hashlib.sha256((ROOT / path).read_bytes()).hexdigest()
    with (ROOT / path).open() as stream:
        rows = [dict(row, _source=path, _line=i) for i, row in
                enumerate(csv.DictReader(stream, delimiter='|'), 2)]
    if len(rows) != 20 or any(row['State'] != 'COMPLETED' for row in rows):
        raise ValueError('Expected 20 completed whole-job accounting rows')
    hours = [int(row['ElapsedRaw']) / 3600 for row in rows]
    arithmetic = {'count': len(rows), 'min_hours': min(hours), 'max_hours': max(hours),
                  'mean_hours': sum(hours) / len(hours),
                  'formula': 'ElapsedRaw / 3600; range and arithmetic mean of 20 jobs',
                  'scope': 'Descriptive only; shared nodes at different loads; not compared with original runs'}
    DATA['arithmetic']['retention_accounting'] = arithmetic
    record('retention whole-job wall-clock', rows, {'displayed_rows': [
        ['20 COMPLETED jobs', f'{min(hours):.2f}–{max(hours):.2f} h',
         f'mean {sum(hours) / len(hours):.2f} h', arithmetic['formula'], arithmetic['scope']]]})


def main():
    """Regenerate report-only derived artifacts and an exhaustive numeric ledger."""
    OUT.mkdir(exist_ok=True)
    TABLES.mkdir(exist_ok=True)
    main_figures()
    loss_curves()
    training_curves()
    for f, k, c, form in [(14, 2, 'own_original', 'membership'), (15, 2, 'same_run_neighbours', 'membership')] + [(16, k, 'original_v1_train', 'occurrence_frequency') for k in [2, 3, 4, 5]] + [(17, k, 'original_v1_train', 'membership') for k in [2, 3]]:
        distributions(f, k, c, form)
    contrast_tables()
    retention_tables()
    retention_accounting()
    backbone = BACKBONE['load'](read, ROOT, DATA)
    BACKBONE['configuration_table'](backbone, TABLES, record)
    BACKBONE['supplement_tables'](backbone, table, record, DATA)
    BACKBONE['conclusion_table'](ROOT, table, DATA)
    BACKBONE['ledger'](backbone, ROOT, DATA, LEDGER)
    COHORT['render'](ROOT, read, DATA, table, record, TABLES)
    decomposition()
    exposure_and_losses()
    slurm_accounting()
    checkpoint_tables()
    consistency_threshold_table()
    own_prompt_success()
    required_evaluations()
    diagnostic_tables()
    judge_tables()
    paired_transitions()
    sample_generations()
    compact_generation()
    prompt_completions()
    (OUT / 'numbers.json').write_text(json.dumps(DATA, indent=2, allow_nan=False) + '\n')
    lines = ['# Generated display-number ledger', '', 'All source lines include the CSV header as line 1. Input SHA-256 digests and unrounded figure cells are in `figures/numbers.json`.', '', '| Display / claim | Values (named columns) | Source file and row |', '|---|---|---|']
    lines.insert(4, 'Display authorities: Table 2 (`tab:required`), required evaluations; Table 3 (`tab:repro`), replication status; Supplement B.2 (`tab:targets`), the fuller target-accounting table. The compact three-decimal source is retained for reproducibility and is not included in either PDF.' + '\n')
    lines += ['| ' + ' | '.join((str(v).replace('|', ' / ').replace('\n', ' ') for v in r)) + ' |' for r in LEDGER]
    (OUT.parent / 'display_claims.md').write_text('\n'.join(lines) + '\n')
    print(f"Rendered {len(list(OUT.glob('*.pdf')))} vector PDFs; {len(list(TABLES.glob('*.tex')))} tables; numeric ledger written.")
    print(json.dumps(DATA['arithmetic'], indent=2))
if __name__ == '__main__':
    main()
