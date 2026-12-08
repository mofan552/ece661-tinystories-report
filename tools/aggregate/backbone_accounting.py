"""Ledger-bound SLURM whole-job elapsed inputs; never query accounting or infer zero cost."""

import csv
import io
import re
import shlex
from datetime import datetime, timedelta, timezone

from .retention_metadata import read_bound

WALL_NOTE = ('Whole-job SLURM ElapsedRaw / 3600, including startup, periodic evaluation '
             'and checkpoints on shared A5000 nodes. All ledger-bound attempts are summed '
             'only when every elapsed value is known; unknown is never zero-filled. '
             'Active/unresolved attempts remain pending. Session log duration is never '
             'substituted. Historical jobs each had one attempt.')
# Slurm base terminal failures plus the terminal federation revocation flag.
# SPECIAL_EXIT/REQUEUE_HOLD and other flags are unresolved, not terminal failures.
FAILED_STATES = {'BOOT_FAIL', 'CANCELLED', 'DEADLINE', 'FAILED', 'NODE_FAIL',
                 'OUT_OF_MEMORY', 'PREEMPTED', 'TIMEOUT', 'REVOKED'}
UNKNOWN = {'', 'unknown', 'none', 'n/a', '(null)'}
ALLOCATION = {'cpu=8', 'mem=64G', 'gres/gpu:a5000=1'}


def timestamp(value):
    """Parse a sacct/run timestamp or return None; offset-free sacct exports must use UTC."""
    if value is None or value.strip().lower() in UNKNOWN:
        return None
    try:
        parsed = datetime.fromisoformat(value)
    except ValueError as error:
        raise ValueError(f'Invalid accounting timestamp: {value}') from error
    return parsed.replace(tzinfo=timezone.utc) if parsed.tzinfo is None else parsed


def historical_accounting(path, expected, provenance):
    """Read the stored P010 per-job seconds; return identical elapsed calculations and attempts."""
    text = read_bound(path, provenance, lambda p: p.read_text())
    rows = {}
    for line in text.splitlines():
        cells = [cell.strip() for cell in line.strip().strip('|').split('|')]
        if len(cells) != 7 or cells[1] not in expected:
            continue
        job, name, gpu, node, seconds, start, end = cells
        if (name in rows or not re.fullmatch('[0-9]+', job)
                or not seconds.isdecimal() or int(seconds) <= 0 or gpu != 'a5000'):
            raise ValueError(f'Invalid historical accounting: {name}')
        attempt = {'run_id': name, 'attempt_index': 1, 'job_id': job, 'state': 'COMPLETED',
                   'attempt_class': 'completed', 'elapsed_seconds': int(seconds),
                   'start': start, 'end': end, 'resolved': True}
        rows[name] = summarize_attempts(name, [attempt], path)
    if rows.keys() != expected.keys():
        raise ValueError('Historical SLURM accounting must contain all 15 full-data runs')
    return rows


def submitted_run(record, expected):
    """Bind an accounting row to its planned training invocation; return the run ID."""
    fields = shlex.split(record['SubmitLine'])
    positions = [i for i, value in enumerate(fields) if value.endswith('/train.sbatch')]
    if len(positions) != 1:
        raise ValueError('Accounting SubmitLine must identify train.sbatch')
    args = fields[positions[0] + 1:]
    if len(args) != 4 or args[1] not in expected:
        raise ValueError('Unexpected accounting run or training arguments')
    config, name, flag, seed = args
    planned = expected[name]
    if (config != planned['config'] or flag != '--set' or seed != f'seed={planned["seed"]}'
            or record['JobName'] != name):
        raise ValueError(f'Accounting training identity mismatch: {name}')
    return name


def read_ledger(paths, expected, provenance):
    """Read ordered submission files with run_id/job_id lines; return jobs and per-run order."""
    if not paths:
        raise ValueError('At least one submission ledger is required')
    jobs, runs = {}, {}
    for path in paths:
        text = read_bound(path, provenance, lambda p: p.read_text())
        for line in text.splitlines():
            fields = line.split('#', 1)[0].split()
            if not fields:
                continue
            if len(fields) != 2 or fields[0] not in expected or not re.fullmatch('[0-9]+', fields[1]):
                raise ValueError(f'Invalid submission ledger line: {line}')
            name, job = fields
            if job in jobs:
                raise ValueError(f'Duplicate ledger job: {job}')
            jobs[job] = name
            runs.setdefault(name, []).append(job)
            if len(runs[name]) > 2:
                raise ValueError(f'Invalid retry/accounting history: {name}; more than two attempts')
    return jobs, runs


def classify_attempt(record):
    """Classify state before field validation; return state and lifecycle class."""
    state = (record['State'].split() or ['UNKNOWN'])[0]
    if state == 'COMPLETED':
        return state, 'completed'
    if state not in FAILED_STATES:
        return state, 'still_active'
    started = record['Start'].lower() not in UNKNOWN
    seconds = record['ElapsedRaw']
    # Positive elapsed is evidence of a start even if the start timestamp was lost.
    if started or (seconds.isdecimal() and int(seconds) > 0):
        return state, 'started_and_terminated'
    return state, 'never_started'


def checked_attempt(record, name, index):
    """Validate fields allowed by the lifecycle class; return an auditable attempt row."""
    state, lifecycle = classify_attempt(record)
    raw = record['ElapsedRaw']
    if raw.lower() not in UNKNOWN and not raw.isdecimal():
        raise ValueError(f'Invalid accounting elapsed seconds: {record["JobID"]}')
    seconds = int(raw) if raw.isdecimal() else None
    start, end = timestamp(record['Start']), timestamp(record['End'])
    if start is not None and end is not None and end < start:
        raise ValueError(f'Invalid accounting time order: {record["JobID"]}')
    resolved = lifecycle != 'still_active' and seconds is not None
    if lifecycle in ('completed', 'started_and_terminated'):
        resolved = resolved and start is not None and end is not None
    if lifecycle == 'completed':
        allocation = record['AllocTRES']
        if allocation.lower() not in UNKNOWN and not ALLOCATION <= set(allocation.split(',')):
            raise ValueError(f'Unexpected training allocation: {record["JobID"]}')
        resolved = resolved and allocation.lower() not in UNKNOWN and seconds != 0
    return {'run_id': name, 'attempt_index': index, 'job_id': record['JobID'], 'state': state,
            'attempt_class': lifecycle, 'elapsed_seconds': seconds, 'start': record['Start'],
            'end': record['End'], 'resolved': bool(resolved)}


def accounting_records(path, expected, ledger, provenance):
    """Read selected P012 records and enforce exact ledger/export identities; return by job ID."""
    records = {}
    if path.is_file():
        text = read_bound(path, provenance, lambda p: p.read_text())
        reader = csv.DictReader(io.StringIO(text), delimiter='|')
        required = {'JobID', 'JobName', 'State', 'ElapsedRaw', 'NodeList', 'AllocTRES',
                    'Start', 'End', 'SubmitLine'}
        if not required <= set(reader.fieldnames or []):
            raise ValueError('Missing required sacct accounting columns')
        for record in reader:
            record = {key: (record.get(key) or '').strip() for key in required}
            job = record['JobID']
            if (job not in ledger and record['JobName'] not in expected
                    and not set(record['SubmitLine'].split()) & expected.keys()):
                continue
            name = submitted_run(record, expected)
            if not re.fullmatch('[0-9]+', job) or job in records:
                raise ValueError(f'Invalid/duplicate accounting job: {job}')
            if ledger.get(job) != name:
                raise ValueError(f'Ledger/accounting identity mismatch: {name} job {job}')
            records[job] = record
    if records.keys() != ledger.keys():
        raise ValueError(f'Ledger/accounting attempt set mismatch; missing jobs: {sorted(ledger.keys() - records.keys())}')
    return records


def new_accounting(path, expected, provenance, ledger_paths):
    """Reconcile all submitted attempts and their states; return per-run costs and attempt rows."""
    ledger, runs = read_ledger(ledger_paths, expected, provenance)
    records = accounting_records(path, expected, ledger, provenance)
    results = {}
    for name, jobs in runs.items():
        attempts = [checked_attempt(records[job], name, i) for i, job in enumerate(jobs, 1)]
        # Only resolved terminal histories can support a chronological retry check.
        if len(attempts) == 2 and all(r['resolved'] for r in attempts):
            end, start = timestamp(attempts[0]['end']), timestamp(attempts[1]['start'])
            if end is not None and start is not None and end > start:
                raise ValueError(f'Invalid retry/accounting history: {name}; overlapping attempts')
        results[name] = summarize_attempts(name, attempts, path)
    return results


def summarize_attempts(name, attempts, path):
    """Sum known whole-job seconds, retaining each failure; return pending for unresolved history."""
    states = [r['state'] for r in attempts]
    resolved = all(r['resolved'] for r in attempts)
    if states.count('COMPLETED') > 1 or (resolved and 'COMPLETED' in states[:-1]):
        raise ValueError(f'Invalid retry/accounting history: {name}')
    known = all(r['elapsed_seconds'] is not None for r in attempts)
    done = states[-1] == 'COMPLETED'
    elapsed = sum(r['elapsed_seconds'] for r in attempts) if known else None
    completed = attempts[-1]['elapsed_seconds'] if done else None
    complete = done and resolved
    return {'job_ids': ','.join(r['job_id'] for r in attempts), 'attempt_count': len(attempts),
            'failed_attempt_count': sum(s in FAILED_STATES for s in states),
            'wall_clock_hours': elapsed / 3600 if elapsed is not None else None,
            'completed_attempt_hours': completed / 3600 if completed is not None else None,
            'accounting_status': 'complete' if complete else 'pending',
            'accounting_source': str(path), 'attempts': attempts}


def bind_completed_attempt(record, row):
    """Bind final training metadata to a successful job; absent evidence stays pending."""
    completed = [r for r in row.get('attempts', []) if r['state'] == 'COMPLETED']
    row['attempt_binding'] = 'pending'
    if not completed:
        row['accounting_status'] = 'pending'
        return
    attempt = completed[0]
    # Current writers store no job ID. Honor an explicit ID if a future record supplies one.
    job = record.get('slurm_job_id')
    if job is not None:
        if str(job) != attempt['job_id']:
            raise ValueError(f'Training SLURM job ID mismatch: {row["run_id"]}')
        row['attempt_binding'] = 'slurm_job_id'
        return
    updated = timestamp(record.get('updated'))
    start, end = timestamp(attempt['start']), timestamp(attempt['end'])
    if updated is None or start is None or end is None:
        row['accounting_status'] = 'pending'
        return
    # sacct timestamps have second precision; run.json has microseconds.
    if not start <= updated < end + timedelta(seconds=1):
        raise ValueError(f'Training completion time outside successful attempt: {row["run_id"]}')
    row['attempt_binding'] = 'run_id_and_completion_window'
