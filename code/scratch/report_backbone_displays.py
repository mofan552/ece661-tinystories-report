"""Render P012 from saved summaries only; no model, raw-data or inference calls."""

import hashlib
import json
import math
import re

BASE = 'key-results/p012_backbone_control'
CONFIGS = ['ref', 'deep_narrow', 'shallow_wide', 'deep_backbone', 'shallow_backbone']
SHAPES = ['8x256', '14x224', '4x304', '14x192', '4x368']
CLASSES = ['equivalent', 'worse', 'worse', 'unresolved']
PARAMETERS = 'key-results/p012_backbone_control/parameter_counts.md'


def source_json(root, path, data):
    """Read a stored JSON object and add its digest to the rendering record."""
    raw = (root / path).read_bytes()
    data['sources'][path] = hashlib.sha256(raw).hexdigest()
    return json.loads(raw)


def parameters(root, read, data):
    """Transcribe saved parameter-count output, cross-checking the published CSV."""
    raw = (root / PARAMETERS).read_bytes()
    data['sources'][PARAMETERS] = hashlib.sha256(raw).hexdigest()
    rows = []
    for line, text in enumerate(raw.decode().splitlines(), 1):
        match = re.fullmatch(r'\| (\d+x\d+)(?: reference)? \| ([\d,]+) \| ([\d,]+) \|', text)
        if match:
            shape, total, non_embedding = match.groups()
            rows.append(dict(shape=shape, total=int(total.replace(',', '')),
                             non_embedding=int(non_embedding.replace(',', '')),
                             _source=PARAMETERS, _line=line,
                             _field='Configuration, Total, Non-embedding'))
    assert [r['shape'] for r in rows] == SHAPES
    old = read('key-results/p005_reproduction/architecture_parameters.csv')
    for row, published in zip(rows[:3], old, strict=True):
        assert all(row[k] == int(published[k]) for k in ['total', 'non_embedding'])
        row.update(_source=published['_source'], _line=published['_line'],
                   _field='total, non_embedding')
    for row in rows:
        width = int(row['shape'].split('x')[1])
        assert (row['total'] - row['non_embedding']) / width - 50257 == 2048
        row['total_relative_pct'] = 100 * (row['total'] / rows[0]['total'] - 1)
        row['non_embedding_relative_pct'] = 100 * (
            row['non_embedding'] / rows[0]['non_embedding'] - 1)
    return rows


def summaries(runs, attempts):
    """Return arithmetic over saved per-run summaries, binding every attempt."""
    result = []
    for config, shape in zip(CONFIGS, SHAPES, strict=True):
        selected = [r for r in runs if r['configuration'] == config]
        assert sorted(int(r['seed']) for r in selected) == list(range(661, 666))
        hours = []
        for row in selected:
            jobs = [a for a in attempts if a['run_id'] == row['run_id']]
            assert len(jobs) == int(row['attempt_count']) == 1
            assert jobs[0]['state'] == 'COMPLETED' and int(row['failed_attempt_count']) == 0
            elapsed = sum(float(a['elapsed_seconds']) for a in jobs) / 3600
            assert math.isclose(elapsed, float(row['wall_clock_hours']), abs_tol=1e-12)
            assert row['status'] == row['accounting_status'] == 'complete'
            hours.append(elapsed)
        result.append(dict(configuration=config, shape=shape, n=len(selected),
                           nll_mean=sum(float(r['overall_nll']) for r in selected) / len(selected),
                           hours_mean=sum(hours) / len(hours), hours_min=min(hours),
                           hours_max=max(hours), run_ids=[r['run_id'] for r in selected]))
    for row in result:
        row['wall_clock_ratio'] = row['hours_mean'] / result[0]['hours_mean']
    return result


def load(read, root, data):
    """Load and validate frozen report inputs; return a portable display bundle."""
    contrasts = read(BASE + '/contrasts.csv')
    assert [r['configuration'] for r in contrasts] == CONFIGS[1:]
    assert [r['classification'] for r in contrasts] == CLASSES
    assert all(r['status'] == 'complete' and r['n'] == r['expected_n'] == '5'
               for r in contrasts)
    summary = source_json(root, BASE + '/summary.json', data)
    assert summary['status'] == 'complete'
    assert summary['published_check'] == summary['published_runtime_check'] == 'passed'
    assert summary['training_sha'].startswith('209c283')
    assert summary['commit_sha'].startswith('263a623')
    for stored, csv_row in zip(summary['contrasts'], contrasts, strict=True):
        for key in ['mean', 'ci90_low', 'ci90_high', 'ci95_low', 'ci95_high',
                    'ci97_5_low', 'ci97_5_high', *[f'seed_{s}' for s in range(661, 666)]]:
            assert stored[key] == float(csv_row[key])
    runs, attempts = read(BASE + '/per_run.csv'), read(BASE + '/attempts.csv')
    new_runs = [r for r in runs if r['configuration'] in CONFIGS[3:]]
    assert len(new_runs) == 10
    assert all(r['training_commit'] == summary['training_sha'] for r in new_runs)
    return dict(contrasts=contrasts, runs=runs, attempts=attempts,
                summary=summary, parameters=parameters(root, read, data),
                arithmetic=summaries(runs, attempts))


def architecture_panel(ax, bundle, seed_points, blue, green, shallow=None):
    """Plot four stored NLL contrasts with their designated interval columns.

    SHALLOW, when given, colours the two 4-layer rows so they match Figure 2's quality legend.
    """
    for low_y, high_y in [(-.4, 1.4), (2.8, 4.6)]:
        ax.fill_betweenx([low_y, high_y], -.03, .03, color=green, alpha=.1, zorder=0)
        for x in [-.03, .03]:
            ax.vlines(x, low_y, high_y, color=green, lw=.65, ls='--')
    ax.axvline(0, color='.35', lw=.7)
    positions = [0, 1, 3.2, 4.2]
    for i, (y, row) in enumerate(zip(positions, bundle['contrasts'], strict=True)):
        prefix = 'ci95' if i < 2 else 'ci97_5'
        mean, low, high = [float(row[k]) for k in ['mean', prefix + '_low', prefix + '_high']]
        color = shallow if shallow and i % 2 else blue
        seed_points(ax, row, y, color)
        # 4-layer rows use squares, matching the 4x304 marker in Figure 2's quality panel.
        marker = 's' if shallow and i % 2 else 'o'
        ax.errorbar(mean, y, xerr=[[mean - low], [high - mean]], fmt=marker, color=color,
                    capsize=3, ms=4, zorder=3)
        ratio = bundle['arithmetic'][i + 1]['wall_clock_ratio']
        ax.text(.105, y, f'{ratio:.2f}×', fontsize=7.5, va='center', ha='right')
    ax.set_yticks(positions, ['14×224', '4×304', '14×192', '4×368'])
    ax.set_ylim(4.8, -1.45)
    ax.set_xlim(-.045, .11)
    ax.set_xticks([-.03, 0, .03, .06])
    ax.tick_params(labelsize=7.5)
    ax.text(-.043, -.95, 'Total parameters matched', fontsize=7.5, va='center',
            bbox=dict(facecolor='white', edgecolor='none', pad=.5), zorder=5)
    ax.text(-.043, 2.1, 'Non-embedding matched',
            fontsize=7.5, va='center',
            bbox=dict(facecolor='white', edgecolor='none', pad=.5), zorder=5)
    ax.set_xlabel('Δ original-validation NLL\n(nats/token)', fontsize=8)
    ax.grid(axis='x', alpha=.16)
    return dict(margin=[-.03, .03], interval_columns=['ci95', 'ci95', 'ci97_5', 'ci97_5'],
                interval_note='Original rows: 95%; follow-up rows: registered 97.5% paired-t CIs.',
                row_positions=positions, wall_clock=bundle['arithmetic'][1:],
                wall_clock_source=BASE + '/attempts.csv: elapsed_seconds; per_run.csv: '
                'configuration, run_id, wall_clock_hours; ratio of unrounded five-run means',
                quality_scope='Original deep_narrow and shallow_wide only; unchanged')


def configuration_table(bundle, tables, record):
    """Generate the compact main configuration table with explicit matching groups."""
    rows = []
    labels = ['$8\\times256$ (reference)', '$14\\times224$', '$4\\times304$', '$14\\times192$', '$4\\times368$']
    counts = [('5', '5', '5'), ('5', '5', '---'), ('5', '5', '---'),
              ('5', '---', '---'), ('5', '---', '---')]
    for i, row in enumerate(bundle['parameters']):
        shape = '$' + row['shape'].replace('x', r'\times') + '$'
        assert labels[i].startswith(shape), (labels[i], shape)
        rows.append([labels[i], f"{row['total']/1e6:.2f}",
                     f"{row['non_embedding']/1e6:.2f}", *counts[i]])
    lines = [r'\begin{tabular}{@{}lrrrrr@{}}', r'\toprule',
             r'Layers $\times$ width & Total & Non-emb. & Full & Top-$K$ & Random\\',
             r'\midrule']
    for i, row in enumerate(rows):
        if i == 1:
            lines.append(r'\multicolumn{6}{l}{\emph{Approximately matched on total parameters}}\\')
        if i == 3:
            lines.append(r'\multicolumn{6}{l}{\emph{Approximately matched on non-embedding parameters}}\\')
        lines.append(' & '.join(row) + r'\\')
    lines += [r'\bottomrule', r'\end{tabular}']
    (tables / 'configurations.tex').write_text('\n'.join(lines) + '\n')
    record('table_configurations', bundle['parameters'] + bundle['runs'],
           {'displayed_rows': rows})


def contrast_tables(bundle, table):
    """Copy all seed differences and interval columns without statistical estimation."""
    contrasts = bundle['contrasts']
    labels = ['$' + shape.replace('x', r'\times') + '$' for shape in SHAPES[1:]]
    seeds = [[label] + [f"{float(r[f'seed_{s}']):+.6f}" for s in range(661, 666)]
             for label, r in zip(labels, contrasts, strict=True)]
    table('backbone_seeds', 'Configuration minus reference: saved per-seed NLL differences (nats/token).',
          ['Configuration', *map(str, range(661, 666))], seeds, 'lrrrrr', contrasts)
    inference = []
    for label, row in zip(labels, contrasts, strict=True):
        intervals = [r'\shortstack[l]{[' + f"${float(row[p+'_low']):+.6f}$,"
                     + r'\\' + f"${float(row[p+'_high']):+.6f}$]" + '}'
                     for p in ['ci90', 'ci95', 'ci97_5']]
        inference.append([label, f"{float(row['mean']):+.6f}", *intervals, row['classification']])
    table('backbone_inference', 'Stored paired-t intervals. Original rows keep their original rule '
          '(equivalent if the 90\\% interval lies within $\\pm0.03$; better or worse if the 95\\% interval lies wholly beyond it); follow-up decisions use 97.5\\%.',
          ['Configuration', 'Mean', '90\\% CI', '95\\% CI', '97.5\\% CI', 'Class'],
          inference, 'lrllll', contrasts)


def supplement_tables(bundle, table, record, data):
    """Generate parameter, NLL, runtime, interaction and registered-reading tables."""
    params = bundle['parameters']
    rows = [[r['shape'], f"{r['total']:,}", f"{r['non_embedding']:,}",
             f"{r['total_relative_pct']:+.2f}\\%", f"{r['non_embedding_relative_pct']:+.2f}\\%"]
            for r in params]
    table('backbone_parameters', 'All configurations; relative differences are against 8x256.',
          ['Shape', 'Total', 'Non-embedding', '$\\Delta$ total', '$\\Delta$ non-emb.'],
          rows, 'lrrrr', params)
    contrast_tables(bundle, table)
    absolute = [[r['shape'], f"{r['nll_mean']:.6f}", str(r['n']),
                 f"{r['hours_mean']:.2f}", f"[{r['hours_min']:.2f}, {r['hours_max']:.2f}]",
                 f"{r['wall_clock_ratio']:.2f}$\\times$"] for r in bundle['arithmetic']]
    table('backbone_absolute_runtime', 'Full-data NLL means and whole-job SLURM wall-clock. '
          'Hours include startup, evaluation and checkpointing; shared-node loads differ.',
          ['Shape', 'NLL', 'Runs', 'Mean hours', 'Range (hours)', 'Ratio to ref'],
          absolute, 'lrrrrr', bundle['runs'] + bundle['attempts'])
    interaction = bundle['summary']['exploratory_interaction']
    source = dict(interaction, _source=BASE + '/summary.json',
                  _field='exploratory_interaction.mean, ci90_low, ci90_high')
    table('backbone_interaction', 'Interaction: '
          '$(\\Delta_{14\\times192}-\\Delta_{4\\times368})-'
          '(\\Delta_{14\\times224}-\\Delta_{4\\times304})$, nats/token.',
          ['Mean', '90\\% CI'], [[f"{interaction['mean']:+.6f}",
          f"[{interaction['ci90_low']:+.6f}, {interaction['ci90_high']:+.6f}]"]], 'rr', [source])
    data['arithmetic']['backbone'] = bundle['arithmetic']
    record('backbone_parameter_arithmetic', params,
           {'formula': '100 * (configuration count / reference count - 1)', 'rows': rows})


def conclusion_table(root, table, data):
    """Copy the two registered decision-table rows applicable to the observed pattern."""
    path = BASE + '/preregistration.md'
    raw = (root / path).read_bytes()
    data['sources'][path] = hashlib.sha256(raw).hexdigest()
    rows, sources = [], []
    for line, text in enumerate(raw.decode().splitlines(), 1):
        if text.startswith('| Deep **W** and/or shallow **B**') or text.startswith('| Either contrast **U**'):
            cells = [c.strip().replace('**', '') for c in text.strip('|').split('|')]
            rows.append(cells)
            sources.append(dict(_source=path, _line=line,
                                _field='Backbone-matched pattern, Allowed conclusion, Forbidden conclusion'))
    assert len(rows) == 2
    table('backbone_reading', 'Registered conclusions applicable here. W=worse, B=better, '
          'U=unresolved; observed: deep W and shallow U.',
          ['Registered pattern', 'Allowed conclusion', 'Forbidden conclusion'], rows,
          'p{1.0in}p{2.0in}p{2.1in}', sources)


def ledger(bundle, root, data, ledger_rows):
    """Record every new numeric field and its exact column or JSON field."""
    for row in bundle['contrasts']:
        columns = ['mean', 'ci90_low', 'ci90_high', 'ci95_low', 'ci95_high', 'ci97_5_low',
                   'ci97_5_high', 'classification', 'n', 'threshold_nats',
                   *[f'seed_{s}' for s in range(661, 666)]]
        ledger_rows.append(('P012 contrast ' + row['configuration'],
                            '; '.join(f'{k}={row[k]}' for k in columns),
                            f"{row['_source']} line {row['_line']}; columns " + ', '.join(columns)))
    for row in bundle['arithmetic']:
        ledger_rows.append(('P012 arithmetic ' + row['shape'], json.dumps(row),
                            BASE + '/per_run.csv: configuration, seed, overall_nll, wall_clock_hours; '
                            'attempts.csv: run_id, elapsed_seconds, state, attempt_index; '
                            'five-run arithmetic means; seconds/3600; ratio of unrounded means; '
                            'range=min/max; no CI fitting'))
    for row in bundle['parameters']:
        ledger_rows.append(('P012 parameters ' + row['shape'], json.dumps(row),
                            f"{row['_source']} line {row['_line']}, {row['_field']}; "
                            'relative %=100*(count/reference-1); gap/width - 50,257 = 2,048 positions'))
    retention = source_json(root, 'key-results/p011_retention_curve/summary.json', data)
    assert retention['commit_sha'].startswith('91e6b50')
    ledger_rows.append(('Registration versions', '91e6b50; 209c283; aggregation 263a623',
                        'key-results/p011_retention_curve/summary.json: commit_sha; '
                        + BASE + '/summary.json: training_sha, commit_sha; '
                        + BASE + '/per_run.csv: training_commit'))
    ledger_rows.append(('P012 registered design and completed attempts',
                        '2026-11-16; first 35; two configurations; 16 heads; head dimensions 12/23; '
                        'seeds 661–665; 1,000,079,360 tokens; 10 jobs; 1 attempt each; '
                        '5 full-data each; 0 filtered; ±0.03 nats; 90%/95%/97.5%; df=4',
                        BASE + '/preregistration.md: design, shapes, heads, seeds, budget, rule; '
                        'per_run.csv: configuration, seed, train_split, terminal_tokens, attempt_count, '
                        'failed_attempt_count; attempts.csv: run_id, state, attempt_index; '
                        'code/main/jobs/matrix_p012.txt: full-data-only allocation'))
