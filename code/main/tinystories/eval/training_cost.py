"""Describe recorded P006/P007 costs on Duke; never reconstruct unlogged training time."""

import argparse
import csv
import json
import math
import os
from pathlib import Path
from statistics import mean, median

from tinystories.eval.overlap_io import job_record, locked, require_duke
from tinystories.eval.samples import json_rows
from tinystories.io_utils import (
    atomic_file,
    config_hash,
    file_info,
    read_json,
    safe_name,
    write_json,
)
from tinystories.paths import get_paths

UNAVAILABLE = 'unavailable'
CONDITIONS = ('ref', 'deep_narrow', 'shallow_wide', 'ref-topk', 'deep_narrow-topk',
              'shallow_wide-topk', 'ref-rand')
MEASURES = ('training_wall_seconds', 'median_tokens_per_sec', 'session_elapsed_seconds',
            'session_tokens_per_sec', 'flops_per_token')
WALL_NOTE = ('unavailable: metrics.jsonl train rows have no step timestamps; run.json updated '
             'is only a status update; no elapsed-time estimate from tokens/s or file times')


def expected_runs():
    """Return exactly seven conditions × five fixed seeds with their canonical run IDs."""
    return [(f'exp-{20261109 if "-" not in condition else 20261110}-{condition}-s{seed}',
             condition, seed) for condition in CONDITIONS for seed in range(661, 666)]


def recorded_number(value, field):
    """Return a recorded nonnegative finite number, or unavailable for a missing value; reject junk."""
    if value is None:
        return UNAVAILABLE
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value < 0:
        raise ValueError(f'Invalid recorded {field}: {value!r}')
    return value


def analytical_costs(path):
    """Read existing architecture CSV at path; return recorded analytical values and definitions."""
    if not path.is_file():
        return {}
    with path.open() as stream:
        rows = list(csv.DictReader(stream))
    result = {}
    for row in rows:
        architecture = row['architecture']
        if architecture in result:
            raise ValueError('Duplicate analytical architecture')
        value = row.get('flops_per_token')
        number = recorded_number(float(value) if value else None, 'flops_per_token')
        result[architecture] = (number, row.get('flops_definition') or UNAVAILABLE)
    return result


def step_speeds(path):
    """Read train-only speeds at path; return their median and explicit logged/defined counts."""
    values, count = [], 0
    if path.is_file():
        for row in json_rows(path):
            if row.get('kind') != 'train':
                continue
            count += 1
            speed = recorded_number(row.get('tokens_per_sec'), 'tokens_per_sec')
            if speed != UNAVAILABLE:
                values.append(speed)
    return {'median_tokens_per_sec': median(values) if values else UNAVAILABLE,
            'logged_train_steps': count, 'speed_steps': len(values),
            'speed_unavailable_steps': count - len(values),
            'speed_scope': 'all logged kind=train rows; no eval rows, no deduplication or restart inference'}


def per_run(directory, condition, seed, costs):
    """Read the inspected run/metric schema at directory; return one cost row without estimates."""
    record_path, final_path = directory / 'run.json', directory / 'final_metrics.json'
    record = read_json(record_path) if record_path.is_file() else {}
    final = read_json(final_path) if final_path.is_file() else {}
    if record and (record.get('run_id') != directory.name or record.get('seed') != seed):
        raise ValueError(f'Run record identity mismatch: {directory.name}')
    architecture = 'arch_' + condition.split('-')[0]
    flops, definition = costs.get(architecture, (UNAVAILABLE, UNAVAILABLE))
    session = {f: recorded_number(final.get(f), f)
               for f in ('session_elapsed_seconds', 'session_tokens_per_sec')}
    return {'run_id': directory.name, 'condition': condition, 'seed': seed,
            'run_status': record.get('status', UNAVAILABLE), 'git_sha': record.get('git_sha', UNAVAILABLE),
            'architecture': architecture, **step_speeds(directory / 'metrics.jsonl'),
            'training_wall_seconds': UNAVAILABLE, 'training_wall_note': WALL_NOTE,
            'gpu_type': UNAVAILABLE, 'gpu_type_note': 'not recorded; init_device is not GPU hardware',
            'restarts': UNAVAILABLE, 'restarts_note': 'not recorded; --resume is not a restart count',
            **session, 'session_scope': 'last recorded trainer session, not total training wall time; '
                                      'includes evaluation/checkpoint work; earlier sessions unavailable',
            'flops_per_token': flops, 'flops_definition': definition,
            'input_status': 'complete' if all((directory / n).is_file() for n in
                                             ('metrics.jsonl', 'run.json', 'final_metrics.json'))
                            else 'missing files; see manifest'}


def summarize(rows):
    """Aggregate observed seed values into mean/range and ratio of means to full-data ref."""
    result = []
    for condition in CONDITIONS:
        group = [r for r in rows if r['condition'] == condition]
        entry = {'condition': condition, 'expected_seeds': 5,
                 'done_runs': sum(r['run_status'] == 'done' for r in group),
                 'gpu_type': UNAVAILABLE, 'restarts': UNAVAILABLE}
        for field in MEASURES:
            values = [r[field] for r in group if r[field] != UNAVAILABLE]
            entry.update({field + '_n': len(values), field + '_mean': mean(values) if values else UNAVAILABLE,
                          field + '_min': min(values) if values else UNAVAILABLE,
                          field + '_max': max(values) if values else UNAVAILABLE})
        result.append(entry)
    ref = result[0]
    for entry in result:
        for field in MEASURES:
            base = ref[field + '_mean']
            complete = entry[field + '_n'] == ref[field + '_n'] == 5
            entry[field + '_ratio_to_ref'] = (entry[field + '_mean'] / base
                                             if complete and base not in (UNAVAILABLE, 0) else UNAVAILABLE)
    return result


def input_identity(root, architecture_path, git_sha):
    """Return hashes or missing markers for all 35 run sources and the supplied analytical CSV."""
    paths = [root / 'runs' / name / filename for name, _, _ in expected_runs()
             for filename in ('metrics.jsonl', 'run.json', 'final_metrics.json')]
    paths.append(architecture_path)
    return {'algorithm': 'recorded_training_cost_v1', 'git_sha': git_sha,
            'files': {str(p): file_info(p) if p.is_file() else UNAVAILABLE for p in paths},
            'conditions': list(CONDITIONS), 'seeds': list(range(661, 666)),
            'wall_time_policy': WALL_NOTE, 'ratios': 'condition mean / full-data ref mean; requires 5/5 each'}


def narrative(rows, conditions):
    """Render recorded costs, coverage and decision-changing limitations into a Markdown summary."""
    lines = ['# P010 recorded training cost', '',
             f'Expected runs: 35; complete input triplets: {sum(r["input_status"] == "complete" for r in rows)}. '
             'Descriptive only; shared-cluster noise limits speed comparisons.', '',
             'training_wall_seconds: ' + WALL_NOTE + '. GPU type and number of restarts: unavailable; '
             'the inspected schema does not record either. Never infer restarts from --resume.', '',
             'Speed = median of recorded tokens_per_sec over kind=train rows only. Trainer log intervals '
             'can include evaluation/checkpoint work; pure optimizer throughput is not separable. '
             'Repeated logged steps are retained; they do not establish restart counts.', '',
             'session_elapsed_seconds is the final_metrics.json last-session elapsed value, '
             'not total training wall time; evaluation/checkpoint work is included and earlier '
             'sessions are unavailable. session_tokens_per_sec is recorded session throughput.', '',
             'Ranges/means below describe observed values; CSV n fields give available seeds out of 5. '
             'Ratios are condition mean / full-data ref mean and require 5 available seeds on both sides. '
             'Unavailable values are never zero-filled or estimated.', '',
             '| Condition | Speed n/5 | Median step tokens/s mean [min, max] | Ratio to ref | '
             'Analytical FLOPs/token mean |', '|---|---:|---|---|---|']
    for c in conditions:
        f = 'median_tokens_per_sec'
        lines.append(f"| {c['condition']} | {c[f + '_n']}/5 | {c[f + '_mean']} "
                     f"[{c[f + '_min']}, {c[f + '_max']}] | {c[f + '_ratio_to_ref']} | "
                     f"{c['flops_per_token_mean']} |")
    lines += ['', 'Analytical FLOPs/token are copied from architecture_parameters.csv, never computed '
              'from measured throughput. Definitions are retained per run; these are not measured FLOPs. '
              'Missing run records, metrics, final metrics or analytical tables are recorded in manifest.json.']
    return '\n'.join(lines) + '\n'


def write_csv(path, rows):
    """Publish rows as an atomic UTF-8 CSV at path; retain explicit unavailable markers."""
    with atomic_file(path) as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def build(root, run_id, git_sha, architecture_path):
    """Build or checksum-resume 35-run cost artifacts at root; intended for guarded CLI/synthetic tests."""
    safe_name(run_id)
    if not run_id.startswith('eval-'):
        raise ValueError('Training cost run_id must start with eval-')
    root, architecture_path = Path(root), Path(architecture_path)
    directory = root / 'runs' / run_id
    identity = input_identity(root, architecture_path, git_sha)
    out = directory / 'outputs'
    with locked(directory / '.cost.lock'):
        if (out / 'manifest.json').exists():
            saved = read_json(out / 'manifest.json')
            if saved['fingerprint'] != config_hash(identity):
                raise ValueError('Training cost input identity changed; choose a fresh run ID')
            if any(file_info(out / n) != info for n, info in saved['outputs'].items()):
                raise ValueError('Training cost output checksum mismatch')
            return saved
        with job_record(directory, git_sha, identity):
            costs = analytical_costs(architecture_path)
            rows = [per_run(root / 'runs' / name, condition, seed, costs)
                    for name, condition, seed in expected_runs()]
            conditions = summarize(rows)
            write_csv(out / 'per_run.csv', rows)
            write_csv(out / 'per_condition.csv', conditions)
            with atomic_file(out / 'summary.md') as stream:
                stream.write(narrative(rows, conditions))
            outputs = {n: file_info(out / n) for n in ('per_run.csv', 'per_condition.csv', 'summary.md')}
            saved = {'inputs': identity, 'fingerprint': config_hash(identity), 'outputs': outputs,
                     'status': 'complete', 'missing_inputs': [p for p, v in identity['files'].items()
                                                            if v == UNAVAILABLE]}
            write_json(out / 'manifest.json', saved)
    return saved


def main(argv=None):
    """Preview a CPU cost job; require a Duke compute allocation and committed SHA for --apply."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run-id', required=True)
    parser.add_argument('--git-sha', default=os.environ.get('TS_GIT_SHA', ''))
    inputs = Path(os.environ.get('TS_INPUT_ROOT', '.'))
    parser.add_argument('--architecture-parameters', type=Path,
                        default=inputs / 'key-results/p005_reproduction/architecture_parameters.csv')
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args(argv)
    if not args.apply:
        print(json.dumps({'status': 'dry_run', 'run_id': args.run_id, 'expected_runs': 35}))
        return
    require_duke(args.git_sha)
    saved = build(get_paths().root, args.run_id, args.git_sha, args.architecture_parameters)
    print(json.dumps({'status': saved['status'], 'missing_inputs': len(saved['missing_inputs'])}))


if __name__ == '__main__':
    main()
