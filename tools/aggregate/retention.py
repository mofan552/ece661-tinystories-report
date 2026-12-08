"""Duke-only CLI and synthetic-testable paired retention-curve aggregation."""

import argparse
import json
import os
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(ROOT / 'code/main') not in sys.path:
    sys.path.insert(0, str(ROOT / 'code/main'))

from tools.aggregate.inference import SEEDS, holm, paired  # noqa: E402
from tools.aggregate.io import safe_output, write_csv  # noqa: E402
from tools.aggregate.retention_inputs import (  # noqa: E402
    METRICS,
    TAGS,
    WALL_NOTE,
    expected_runs,
    load_runs,
)

from tinystories.eval.overlap_io import require_duke  # noqa: E402
from tinystories.io_utils import atomic_file, file_info, write_json  # noqa: E402
from tinystories.paths import get_paths  # noqa: E402

PUBLISHED_R50 = {'overall': .127, 'common_only': -.008, 'rare_containing': .248}


def seed_maps(rows):
    """Validate planned identities and return complete-run metric maps without dropping slots."""
    expected = {r['run_id']: r for r in expected_runs()}
    maps, seen = {}, set()
    for row in rows:
        name = row['run_id']
        if name in seen or name not in expected or any(row[k] != expected[name][k]
                                                       for k in ('tag', 'condition', 'seed')):
            raise ValueError(f'Duplicate or unexpected retention row: {name}')
        seen.add(name)
        if row['status'] == 'complete':
            for metric in METRICS:
                maps.setdefault((row['tag'], row['condition'], metric), {})[row['seed']] = row[metric + '_nll']
    if seen != expected.keys():
        raise ValueError('All 30 planned rows must be present, including pending runs')
    return maps


def assert_r50(contrasts):
    """Assert published three-decimal r50 means when complete; otherwise return pending."""
    rows = [r for r in contrasts if r['tag'] == 'r50']
    for row in rows:
        if row['status'] == 'complete' and round(row['mean'], 3) != PUBLISHED_R50[row['metric']]:
            raise AssertionError(f'P007 r50 regression: {row["metric"]} = {row["mean"]}')
    return 'passed' if len(rows) == 3 and all(r['status'] == 'complete' for r in rows) else 'pending'


def contrast_tables(rows):
    """Reuse paired-t/TOST/Holm helpers for cutoff and adjacent within-seed contrasts."""
    maps, contrasts = seed_maps(rows), []
    for tag in TAGS:
        for metric in METRICS:
            effect = paired(maps.get((tag, 'filtered', metric), {}),
                            maps.get((tag, 'random', metric), {}))
            contrasts.append({'tag': tag, 'metric': metric,
                'contrast': 'filtered - matched random', **effect,
                'equivalent': effect['practical'] == 'practically equivalent'
                    if effect['status'] == 'complete' else None})
    primary = [r for r in contrasts if r['tag'] in ('r75', 'r90') and r['metric'] == 'overall']
    adjusted = holm({r['tag']: r['p'] for r in primary}, family_size=2)
    for row in primary:
        p = adjusted[row['tag']]
        row.update(holm_family='P011 new overall contrasts', family_size=2, p_holm=p,
                   reject_holm=p < .05 if p is not None else None)
    effects = {(r['tag'], r['metric']): {s: r[f'seed_{s}'] for s in SEEDS
                                       if r[f'seed_{s}'] is not None} for r in contrasts}
    adjacent = [{'contrast': f'delta({left}) - delta({right})', 'metric': metric,
                 **paired(effects[left, metric], effects[right, metric])}
                for left, right in (('r75', 'r50'), ('r90', 'r75')) for metric in METRICS]
    return contrasts, adjacent, assert_r50(contrasts)


def summarize(rows):
    """Return a machine-readable summary with all seeds, failures and pointwise decisions."""
    contrasts, adjacent, baseline = contrast_tables(rows)
    return {'status': 'complete' if all(r['status'] == 'complete' for r in rows) else 'pending',
        'design': '2026-11-16 follow-up after analysis of the first 35 runs',
        'evaluation_partition_k': 5598, 'metric': 'E3 independent-story validation NLL',
        'threshold_nats': .03, 'r50_published_check': baseline,
        'holm_family': ['r75/overall', 'r90/overall'], 'wall_clock_note': WALL_NOTE,
        'per_run': rows, 'contrasts': contrasts, 'adjacent': adjacent,
        'unresolved_runs': [r for r in rows if r['status'] != 'complete']}


def summary_text(summary):
    """Render concise numerical results and explicit unresolved runs from a computed summary."""
    lines = ['# P011 retention curve', '', summary['design'] + '.', '',
             f'Status: {summary["status"]}. Original K=5,598 partitions; E3 NLL in nats/token.',
             f'Published r50 check: {summary["r50_published_check"]}.', '',
             *cutoff_text(summary['cutoffs']), '',
             '| Cutoff | Metric | Pairs | Mean | 95% CI | 90% CI | Equivalent | Holm p |',
             '|---|---|---:|---:|---|---|---|---|']
    for row in summary['contrasts']:
        lines.append(f'| {row["tag"]} | {row["metric"]} | {row["n"]}/5 | {row["mean"]} | '
                     f'[{row["ci95_low"]}, {row["ci95_high"]}] | '
                     f'[{row["ci90_low"]}, {row["ci90_high"]}] | {row["equivalent"]} | '
                     f'{row.get("p_holm", "outside family")} |')
    lines += ['', 'Equivalence: 90% paired-t CI strictly inside ±0.03; pointwise TOST. '
              'Holm family contains exactly r75/overall and r90/overall.', '',
              '| Adjacent paired difference | Metric | Pairs | Mean | 95% CI |',
              '|---|---|---:|---:|---|']
    for row in summary['adjacent']:
        lines.append(f'| {row["contrast"]} | {row["metric"]} | {row["n"]}/5 | {row["mean"]} | '
                     f'[{row["ci95_low"]}, {row["ci95_high"]}] |')
    lines += ['', WALL_NOTE, '', 'Per-seed differences are in contrasts.csv, adjacent.csv and summary.json.']
    for row in summary['unresolved_runs']:
        lines.append(f'- {row["run_id"]}: {row["reason"]}; tokens={row["terminal_tokens"]}.')
    return '\n'.join(lines) + '\n'


def cutoff_text(cutoffs):
    """Render actual cutoff/retention and every registered split's story/token counts."""
    lines = ['| Tag | Target | K | Raw retention | Cleaned retention | Raw stories | Cleaned stories |',
             '|---|---:|---:|---:|---:|---:|---:|']
    for tag, data in cutoffs.items():
        lines.append(f'| {tag} | {data["retention_target"]} | {data["k"]} | '
                     f'{data["retained_fraction_raw"]} | {data["retained_fraction_cleaned"]} | '
                     f'{data["raw_train_stories"]} | {data["cleaned_train_stories"]} |')
    lines += ['', '| Tag | Split | Stories | Tokens |', '|---|---|---:|---:|']
    for tag, data in cutoffs.items():
        for split, stats in data['splits'].items():
            lines.append(f'| {tag} | {split} | {stats["stories"]} | {stats["tokens"]} |')
    return lines


def build(root, r50_eval, new_eval, out, commit_sha, policy_path=None):
    """Load and validate inputs, then write P011-only tables with a manifest-last marker."""
    policy_path = policy_path or ROOT / 'references/eval/e3_groups_v1.yaml'
    policy = yaml.safe_load(policy_path.read_text())
    rows, provenance, contract, cutoffs = load_runs(root, r50_eval, new_eval,
                                          ROOT / 'code/main/configs/main_ref.yaml', policy)
    summary = summarize(rows)
    summary.update(commit_sha=commit_sha, evaluation_contract=contract,
                   provenance=provenance, policy_file=file_info(policy_path), cutoffs=cutoffs)
    out.mkdir(parents=True, exist_ok=True)
    for name, data in (('per_run', rows), ('contrasts', summary['contrasts']), ('adjacent', summary['adjacent'])):
        with atomic_file(out / f'{name}.csv') as stream:
            # Reuse the shared union-column CSV writer on the atomic temporary file.
            write_csv(stream.name, data)
    write_json(out / 'summary.json', summary)
    with atomic_file(out / 'summary.md') as stream:
        stream.write(summary_text(summary))
    write_json(out / 'manifest.json', {'commit_sha': commit_sha, 'status': summary['status'],
        'inputs': provenance, 'outputs': {n: file_info(out / n) for n in
            ('per_run.csv', 'contrasts.csv', 'adjacent.csv', 'summary.json', 'summary.md')}})
    return summary


def main(argv=None):
    """Preview by default; require a committed Duke compute allocation to aggregate real runs."""
    parser = argparse.ArgumentParser(description=__doc__)
    root = get_paths().root
    parser.add_argument('--r50-eval-root', type=Path, default=root / 'runs/eval-20261109-token-loss')
    parser.add_argument('--new-eval-root', type=Path, default=root / 'runs/eval-20261116-token-loss-p011')
    parser.add_argument('--out', type=Path, default=root / 'key-results/p011_retention_curve')
    parser.add_argument('--git-sha', default=os.environ.get('TS_GIT_SHA', ''))
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args(argv)
    out = safe_output(root, args.out)
    if out.name != 'p011_retention_curve' or out.parent.name != 'key-results':
        parser.error('Output must be key-results/p011_retention_curve')
    if not args.apply:
        print(json.dumps({'status': 'dry_run', 'expected_runs': 30, 'out': str(out)}))
        return 0
    require_duke(args.git_sha)
    summary = build(root, args.r50_eval_root, args.new_eval_root, out, args.git_sha)
    print(json.dumps({'status': summary['status'], 'r50_check': summary['r50_published_check']}))
    return 0 if summary['status'] == 'complete' else 2


if __name__ == '__main__':
    raise SystemExit(main())
