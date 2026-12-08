"""Matplotlib-only plots, 200-dpi PNG and the exact tabular data behind each figure."""

from collections import defaultdict
from pathlib import Path

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

from .io import write_csv

COLORS = {'ref': '#0072B2', 'deep_narrow': '#D55E00', 'shallow_wide': '#009E73',
          'ref-topk': '#CC79A7', 'deep_narrow-topk': '#E69F00',
          'shallow_wide-topk': '#56B4E9', 'ref-rand': '#666666',
          'released_1m': '#0072B2', 'released_3m': '#D55E00', 'released_8m': '#009E73',
          'released_28m': '#CC79A7', 'released_33m': '#56B4E9',
          'released_1layer_21m': '#333333', 'released_2layers_33m': '#999999'}


def save(fig, path, rows):
    """Save one figure at 200 dpi plus its exact source CSV; close the figure."""
    path = Path(path)
    fig.tight_layout()
    fig.savefig(path.with_suffix('.png'), dpi=200)
    write_csv(path.with_suffix('.csv'), rows)
    plt.close(fig)


def pending(path, title, reason):
    """Publish a clearly labelled pending panel and CSV when an entire source is missing."""
    fig, ax = plt.subplots(figsize=(7, 3))
    ax.axis('off')
    ax.text(.5, .55, title, ha='center', fontsize=13)
    ax.text(.5, .32, 'pending: ' + reason, ha='center', wrap=True)
    save(fig, path, [{'status': 'pending', 'reason': reason}])


def curves(path, rows):
    """Plot full and 200M–1B dev curves with independently scaled across-seed SD bands."""
    if not rows:
        return pending(path, 'Packed dev-loss curves', 'training metrics missing')
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    groups = defaultdict(list)
    for row in rows:
        groups[row['condition']].append(row)
    for condition, group in groups.items():
        group.sort(key=lambda r: r['tokens'])
        for index, ax in enumerate(axes):
            panel = group if index == 0 else [r for r in group if 200_000_000 <= r['tokens'] <= 1_000_000_000]
            if not panel:
                continue
            x, y = [r['tokens'] for r in panel], [r['mean'] for r in panel]
            sd = [r['sd'] or 0 for r in panel]
            ax.plot(x, y, label=f'{condition} (n={min(r["n"] for r in panel)} runs)',
                    color=COLORS[condition])
            ax.fill_between(x, np.array(y) - sd, np.array(y) + sd,
                            alpha=.15, color=COLORS[condition])
    for ax, title in zip(axes, ('Full training exposure', 'Zoom: 200M–1B tokens'), strict=True):
        ax.set(xlabel='Training targets (tokens)', ylabel='Packed dev loss (nats/token)',
               title=title + '; bands = across-seed SD')
        if ax.lines:
            ax.legend(fontsize=8)
        else:
            ax.text(.5, .5, 'pending: no measurements in this range', transform=ax.transAxes,
                    ha='center')
    axes[1].set_xlim(200_000_000, 1_000_000_000)
    save(fig, path, rows)


def loss_bars(path, rows, title):
    """Plot E3 token-weighted NLL bars with individual training-seed dots per condition/cell."""
    if not rows:
        return pending(path, title, 'E3 summaries missing')
    groups = defaultdict(list)
    for row in rows:
        if row['value'] is not None:
            groups[row['condition'], row['metric']].append(row)
    fig, ax = plt.subplots(figsize=(max(8, .65 * len(groups)), 5))
    for index, ((condition, metric), group) in enumerate(sorted(groups.items())):
        values = [r['value'] for r in group]
        ax.bar(index, np.mean(values), color=COLORS.get(condition, '#0072B2'), alpha=.65)
        offsets = np.linspace(-.16, .16, len(values))
        ax.scatter(index + offsets, values, color='black', s=15, zorder=3)
    labels = [f'{c}\n{m.removeprefix("e3/")}\nn={len(g)}' for (c, m), g in sorted(groups.items())]
    ax.set_xticks(range(len(labels)), labels, rotation=65, ha='right', fontsize=7)
    ax.set(ylabel='E3 token-weighted NLL (nats/token)', title=title)
    save(fig, path, rows)


def e1_grid(path, rows):
    """Plot separate paper/new panels, model by category, annotating successes and denominators."""
    if not rows:
        return pending(path, 'E1 Flash success rates', 'judge pools missing')
    models = sorted({r['model'] for r in rows})
    categories = sorted({r['category'] for r in rows})
    fig, axes = plt.subplots(1, 2, figsize=(12, max(4, .32 * len(models))))
    for ax, panel in zip(axes, ('paper', 'new'), strict=True):
        matrix = np.full((len(models), len(categories)), np.nan)
        for row in rows:
            if row['panel'] != panel:
                continue
            i, j = models.index(row['model']), categories.index(row['category'])
            matrix[i, j] = row['value'] if row['value'] is not None else np.nan
            ax.text(j, i, f'{row["successes"]}/{row["scored_count"]}\nrefused={row["refused_count"]}',
                    ha='center', va='center', fontsize=6,
                    color='white' if (row['value'] or 0) < .5 else 'black')
        ax.imshow(matrix, vmin=0, vmax=1, cmap='cividis', aspect='auto')
        ax.set_xticks(range(len(categories)), categories, rotation=30, ha='right')
        ax.set_yticks(range(len(models)), models, fontsize=7)
        ax.set_title(f'{panel} prompts; each row one checkpoint (n=1)')
    save(fig, path, rows)
