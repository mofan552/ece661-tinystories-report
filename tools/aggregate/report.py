"""Tables and provenance summaries for the aggregate results."""

import json
import os

from .context import filtering_exposure
from .io import checked, provenance_block, read_json, write_csv
from .judges import WORDING, read_pool
from .losses import (
    ARCHES,
    CONDITIONS,
    build_contrasts,
    condition_summaries,
    curve_summary,
    load_losses,
    metric_name,
)
from .overlap import load_overlap, plot_overlap
from .plots import COLORS, curves, e1_grid, loss_bars, pending
from .runtime import runtime_note, runtime_outputs

METHODS = """Training-run unit: n=5 seeds (661–665) per condition; every seed value/difference is in
per_run.csv, condition_summary.csv and contrasts.csv. Released checkpoints: n=1 each, descriptive
only; 1Layer-21M and 2Layers-33M form a separate family, GPT2-XL is E1-only.

Prespecification: paired df=4 t intervals and never pooling seeds into Fig 15 neighbours were
fixed in design C7 before any output. The +/-0.03-nat practical threshold was fixed in
notes/planning/main_run_plan_v1.md before the main runs. E3 story/target groups and independent
512-token context policy were fixed in design E3/C8 before any E3 result. Holm families were
written on 2026-11-09 AFTER training-time losses and some E3 values had been seen. Their
confirmatory label refers to the amended plan, not prospective preregistration. Everything
outside those families is exploratory. P006: four two-sided tests (two architectures minus ref,
packed val and E3 overall); P007: two tests (ref-topk minus ref-rand, the two story strata).
Familywise alpha=.05, Holm within family, keeping pending slots. 95% intervals are pointwise,
unadjusted. Approximate normality of five independent seed differences is assumed. Practical
classification is pointwise (TOST not multiplicity-adjusted): meaningful increase/decrease
requires the entire 95% interval beyond +0.03/-0.03; practical equivalence requires the
90% interval strictly within +/-0.03 (TOST alpha=.05). Otherwise it is inconclusive.

Pairing: P006 architectures do not share weights. train.py Trainer creates a separate
 torch.Generator().manual_seed(seed); training_utils.sample_batch draws starts exclusively
from that generator. main_ref/deep_narrow/shallow_wide.yaml share train_split, sequence_length,
micro_batch and batch_tokens; optimizer_step consumes the same number of generator draws.
Thus same-seed P006 runs share sampled data order, independently of model initialization.
P007 vs P006 same-architecture initial weights: the run-plan records Duke
runs/verify-init-5d5d10f/init_pairing.json ALL_MATCH, not independently re-read in 5d.

Metric definitions: packed_val_loss and packed_dev_loss use training-time packed contexts.
E3 is token-weighted mean natural-log NLL over independent val stories, first 512 tokens,
first token excluded; it is never combined with packed val loss. Targets are scored once;
EOS and unseen-in-train targets remain separate. Empty strata are undefined, never zero NLL.
The val set overlaps the training-time evaluation population; these are not independent
replications. Common-only/rare-containing membership uses full untruncated stories.

Architecture claims concern these configurations under the shared recipe at the loaded
training exposure reported below;
parameter matching does not imply identical compute or individually optimized architectures.
Filtering: topk - rand estimates this filtering policy's effect; vocabulary and selected
content are confounded. rand - full is data reduction plus repetition. One random subset
per seed mixes subset and training variability. Overall E3 topk-rand is descriptive; a claim
of a different common/rare effect requires the within-seed difference-in-differences row.

All E2 metrics and histogram normalization are first computed within a run, preserving
corpus, decoding, sample track, role and overlap form. Never pool seeds into a Fig15
neighbour set. Curve bands are across-seed SD. Bars show seed dots and actual n.
"""


def markdown_table(rows, fields):
    """Render selected scalar fields as a compact Markdown table; return text."""
    lines = ['| ' + ' | '.join(fields) + ' |', '|' + '|'.join('---' for _ in fields) + '|']
    for row in rows:
        values = []
        for key in fields:
            value = row.get(key)
            values.append(f'{value:.6g}' if isinstance(value, float) else str(value))
        lines.append('| ' + ' | '.join(values) + ' |')
    return '\n'.join(lines) + '\n'


def parameter_counts():
    """Use arch_report on meta tensors for exact structural counts, with no stored weights."""
    import torch

    from tinystories.arch_report import ARCHITECTURES, architecture_report

    with torch.device('meta'):
        return [architecture_report(name, *dims) for name, dims in ARCHITECTURES.items()]


def loss_figures(directory, rows, curve_rows, conditions, vocab=False):
    """Write loss/curve figures and their CSVs for one comparison family."""
    subset = [r for r in rows if r['condition'] in conditions]
    curves(directory / 'dev_loss_curves', curve_summary(curve_rows, conditions))
    loss_bars(directory / 'e3_overall', [r for r in subset if r['metric'] == metric_name()],
              'E3 overall; seed dots, descriptive')
    if vocab:
        focus = [r for r in subset if r['condition'] in ('ref', 'ref-rand', 'ref-topk')]
        loss_bars(directory / 'e3_story_groups', [r for r in focus if r['metric'] in
                  [metric_name(s) for s in ('common_only', 'rare_containing')]],
                  'E3 story groups; seed dots')
        targets = ('common', 'rare_observed', 'unseen_in_train', 'eos')
        loss_bars(directory / 'e3_target_groups', [r for r in focus if r['metric'] in
                  [metric_name('all', t) for t in targets]], 'E3 target-token groups; seed dots')
        for story in ('common_only', 'rare_containing'):
            loss_bars(directory / f'e3_{story}_targets', [r for r in focus if r['metric'] in
                      [metric_name(story, t) for t in targets]],
                      f'E3 target decomposition within {story}; empty strata undefined')


def loss_outputs(out, rows, curve_rows, contrasts, judge_rows):
    """Write P006/P007 loss and judge tables, per-seed summaries and plots."""
    for family, conditions in (('p006_architecture', ARCHES), ('p007_vocab_filtering', CONDITIONS)):
        directory = out / family
        directory.mkdir(parents=True, exist_ok=True)
        subset = [r for r in rows if r['condition'] in conditions]
        write_csv(directory / 'per_run.csv', subset + [r for r in judge_rows if r['condition'] in conditions])
        write_csv(directory / 'condition_summary.csv', condition_summaries(subset + [r for r in judge_rows if r['condition'] in conditions]))
        selected = [r for r in contrasts if r['family'] == ('P006' if family.startswith('p006') else 'P007')
                    or (r['analysis'] == 'exploratory' and r['left'] in conditions
                        and (family.startswith('p007') or r['right'] == 'ref'))]
        write_csv(directory / 'contrasts.csv', selected)
        loss_figures(directory, rows, curve_rows, conditions, family.startswith('p007'))


def judge_outputs(directory, pools):
    """Export primary estimates, audits, reliability and model sensitivity as distinct tables."""
    rows = [r for p in pools for r in p['rows']]
    write_csv(directory / 'judge_primary.csv', rows)
    write_csv(directory / 'judge_audited_means.csv', [r for p in pools for r in p['audit_rows']])
    write_csv(directory / 'judge_full_pool_effects.csv', [{'task': p['status']['task'],
              'cohort': p['status']['cohort'], **r} for p in pools for r in p['full_pool_effects']])
    for filename, key in (('judge_reliability', 'reliability'), ('judge_sensitive', 'effects'),
                          ('judge_sensitivities', 'sensitivities')):
        write_csv(directory / f'{filename}.csv', [{'task': p['status']['task'],
                   'cohort': p['status']['cohort'], **r} for p in pools for r in p[key]])
    write_csv(directory / 'judge_status.csv', [p['status'] for p in pools])
    failures = [r | {'task': p['status']['task'], 'cohort': p['status']['cohort']}
                for p in pools for r in p['failures']]
    (directory / 'judge_failure_examples.json').write_text(json.dumps(failures, indent=2) + '\n')
    e1_grid(directory / 'e1_success_grid', [r for r in rows if r['task'] == 'e1'])
    c9 = [r for r in rows if r['task'] == 'c9']
    write_csv(directory / 'c9_dimension_means.csv', c9)
    if c9:
        c9_figure(directory, c9)
    else:
        pending(directory / 'c9_dimension_means', 'C9 dual-protocol dimension means', 'judge pools missing')
    return rows


def c9_figure(directory, rows):
    """Draw C9 means (1–10) with refused/scored denominators attached to source CSV."""
    import matplotlib.pyplot as plt

    from .plots import save

    models = sorted({r['model'] for r in rows})
    fig, ax = plt.subplots(figsize=(10, 5))
    metrics = sorted({r['metric'] for r in rows})
    for i, metric in enumerate(metrics):
        group = [r for r in rows if r['metric'] == metric and r['value'] is not None]
        ax.scatter([models.index(r['model']) + (i - 1.5) * .12 for r in group],
                   [r['value'] for r in group], marker=('o', 's', '^', 'D')[i],
                   c=[COLORS.get(r['condition'], '#333333') for r in group],
                   label=metric.rsplit('/', 1)[-1])
    ax.set_xticks(range(len(models)), models, rotation=55, ha='right', fontsize=7)
    ax.set(ylim=(1, 10), ylabel='Dual-protocol score (1–10)',
           title='C9: replicates → prompts → run; n=1 checkpoint per point')
    ax.legend()
    save(fig, directory / 'c9_dimension_means', rows)


def build(root, spec, out):
    """Build all independent sections read-only from frozen inputs; return status rows."""
    provenance = []
    for name in ('p005_reproduction', 'p006_architecture', 'p007_vocab_filtering'):
        from .io import safe_output
        safe_output(root, out / name)
    if '_manifest' in spec:
        checked(root, spec['_manifest'], provenance)
    rows, curve_rows, metadata = load_losses(root, spec, provenance)
    aux = {name: checked(root, entry, provenance) for name, entry in spec.get('auxiliary', {}).items()}
    pools = [read_pool(root, p, provenance) for p in spec['judges']]
    overlap_rows, histograms, overlap_status = load_overlap(root, spec['overlap'], provenance)
    directory = out / 'p005_reproduction'
    directory.mkdir(parents=True, exist_ok=True)
    judge_rows = judge_outputs(directory, pools)
    contrasts = build_contrasts(rows)
    from .judges import judge_effects
    contrasts.extend(judge_effects(judge_rows, judge_rows))
    # Primary contrasts are not audit effects; retain only primary statistics here.
    for row in contrasts:
        if row['metric'].startswith(('c9/', 'e1/')):
            for key in ('audit_effect', 'flash_effect', 'judge_sensitive'):
                row.pop(key, None)
    loss_outputs(out, rows, curve_rows, contrasts, judge_rows)
    write_csv(directory / 'released_vs_ours.csv', rows)
    write_csv(directory / 'condition_summary.csv', condition_summaries(rows + judge_rows))
    write_csv(directory / 'overlap_per_run.csv', overlap_rows)
    write_csv(directory / 'overlap_condition_summary.csv', condition_summaries(overlap_rows))
    write_csv(directory / 'overlap_status.csv', overlap_status)
    plot_overlap(directory, histograms)
    counts = parameter_counts()
    write_csv(directory / 'architecture_parameters.csv', counts)
    write_csv(out / 'p007_vocab_filtering/filtering_exposure.csv', filtering_exposure(aux.get('filter_report')))
    deviations = deviation_table()
    write_csv(directory / 'reproduction_deviations.csv', deviations)
    write_summaries(out, rows, contrasts, pools, overlap_status, provenance, metadata, aux, counts, deviations)
    return [p['status'] for p in pools] + overlap_status


def deviation_table():
    """Return deviations explicitly derived from the binding design amendments."""
    return [{'component': k, 'reconstruction': v} for k, v in (
        ('E1', 'Greedy, 64 new tokens, EOS only; 7 TinyStories releases plus GPT2-XL; 35 ours'),
        ('E2 prefix/context', 'floor(.4 * whitespace words); 512-token ceiling; no prefix clipping; exclusions recorded'),
        ('E2 decoding', 'Greedy primary; temp1, top_k=0/top_p=1 sensitivity; fixed per-prompt seed'),
        ('E2 corpus', 'Original V1 paper reproduction separate from cleaned train/val and own-subset comparisons'),
        ('Overlap', 'Membership sets and clipped counts; undefined and zero-filled forms separate; exact Fig17'),
        ('C9', '50 beginnings x 3 draws, not 10; cap min(400,512-prefix); explicit plot score'),
        ('Judge amendment', 'Full Flash plus CLI Sonnet dual primary; Argon on disagreements; standalone judges and agy harness sensitivity'),
        ('Refusals', 'One refusal: use the other judge and flag; both refused: exclude with counts; adjudicator refusal separate'),
        ('Human validation', 'No human audit completed; inter-judge reliability is not human validity'),
        ('Contamination', 'Lexical screen: single-story >=12 words or >=30% six-word positions, or full normalized match'),
        ('Missing panels', 'Instruct models omitted; released shallow family separate; GPT2-XL E1 only'),
        ('Statistics timing', 'Holm families amended after losses and some E3 values were seen; remaining analyses exploratory'))]


def write_summaries(out, rows, contrasts, pools, overlap_status, provenance, metadata, aux, counts, deviations):
    """Write provenance-first summaries with complete/pending sections and caveated actual results."""
    common = METHODS + '\n' + markdown_table(counts, ['architecture', 'total', 'non_embedding'])
    if metadata:
        common += '\nTokenizer and E3 frozen context metadata: ' + json.dumps(metadata[0]['sources']['tokenizer']) + '\n'
    if aux.get('e3_provenance'):
        common += '\nE3 counts (released checkpoint source record): ' + json.dumps(
            next(iter(read_json(aux['e3_provenance'])['models'].values()))['counts']) + '\n'
    common += '\nFiltering exposure (raw report if present, otherwise attributed F3-F4):\n\n'
    common += markdown_table(filtering_exposure(aux.get('filter_report')),
                             ['split', 'seed', 'tokens', 'duplicate_excess_fraction', 'status'])
    common += ('\nOne random subset per seed mixes subset and training variability. '
               'Actual trained targets from loaded final-run records (also in per_run.csv):\n\n')
    common += markdown_table(training_exposure(rows), ['model', 'condition', 'seed', 'tokens'])
    common += runtime_note(pools)
    if not training_exposure(rows):
        common += '\nTraining exposure pending: no final-run records loaded.\n'
    if os.environ.get('TS_GIT_SHA'):
        common += '\nDeployed commit (job-launcher-supplied TS_GIT_SHA): ' + os.environ['TS_GIT_SHA'] + '\n'
    for name, family in (('p006_architecture', 'P006'), ('p007_vocab_filtering', 'P007'),
                         ('p005_reproduction', None)):
        selected = [r for r in contrasts if r['family'] == family] if family else []
        if family == 'P007':
            selected += [r for r in contrasts if r['metric'] == 'e3/story_interaction'
                         or (r['contrast'] == 'ref-topk - ref-rand' and r['metric'] == metric_name())]
        text = provenance_block(provenance) + f'# {name}\n\n' + common
        if selected:
            text += '\n' + markdown_table(selected, ['metric', 'contrast', 'analysis', 'n', 'status', 'mean', 'sd',
                        'ci95_low', 'ci95_high', 'ci90_low', 'ci90_high', 'p_holm',
                        'practical', 'practical_scope'])
        text += '\nJudge sections:\n\n' + markdown_table([p['status'] for p in pools],
                               ['task', 'cohort', 'status', 'audit_coverage_status',
                                'reliability_status', 'audit_status', 'item_count', 'refused_count'])
        text += '\nOverlap sections:\n\n' + markdown_table(overlap_status,
                                                            ['source', 'count', 'expected_count', 'status'])
        text += '\n' + WORDING + '\n'
        if family is None:
            text += '\n' + markdown_table(deviations, ['component', 'reconstruction'])
            text += '\nPrimary requires complete Flash and CLI Sonnet pools plus all triggered Argon adjudications. '
            text += 'Flash-only, CLI Sonnet-only and agy Sonnet are sensitivity outputs. Refusal/scored/item '
            text += 'denominators accompany every primary mean; audit effects and sign flags are in '
            text += 'judge_sensitive.csv. Independent full-pool Flash-only and CLI Sonnet-only '
            text += 'condition effects (each judge retains its own scored population) are in '
            text += 'judge_full_pool_effects.csv. Released-vs-ours results are descriptive only.\n'
        (out / name / 'summary.md').write_text(text)
        write_csv(out / name / 'provenance.csv', provenance)
        write_provenance(out / name / 'provenance.json', provenance, pools)
        runtime_outputs(out / name, pools)


def write_provenance(path, inputs, pools):
    """Write input checks and ordered runtime segments per pool/judge as machine-readable JSON."""
    from tinystories.io_utils import write_json

    write_json(path, {'inputs': inputs, 'judge_pools': [
        {k: pool['status'][k] for k in ('task', 'cohort')} |
        {'runtime_segments': pool.get('runtime_segments', {})} for pool in pools]})


def training_exposure(rows):
    """Return actual trained targets once per model from the loaded packed-loss final records."""
    models = {r['model']: {k: r[k] for k in ('model', 'condition', 'seed', 'tokens')}
              for r in rows if r['metric'].startswith('packed_') and 'tokens' in r}
    return [models[m] for m in sorted(models)]
