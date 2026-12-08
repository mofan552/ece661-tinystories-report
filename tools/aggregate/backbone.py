"""Duke-only backbone-control aggregation with synthetic-testable paired inference."""

import argparse
import json
import math
import os
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(ROOT / 'code/main') not in sys.path:
    sys.path.insert(0, str(ROOT / 'code/main'))

from tools.aggregate.backbone_accounting import WALL_NOTE  # noqa: E402
from tools.aggregate.backbone_inputs import CONFIGURATIONS, NEW, expected_runs, load_runs  # noqa: E402
from tools.aggregate.inference import SEEDS, paired, paired_interval  # noqa: E402
from tools.aggregate.io import safe_output, write_csv  # noqa: E402
from tools.aggregate.retention_metadata import finite_number  # noqa: E402

from tinystories.eval.overlap_io import require_duke  # noqa: E402
from tinystories.io_utils import atomic_file, file_info, write_json  # noqa: E402
from tinystories.paths import get_paths  # noqa: E402

PUBLISHED = {'deep_narrow': -.014, 'shallow_wide': .041}
PUBLISHED_CLASSES = {'deep_narrow': 'equivalent', 'shallow_wide': 'worse'}
PUBLISHED_HOURS = {'ref': 3.04, 'deep_narrow': 4.30, 'shallow_wide': 2.59}
NEW_RULE = '97.5% paired-t CI strictly inside, below, or above +/-0.03 nats'
OLD_RULE = 'published: 90% CI strictly inside +/-0.03; 95% CI wholly beyond a margin'


def classify(low, high, tolerance=.03):
    """Classify an ordered CI with strict margins; return unresolved for missing/touching CIs."""
    if low is None or high is None:
        return 'unresolved'
    if not all(math.isfinite(v) for v in (low, high, tolerance)) or low > high or tolerance <= 0:
        raise ValueError('Invalid classification interval or tolerance')
    if low > -tolerance and high < tolerance:
        return 'equivalent'
    if high < -tolerance:
        return 'better'
    if low > tolerance:
        return 'worse'
    return 'unresolved'


def seed_maps(rows):
    """Validate all 25 slots and return complete E3 values by configuration/seed."""
    expected = {r['run_id']: r for r in expected_runs()}
    maps, seen = {}, set()
    for row in rows:
        name = row['run_id']
        if name in seen or name not in expected or any(row[k] != expected[name][k]
                                            for k in ('configuration', 'seed', 'config', 'train_split')):
            raise ValueError(f'Duplicate or unexpected backbone row: {name}')
        seen.add(name)
        if row['evaluation_status'] == 'complete':
            value = finite_number(row['overall_nll'], 'overall_nll')
            maps.setdefault(row['configuration'], {})[row['seed']] = value
    if seen != expected.keys():
        raise ValueError('All 25 planned rows must be present, including pending runs')
    return maps


def with_intervals(effect):
    """Add the 97.5% paired-t interval while preserving every frozen paired-helper output."""
    low, high = paired_interval(effect, .975)
    return effect | {'ci97_5_low': low, 'ci97_5_high': high}


def assert_published(contrasts):
    """Assert the two completed historical E3 rounded means and published classifications."""
    rows = [r for r in contrasts if r['configuration'] in PUBLISHED]
    for row in rows:
        if row['status'] == 'complete' and round(row['mean'], 3) != PUBLISHED[row['configuration']]:
            raise AssertionError(f'Published P006 regression: {row["configuration"]} = {row["mean"]}')
        if (row['status'] == 'complete'
                and row['classification'] != PUBLISHED_CLASSES[row['configuration']]):
            raise AssertionError(f'Published P006 classification regression: {row["configuration"]}')
    return 'passed' if len(rows) == 2 and all(r['status'] == 'complete' for r in rows) else 'pending'


def assert_published_runtime(rows):
    """Assert the historical mean hours computed through the per-run accounting path."""
    status = 'passed'
    for name, published in PUBLISHED_HOURS.items():
        cohort = [r for r in rows if r['configuration'] == name]
        hours = [r.get('wall_clock_hours') for r in cohort]
        if len(hours) != 5 or any(h is None for h in hours):
            status = 'pending'
            continue
        mean = sum(finite_number(h, 'wall_clock_hours') for h in hours) / 5
        if round(mean, 2) != published:
            raise AssertionError(f'Published P010 runtime regression: {name} = {mean}')
    return status


def contrast_tables(rows):
    """Compute four reference contrasts and the within-seed matching-convention interaction."""
    maps, contrasts = seed_maps(rows), []
    old_classes = {'practically equivalent': 'equivalent', 'meaningful decrease': 'better',
                   'meaningful increase': 'worse', 'inconclusive': 'unresolved'}
    for name in list(CONFIGURATIONS)[1:]:
        effect = with_intervals(paired(maps.get(name, {}), maps.get('ref', {})))
        new = name in NEW
        decision = (classify(effect['ci97_5_low'], effect['ci97_5_high']) if new
                    else old_classes[effect['practical']])
        if new:
            for key in ('practical', 'practical_scope', 'point_estimate_class'):
                effect.pop(key, None)
            effect['interval'] = '90%/95% pointwise; 97.5% primary two-contrast family'
        contrasts.append({'configuration': name, 'contrast': f'{name} - ref', **effect,
            'analysis': 'primary follow-up' if new else 'published historical comparison',
            'classification': decision, 'classification_rule': NEW_RULE if new else OLD_RULE,
            'decision_confidence': .975 if new else None})
    differences = {r['configuration']: {s: r[f'seed_{s}'] for s in SEEDS
                                       if r[f'seed_{s}'] is not None} for r in contrasts}
    matched = [{s: differences[d][s] - differences[w][s] for s in SEEDS
                if s in differences[d] and s in differences[w]}
               for d, w in (NEW, ('deep_narrow', 'shallow_wide'))]
    interaction = paired(*matched)
    # The interaction has no registered practical-decision rule.
    for key in ('practical', 'threshold_nats', 'practical_scope', 'point_estimate_class'):
        interaction.pop(key, None)
    interaction.update(analysis='exploratory', interval='90% descriptive paired-t CI',
        contrast='(delta_deep_backbone - delta_shallow_backbone) - (delta_deep_narrow - delta_shallow_wide)')
    return contrasts, interaction, assert_published(contrasts)


def summarize(rows):
    """Return inference and unresolved evidence without dropping any planned training seed."""
    contrasts, interaction, published = contrast_tables(rows)
    runtime_check = assert_published_runtime(rows)
    return {'status': 'complete' if all(r['status'] == 'complete' for r in rows) else 'pending',
        'design': '2026-11-16 follow-up after analysis of the first 35 runs',
        'metric': 'E3 independent-story validation NLL, all/all/all marginal, nats/token',
        'threshold_nats': .03, 'evaluation_partition_k': 5598, 'published_check': published,
        'published_runtime_check': runtime_check,
        'primary_family': list(NEW), 'primary_rule': NEW_RULE, 'historical_rule': OLD_RULE,
        'wall_clock_note': WALL_NOTE, 'per_run': rows, 'contrasts': contrasts,
        'exploratory_interaction': interaction,
        'unresolved_runs': [r for r in rows if r['status'] != 'complete']}


def summary_text(summary):
    """Render intervals, decisions, exploratory interaction and pending inputs in plain text."""
    lines = ['# P012 backbone control', '', summary['design'] + '.', '',
        f'Status: {summary["status"]}. Published-value check: {summary["published_check"]}.',
        f'Published runtime check: {summary["published_runtime_check"]}.',
        summary['metric'] + '.', '',
        '| Configuration minus reference | Pairs | Mean | 90% CI | 95% CI | 97.5% CI | Classification |',
        '|---|---:|---:|---|---|---|---|']
    for row in summary['contrasts']:
        intervals = ' | '.join(f'[{row[f"ci{level}_low"]}, {row[f"ci{level}_high"]}]'
                               for level in ('90', '95', '97_5'))
        lines.append(f'| {row["configuration"]} | {row["n"]}/5 | {row["mean"]} | '
                     f'{intervals} | {row["classification"]} |')
    effect = summary['exploratory_interaction']
    lines += ['', f'New contrasts: {NEW_RULE}.', f'Existing contrasts: {OLD_RULE}.', '',
        f'Exploratory interaction: {effect["contrast"]}; n={effect["n"]}/5; mean={effect["mean"]}; '
        f'90% CI [{effect["ci90_low"]}, {effect["ci90_high"]}]. No confirmatory interaction claim.',
        '', WALL_NOTE, '', 'All 25 runs and per-seed differences are in per_run.csv and contrasts.csv.',
        'Every recorded attempt is in attempts.csv; unknown elapsed seconds are written as unknown.',
        'Judge grades and overlap values are separate descriptive outputs; this build does not compute them.']
    for row in summary['unresolved_runs']:
        lines.append(f'- {row["run_id"]}: {row["reason"]}; tokens={row["terminal_tokens"]}.')
    return '\n'.join(lines) + '\n'


def build(root, old_eval, new_eval, out, commit_sha, accounting_path,
          policy_path=None, historical_path=None, *, ledger_paths, training_sha):
    """Validate ledger/version-bound inputs and write six artifacts, publishing the manifest last."""
    if not isinstance(training_sha, str) or not re.fullmatch('[0-9a-f]{40}', training_sha):
        raise ValueError('Training SHA must be a full 40-character commit')
    policy_path = policy_path or ROOT / 'references/eval/e3_groups_v1.yaml'
    historical_path = historical_path or ROOT / 'verify/P010/slurm_training_accounting.md'
    policy = yaml.safe_load(policy_path.read_text())
    rows, provenance, contract = load_runs(root, old_eval, new_eval, ROOT, policy,
                                           accounting_path, historical_path, ledger_paths, training_sha)
    attempts = [attempt for row in rows for attempt in row.pop('attempts', [])]
    summary = summarize(rows)
    preregistration = ROOT / 'key-results/p012_backbone_control/preregistration.md'
    summary.update(commit_sha=commit_sha, training_sha=training_sha, attempts=attempts,
                   evaluation_contract=contract, provenance=provenance,
                   policy_file=file_info(policy_path), preregistration=file_info(preregistration))
    out.mkdir(parents=True, exist_ok=True)
    exported_attempts = [a | {'elapsed_seconds': a['elapsed_seconds']
                             if a['elapsed_seconds'] is not None else 'unknown'} for a in attempts]
    for name, data in (('per_run', rows), ('contrasts', summary['contrasts']),
                       ('attempts', exported_attempts)):
        with atomic_file(out / f'{name}.csv') as stream:
            write_csv(stream.name, data)
    write_json(out / 'summary.json', summary)
    with atomic_file(out / 'summary.md') as stream:
        stream.write(summary_text(summary))
    write_json(out / 'manifest.json', {'commit_sha': commit_sha, 'training_sha': training_sha,
        'status': summary['status'],
        'inputs': provenance, 'policy_file': file_info(policy_path),
        'preregistration': file_info(preregistration), 'outputs': {n: file_info(out / n) for n in
            ('per_run.csv', 'contrasts.csv', 'attempts.csv', 'summary.json', 'summary.md')}})
    return summary


def main(argv=None):
    """Preview by default; require a Duke compute allocation and explicit apply for real inputs."""
    parser = argparse.ArgumentParser(description=__doc__)
    root = get_paths().root
    parser.add_argument('--old-eval-root', type=Path, default=root / 'runs/eval-20261109-token-loss')
    parser.add_argument('--new-eval-root', type=Path, default=root / 'runs/eval-20261116-token-loss-p012')
    parser.add_argument('--accounting', type=Path, default=root / 'accounting/p012_training.psv')
    parser.add_argument('--ledger', type=Path, action='append',
                        help='submission ledger; repeat in submission order to include retries')
    parser.add_argument('--training-sha', help='full frozen training commit for the ten P012 runs')
    parser.add_argument('--out', type=Path, default=root / 'key-results/p012_backbone_control')
    parser.add_argument('--git-sha', default=os.environ.get('TS_GIT_SHA', ''))
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args(argv)
    out = safe_output(root, args.out)
    if out.name != 'p012_backbone_control' or out.parent.name != 'key-results':
        parser.error('Output must be key-results/p012_backbone_control')
    if not args.apply:
        print(json.dumps({'status': 'dry_run', 'expected_runs': 25, 'out': str(out)}))
        return 0
    if not args.ledger or not args.training_sha:
        parser.error('--apply requires --ledger and --training-sha')
    if not re.fullmatch('[0-9a-f]{40}', args.training_sha):
        parser.error('--training-sha must be a full 40-character commit')
    require_duke(args.git_sha)
    summary = build(root, args.old_eval_root, args.new_eval_root, out, args.git_sha, args.accounting,
                    ledger_paths=args.ledger, training_sha=args.training_sha)
    print(json.dumps({'status': summary['status'], 'published_check': summary['published_check']}))
    return 0 if summary['status'] == 'complete' else 2


if __name__ == '__main__':
    raise SystemExit(main())
