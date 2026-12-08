"""Fail-closed identities and E3 marginals for five full-data architecture configurations."""

import re

from tinystories.io_utils import config_hash
from tinystories.train import load_config

from .backbone_accounting import (
    WALL_NOTE,
    bind_completed_attempt,
    historical_accounting,
    new_accounting,
)
from .inference import SEEDS
from .io import model_registry
from .retention_evaluation import load_frozen_counts
from .retention_inputs import (
    TERMINAL_TOKENS,
    checked_evaluation,
    evaluation_contract,
    read_marginals,
)
from .retention_metadata import read_bound

CONFIGURATIONS = {'ref': 'main_ref.yaml', 'deep_narrow': 'main_deep_narrow.yaml',
                  'shallow_wide': 'main_shallow_wide.yaml', 'deep_backbone': 'main_deep_backbone.yaml',
                  'shallow_backbone': 'main_shallow_backbone.yaml'}
NEW = ('deep_backbone', 'shallow_backbone')


def expected_runs():
    """Return all 25 fixed full-data identities, configurations and seeds; no data are read."""
    return [{'run_id': f'exp-{date}-{name}-s{seed}', 'configuration': name,
             'seed': seed, 'config': 'code/main/configs/' + filename, 'train_split': 'train'}
            for name, filename in CONFIGURATIONS.items()
            for date in ['20261116' if name in NEW else '20261109'] for seed in SEEDS]


def full_data_assets(publication):
    """Return the trainer's full-data asset fingerprint using registered manifest hashes."""
    names = ('train.bin', 'dev.bin', 'val.bin', 'eval_windows_dev.npy', 'eval_windows_val.npy')
    hashes = {name: publication.get('outputs', {}).get(name, {}).get('sha256') for name in names}
    if any(not isinstance(value, str) or not re.fullmatch('[0-9a-f]{64}', value)
           for value in hashes.values()):
        raise ValueError('Missing full-data training asset identity')
    return config_hash(hashes)


def training_metrics(directory, row, config_path, assets, provenance, training_sha):
    """Validate a planned training record/config/seed and fixed terminal budget; return hash."""
    record_path, final_path = directory / 'run.json', directory / 'final_metrics.json'
    if not record_path.is_file():
        row['reason'] = 'missing training run.json'
        return None
    record = read_bound(record_path, provenance)
    if row['configuration'] in NEW and record.get('git_sha') != training_sha:
        raise ValueError(f'Training SHA missing or different: {row["run_id"]}')
    expected = config_hash(load_config(config_path, [f'seed={row["seed"]}']))
    if (record.get('run_id') != row['run_id'] or type(record.get('seed')) is not int
            or record['seed'] != row['seed'] or record.get('train_split', 'train') != 'train'):
        raise ValueError(f'Training identity mismatch: {row["run_id"]}')
    saved = directory / 'config.yaml'
    if saved.is_file() and config_hash(read_bound(saved, provenance, load_config)) != expected:
        raise ValueError(f'Training saved configuration mismatch: {row["run_id"]}')
    if record.get('config_hash') != expected:
        raise ValueError(f'Training configuration mismatch: {row["run_id"]}')
    if record.get('asset_fingerprint') != assets:
        raise ValueError(f'Training asset identity mismatch: {row["run_id"]}')
    row.update(training_status=record.get('status'), terminal_tokens=record.get('tokens'),
               config_hash=expected, training_commit=record.get('git_sha'),
               reason=record.get('error') or 'training incomplete')
    if record.get('status') != 'done' or not final_path.is_file():
        return None
    if row['configuration'] in NEW:
        bind_completed_attempt(record, row)
    final = read_bound(final_path, provenance)
    if any(type(data.get('tokens')) is not int or data['tokens'] != TERMINAL_TOKENS
           for data in (record, final)):
        row['reason'] = 'terminal token budget mismatch'
        return None
    row['reason'] = 'token-loss evaluation missing'
    return expected


def load_runs(root, old_eval, new_eval, code_root, policy, accounting_path, historical_path,
              ledger_paths, training_sha):
    """Read 25 planned runs with hash-bound groups/counts and SLURM time; return provenance."""
    rows, provenance, contract = [], [], None
    planned = expected_runs()
    registry = model_registry(include_p012=True)
    for run in planned:
        if registry.get(run['run_id']) != (run['configuration'], run['seed'], 'ours'):
            raise ValueError(f'Backbone registry identity mismatch: {run["run_id"]}')
    publication = read_bound(root / 'data/processed/manifest.json', provenance)
    assets = full_data_assets(publication)
    frozen, counts = load_frozen_counts(root, policy, provenance)
    historical = {r['run_id']: r for r in planned if r['configuration'] not in NEW}
    new = {r['run_id']: r for r in planned if r['configuration'] in NEW}
    accounting = historical_accounting(historical_path, historical, provenance)
    accounting.update(new_accounting(accounting_path, new, provenance, ledger_paths))
    for expected in planned:
        row = expected | {'status': 'pending', 'evaluation_status': 'pending',
            'training_status': 'missing', 'reason': '', 'overall_nll': None,
            'terminal_tokens': None, 'wall_clock_hours': None, 'accounting_status': 'missing',
            'wall_clock_note': WALL_NOTE}
        rows.append(row)
        row.update(accounting.get(row['run_id'], {}))
        config_path = code_root / row['config']
        read_bound(config_path, provenance, load_config)
        fingerprint = training_metrics(root / 'runs' / row['run_id'], row, config_path, assets,
                                       provenance, training_sha)
        if fingerprint is None:
            continue
        directory = (new_eval if row['configuration'] in NEW else old_eval) / row['run_id']
        manifest = checked_evaluation(directory, row, fingerprint, config_path, provenance, counts,
                                      config_name=row['config'])
        if manifest is None:
            continue
        candidate = evaluation_contract(manifest, policy, frozen)
        values, marginals = read_marginals(directory, counts, policy['context_tokens'])
        candidate['marginal_counts'] = marginals
        if contract is not None and contract != candidate:
            raise ValueError(f'E3 targets/ranks/partitions differ: {row["run_id"]}')
        contract = candidate
        row.update(overall_nll=values['overall_nll'], evaluation_status='complete')
        complete = row['accounting_status'] == 'complete'
        row.update(status='complete' if complete else 'pending',
                   reason='' if complete else 'SLURM whole-job accounting missing or incomplete')
    return rows, provenance, contract
