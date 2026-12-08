"""Validated per-run inputs for the three-cutoff retention comparison."""

from tinystories.io_utils import config_hash, file_info, read_json
from tinystories.train import load_config

from .inference import SEEDS
from .io import csv_rows
from .retention_evaluation import checked_counts, csv_count, frozen_identity, load_frozen_counts
from .retention_metadata import (
    finite_number,
    load_publications,
    read_bound,
    registered_asset_identity,
)

TAGS = ('r50', 'r75', 'r90')
METRICS = ('overall', 'common_only', 'rare_containing')
TERMINAL_TOKENS = 1_000_079_360
WALL_NOTE = ('Total training wall time unavailable unless explicitly recorded as '
             'training_wall_seconds; session_elapsed_seconds covers only the final session.')


def expected_runs():
    """Return all 30 reference runs, including the original ten r50 runs, paired by seed."""
    rows = []
    for tag in TAGS:
        for seed in SEEDS:
            for condition, policy in (('filtered', 'topk'), ('random', 'rand')):
                suffix = '' if tag == 'r50' else '_' + tag
                date = '20261110' if tag == 'r50' else '20261116'
                split = f'train_topk{suffix}' if policy == 'topk' else f'train_random{suffix}_s{seed}'
                rows.append({'run_id': f'exp-{date}-ref-{policy}{suffix}-s{seed}',
                             'tag': tag, 'condition': condition, 'seed': seed, 'train_split': split})
    return rows


def checked_training_identity(directory, row, record, config_path, publication, provenance):
    """Bind recorded split/config/assets to the intended registration; return config hash."""
    config = load_config(config_path, [f'seed={row["seed"]}', f'train_split={row["train_split"]}'])
    expected_hash = config_hash(config)
    saved_config = directory / 'config.yaml'
    if 'train_split' in record and record['train_split'] != row['train_split']:
        raise ValueError(f'Training split mismatch: {row["run_id"]}')
    if saved_config.is_file():
        actual = read_bound(saved_config, provenance, load_config)
        if config_hash(actual) != expected_hash:
            raise ValueError(f'Training saved configuration mismatch: {row["run_id"]}')
    elif row['tag'] != 'r50' and 'train_split' not in record:
        raise ValueError(f'Missing recorded training split/config: {row["run_id"]}')
    if 'config_hash' in record and record['config_hash'] != expected_hash:
        raise ValueError(f'Training configuration mismatch: {row["run_id"]}')
    if 'config_hash' not in record and not saved_config.is_file():
        raise ValueError(f'Missing training configuration identity: {row["run_id"]}')
    if 'asset_fingerprint' in record:
        expected_assets = registered_asset_identity(publication, row['train_split'])
        if record['asset_fingerprint'] != expected_assets:
            raise ValueError(f'Training asset identity mismatch: {row["run_id"]}')
    return expected_hash


def training_metrics(directory, row, config_path, provenance, publication):
    """Load completed fixed-budget training metadata; return its config hash or pending None."""
    record_path, final_path = directory / 'run.json', directory / 'final_metrics.json'
    if not record_path.is_file():
        row['reason'] = 'missing training run.json'
        return None
    record = read_bound(record_path, provenance)
    if record.get('run_id') != row['run_id'] or record.get('seed') != row['seed']:
        raise ValueError(f'Training identity mismatch: {row["run_id"]}')
    expected_hash = checked_training_identity(directory, row, record, config_path, publication, provenance)
    row.update(training_status=record['status'], terminal_tokens=record.get('tokens'),
               reason=record.get('error', 'training incomplete'))
    if record['status'] != 'done' or not final_path.is_file():
        return None
    final = read_bound(final_path, provenance)
    if final.get('tokens') != TERMINAL_TOKENS or record.get('tokens') != TERMINAL_TOKENS:
        row['reason'] = 'terminal token budget mismatch'
        return None
    for source, destination in (('training_wall_seconds', 'wall_clock_hours'),
                                ('session_elapsed_seconds', 'last_session_hours')):
        if final.get(source) is not None:
            row[destination] = finite_number(final[source], source) / 3600
    row['reason'] = 'token-loss evaluation missing'
    return expected_hash


def checked_evaluation(directory, row, expected_hash, config_path, provenance, expected_counts,
                       config_name='code/main/configs/main_ref.yaml'):
    """Validate completed E3 identity and summary/groups hashes; return manifest or pending None."""
    path = directory / 'manifest.json'
    if not path.is_file():
        return None
    manifest = read_bound(path, provenance)
    if manifest.get('status') != 'done':
        row['reason'] = 'evaluation ' + manifest.get('status', 'unknown') + ': ' + manifest.get('error', '')
        return None
    checked_counts(manifest, expected_counts)
    inputs = manifest['inputs']
    spec = inputs['spec']
    config = load_config(config_path, spec['overrides'])
    if (manifest.get('fingerprint') != config_hash(inputs)
            or spec['key'] != row['run_id'] or spec['kind'] != 'ours'
            or spec['checkpoint'] != f'checkpoint/{row["run_id"]}/final'
            or spec['config'] != config_name
            or config_hash(config) != expected_hash):
        raise ValueError(f'Invalid E3 completion/configuration: {row["run_id"]}')
    for name in ('summary.csv', 'groups.json'):
        output = directory / name
        if not output.is_file() or file_info(output) != manifest.get('outputs', {}).get(name):
            raise ValueError(f'E3 output checksum mismatch: {output}')
        provenance.append({'path': str(output), **manifest['outputs'][name]})
    if read_json(directory / 'groups.json') != inputs['groups']:
        raise ValueError('E3 group metadata differs from inputs')
    return manifest


def evaluation_contract(manifest, policy, frozen):
    """Extract invariant scoring targets and original rank policy; reject a changed cutoff."""
    inputs = manifest['inputs']
    groups = frozen_identity(inputs.get('groups'))
    if groups != frozen:
        raise ValueError('E3 frozen-group identity differs from the shared freeze')
    if (inputs.get('k') != 5598 or inputs.get('eos') != policy['eos']
            or inputs.get('context') != policy['context_tokens']
            or inputs['groups']['policy'] != policy):
        raise ValueError('Evaluation must retain the original K=5598 policy')
    return {name: inputs[name] for name in
            ('data_sha256', 'rank_sha256', 'counts_sha256', 'k', 'eos', 'context')} | {
                'groups': groups, 'counts': manifest['counts']}


def read_marginals(directory, expected_counts, context):
    """Return three E3 NLL marginals and their target/story counts, rejecting missing cells."""
    rows = csv_rows(directory / 'summary.csv')
    values, counts = {}, {}
    for metric, group in zip(METRICS, ('all', 'common_only', 'rare_containing'), strict=True):
        cells = [r for r in rows if (r['story_group'], r['target_group'], r['length_tercile'])
                 == (group, 'all', 'all')]
        if len(cells) != 1 or not cells[0].get('mean_nll'):
            raise ValueError(f'Missing/duplicate/empty E3 marginal: {metric}')
        cell = cells[0]
        values[metric + '_nll'] = finite_number(float(cell['mean_nll']), metric)
        counts[metric] = {name: csv_count(cell, name, expected_counts[key])
                         for name, key in (('target_count', 'targets'), ('story_count', 'stories'))}
        stories, targets = counts[metric]['story_count'], counts[metric]['target_count']
        if not stories <= targets <= stories * (context - 1):
            raise ValueError(f'Invalid E3 marginal story/target range: {metric}')
    for name, key in (('target_count', 'targets'), ('story_count', 'stories')):
        if (counts['overall'][name] != expected_counts[key]
                or counts['overall'][name] != sum(counts[m][name] for m in METRICS[1:])):
            raise ValueError(f'Story partition {name} does not match frozen total')
    return values, counts


def load_runs(root, r50_eval, new_eval, config_path, policy):
    """Load exactly 30 planned rows with explicit missing states and common scoring targets."""
    rows, provenance, contract = [], [], None
    publication, cutoffs = load_publications(root, provenance)
    frozen, expected_counts = load_frozen_counts(root, policy, provenance)
    for expected in expected_runs():
        row = expected | {'status': 'pending', 'training_status': 'missing', 'reason': '',
            'terminal_tokens': None, 'wall_clock_hours': None, 'last_session_hours': None,
            'wall_clock_note': WALL_NOTE, **{m + '_nll': None for m in METRICS}}
        rows.append(row)
        fingerprint = training_metrics(root / 'runs' / row['run_id'], row, config_path, provenance, publication)
        if fingerprint is None:
            continue
        directory = (r50_eval if row['tag'] == 'r50' else new_eval) / row['run_id']
        manifest = checked_evaluation(directory, row, fingerprint, config_path, provenance, expected_counts)
        if manifest is None:
            continue
        candidate = evaluation_contract(manifest, policy, frozen)
        values, counts = read_marginals(directory, expected_counts, policy['context_tokens'])
        candidate['marginal_counts'] = counts
        if contract is not None and contract != candidate:
            raise ValueError(f'E3 targets/ranks/partitions differ: {row["run_id"]}')
        contract = candidate
        row.update(values, status='complete', reason='')
    return rows, provenance, contract, cutoffs
