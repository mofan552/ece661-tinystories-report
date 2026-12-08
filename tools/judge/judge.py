#!/usr/bin/env python3
"""Local blinded P005 judge harness. Every writing/calling command needs --apply."""

import argparse
import hashlib
import json
import random
import re
import sys
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from threading import Event, Lock

import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'code/main'))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from protocol import (  # noqa: E402
    ADJUDICATOR,
    ALL_JUDGES,
    C9_TEMPLATE,
    CLAUDE_JUDGE,
    DUAL_JUDGES,  # noqa: F401 (historical public interface)
    E1_TEMPLATE,
    JUDGE_CHOICES,
    JUDGES,
    PANELS,
    SCORES,
    call_judge,
    is_refused,
    needs_adjudication,
    panel,
    primary_judges,
    resolve_agy,
    runtime_identity,
    validate_verdicts,
)

from tinystories.eval.generate import build_items, frozen_prompts  # noqa: E402
from tinystories.eval.samples import json_rows  # noqa: E402
from tinystories.io_utils import (  # noqa: E402
    atomic_file,
    config_hash,
    file_info,
    read_json,
    write_json,
)

REFS = ROOT / 'references/eval'

import claude_cli  # noqa: E402
from audit import extend_refusals, load_audit, resume_extended_audit  # noqa: E402
from audit import select_audit as freeze_audit  # noqa: E402
from runtime_segments import resume_runtime, validate_checkpoint  # noqa: E402


def generation_input(path, task):
    """Require a complete hash-bound generation set matching the current frozen prompt assets."""
    manifest = read_json(path.parent / 'manifest.json')
    inputs = manifest['inputs']
    if manifest['fingerprint'] != config_hash(inputs):
        raise ValueError('Generation manifest fingerprint mismatch')
    if inputs['spec']['key'] != path.parent.name or path.name != f'{task}.jsonl':
        raise ValueError('Generation model/task identity mismatch')
    prompts = frozen_prompts(REFS)
    if inputs.get('prompts') != prompts:
        raise ValueError('Generation prompt freeze differs from rubric/calibration freeze')
    expected_items = build_items(task)
    expected = [item['item_id'] for item in expected_items]
    entry = manifest['outputs'][task]
    if (entry['status'] != 'done' or entry['count'] != len(expected)
            or entry['expected'] != len(expected) or entry.get('expected_item_ids') != expected
            or entry['file'] != file_info(path)):
        raise ValueError('Incomplete or checksum-mismatched generation set')
    if entry['input_sha256'] != config_hash({'items': expected_items,
                                            'decoding': inputs['decoding'][task]}):
        raise ValueError('Generation inputs differ from frozen prompts')
    rows = list(json_rows(path))
    if [row.get('item_id') for row in rows] != expected:
        raise ValueError('Generation prompt IDs/order/count mismatch')
    for row, item in zip(rows, expected_items, strict=True):
        if (row.get('task') != task or any(row.get(k) != v for k, v in item.items())
                or not row.get('exclusion') and not isinstance(row.get('completion'), str)):
            raise ValueError('Generation row differs from frozen prompt or lacks a completion')
    return rows, {'manifest': file_info(path.parent / 'manifest.json'), 'prompts': prompts}


def prepare(inputs, directory, task, seed=661, *, prepared_pairs=None):
    """Freeze shuffled whitelisted public items and a separate private identity key."""
    directory = Path(directory)
    if (directory / 'items.jsonl').exists() or (directory / 'key.json').exists():
        raise ValueError('Preparation is frozen; choose a fresh directory')
    if prepared_pairs is not None:
        if task != 'e1':
            raise ValueError('Paper comparison pairs require E1')
        return prepare_pairs(inputs, directory, task, seed, prepared_pairs, {}, [])
    rubrics = {p['id']: p for p in yaml.safe_load((REFS / 'rubrics_v1.yaml').read_text())}
    pairs, seen, excluded = [], set(), []
    generation_provenance = {}
    for path in sorted(map(Path, inputs)):
        source_rows, provenance = generation_input(path, task)
        generation_provenance[str(path)] = provenance
        for row in source_rows:
            if row.get('task') != task:
                raise ValueError(f'Wrong task in {path}')
            identity = (path.parent.name, row['item_id'])
            if identity in seen:
                raise ValueError('Duplicate model/item input')
            seen.add(identity)
            if row.get('exclusion'):
                excluded.append({'model_key': path.parent.name, 'item_id': row['item_id'],
                                 'reason': row['exclusion'], 'category': row['category']})
                continue
            public = {'prompt': row['prompt'], 'completion': row['completion'],
                      'category': row['category']}
            if task == 'e1':
                public['rubric'] = {k: rubrics[row['prompt_id']][k]
                                    for k in ('success', 'partial', 'failure')}
            private = {'model_key': path.parent.name, 'source_item_id': row['item_id'],
                       'prompt_id': row.get('prompt_id'), 'source_file': str(path),
                       'truncated': row.get('truncated', False),
                       'seed': row.get('seed'), 'task': task,
                       'genuine_empty_generation': not row['completion'].strip()}
            pairs.append((public, private))
    return prepare_pairs(inputs, directory, task, seed, pairs, generation_provenance, excluded)


def prepare_pairs(inputs, directory, task, seed, pairs, generation_provenance, excluded):
    """Shuffle prepared public/private pairs and publish the standard frozen judge files."""
    public_items, key = blind_pairs(pairs, seed)
    publish_preparation(directory, task, seed, inputs, generation_provenance,
                        public_items, key, excluded, pairs)
    return public_items


def blind_pairs(pairs, seed):
    """Assign seeded anonymous IDs to public/private pairs and return the items and key."""
    if not pairs:
        raise ValueError('No scored items')
    shuffled = list(pairs)
    random.Random(seed).shuffle(shuffled)
    key, public_items = {}, []
    for index, (public, private) in enumerate(shuffled):
        blind_id = f'item_{index:06d}'
        public_items.append(dict(public, item_id=blind_id))
        key[blind_id] = private
    return public_items, key


def publish_preparation(directory, task, seed, inputs, generation_provenance,
                        public_items, key, excluded, pairs, *, commit_sha=None, preregistration=None,
                        panel_name=None):
    """Write frozen anonymous items, private key and provenance; return None."""
    with atomic_file(directory / 'items.jsonl') as stream:
        for item in public_items:
            stream.write(json.dumps(item, ensure_ascii=False) + '\n')
    write_json(directory / 'key.json', {'task': task, 'key': key, 'excluded': excluded})
    (directory / 'key.json').chmod(0o600)
    sources = {str(p): file_info(p) for p in map(Path, inputs)}
    registration = {} if preregistration is None else {
        'commit_sha': commit_sha, 'preregistration_sha256': sources[str(preregistration)]['sha256']}
    write_json(directory / 'prepare_manifest.json', {
        'schema_version': 1, 'task': task, 'seed': seed, 'count': len(public_items),
        'source_files': sources, **registration,
        **({'panel': {'name': panel_name, **panel(panel_name)}} if panel_name is not None else {}),
        'generation_provenance': generation_provenance,
        'excluded_count': len(excluded),
        'genuine_empty_generation_count': sum(p[1]['genuine_empty_generation'] for p in pairs),
        'items': file_info(directory / 'items.jsonl'), 'key': file_info(directory / 'key.json'),
        'rubrics': file_info(REFS / 'rubrics_v1.yaml'),
        'calibration': file_info(REFS / 'calibration_v1.yaml')})


def registered_panel(directory):
    """Read the optional panel name and verify every recorded role against registration."""
    manifest = read_json(Path(directory) / 'prepare_manifest.json')
    if 'panel' not in manifest:
        return None
    record = manifest['panel']
    if not isinstance(record, dict):
        raise ValueError('Invalid judge panel in prepare manifest')
    name = record.get('name')
    if record != {'name': name, **panel(name)}:
        raise ValueError('Judge panel roles differ from registration')
    return name


def run_panel(directory, judge, adjudicating):
    """Enforce the registered roles before resolving a backend and return the panel name."""
    name = registered_panel(directory)
    if name is None:
        if judge not in (*ALL_JUDGES, ADJUDICATOR):
            raise ValueError(f'Unknown judge for legacy pool: {judge}')
        return 'v1'
    allowed = (panel(name)['adjudicator'],) if adjudicating else primary_judges(name)
    if judge not in allowed:
        raise ValueError(f'Judge {judge} outside {name} panel roles for this command')
    return name


def load_items(directory, task):
    """Verify public frozen items against preparation metadata without reading the private key."""
    directory = Path(directory)
    manifest = read_json(directory / 'prepare_manifest.json')
    if (manifest['task'] != task or file_info(directory / 'items.jsonl') != manifest['items']
            or file_info(REFS / 'rubrics_v1.yaml') != manifest['rubrics']
            or file_info(REFS / 'calibration_v1.yaml') != manifest['calibration']):
        raise ValueError('Task or public item hash mismatch')
    items = list(json_rows(directory / 'items.jsonl'))
    if len(items) != manifest['count'] or len({i['item_id'] for i in items}) != len(items):
        raise ValueError('Incomplete or duplicate public items')
    return items


def protocol_identity(task, judge, runtime=None, input_token_ceiling=None, *, print_timeout_seconds=300):
    """Return pinned model ID, CLI settings, full template and calibration source hashes."""
    calibration = yaml.safe_load((REFS / 'calibration_v1.yaml').read_text())
    template = E1_TEMPLATE if task == 'e1' else C9_TEMPLATE
    identity = {'model_id': judge, 'task': task, 'batch_size': 1, 'history': 'fresh_request',
            'modes': ['plan', 'accept-edits_on_empty_only'], 'output_format': 'json',
            'timeout': f'{print_timeout_seconds}s', 'retries': 3, 'template': template,
            'template_sha256': hashlib.sha256(template.encode()).hexdigest(),
            'calibration_sha256': file_info(REFS / 'calibration_v1.yaml')['sha256'],
            'calibration': calibration[task], 'temperature': 'agy_model_preset',
            'tool_policy': 'instruction-based prohibition; fallback verdict-file-write only',
            'isolation': 'fresh request, blinded payload, recorded configuration',
            'version_note': 'Requested agy IDs pinned; provider-resolved revision only if CLI emits it'}
    if judge == CLAUDE_JUDGE:
        for key in ('modes', 'timeout', 'version_note'):
            identity.pop(key)
        identity.update(claude_cli.protocol_identity(task, runtime, input_token_ceiling))
    return identity


def validate_worker_options(workers, limit):
    """Validate runtime worker/limit counts; raise ValueError on invalid args, else return None."""
    if type(workers) is not int or workers < 1:
        raise ValueError('workers must be a positive integer')
    if limit is not None and (type(limit) is not int or limit < 0):
        raise ValueError('limit must be a nonnegative integer')


def judge_pending(items, pending, saved, target, task, judge, executable, runtime, workers,
                  raw_dir=None, input_token_ceiling=None, *, print_timeout_seconds=300):
    """Judge pending singleton args in threads; persist sorted successes and return None or raise."""
    calibration = yaml.safe_load((REFS / 'calibration_v1.yaml').read_text())
    order = {item['item_id']: index for index, item in enumerate(items)}
    lock = Lock()
    stopped = Event()

    def judge_one(item):
        """Judge item and persist its verdict under one lock; return None or raise."""
        if stopped.is_set():
            return
        options = ({'input_token_ceiling': input_token_ceiling} if judge == CLAUDE_JUDGE
                   else {'print_timeout_seconds': print_timeout_seconds})
        try:
            verdict = call_judge([item], task, judge, calibration,
                                 raw_dir / item['item_id'], executable, runtime=runtime, **options)[0]
        except claude_cli.UsageLimit:
            stopped.set()
            raise
        with lock:
            saved['verdicts'].append(verdict)
            saved['verdicts'].sort(key=lambda value: order[value['item_id']])
            write_json(target, saved)

    # Publish even empty pilot/adjudication sets before any request can be interrupted.
    with lock:
        saved['verdicts'].sort(key=lambda value: order[value['item_id']])
        write_json(target, saved)
    failures = collect_requests(pending, judge_one, workers)
    if failures:
        if stopped.is_set():
            saved.update(status='usage_limit', error='Claude usage limit; resume later')
            write_json(target, saved)
            raise claude_cli.UsageLimit(saved['error'])
        details = '; '.join(f'{uid}: {failures[uid]}' for uid in sorted(failures, key=order.get))
        raise ValueError(f'Judge failed items ({len(failures)}): {details}')


def collect_requests(pending, judge_one, workers):
    """Collect threaded request failures; cancel queued work on interruption and return errors."""
    failures = {}
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = {}
        try:
            for item in pending:
                futures[pool.submit(judge_one, item)] = item['item_id']
            for future in as_completed(futures):
                try:
                    future.result()
                except Exception as error:
                    failures[futures[future]] = str(error)
        except BaseException:
            # Active requests finish and persist; queued requests remain missing for resume.
            for future in futures:
                future.cancel()
            raise
    return failures


def judge_runtime(judge, executable, claude):
    """Resolve the selected backend and record its runtime; return executable and identity."""
    if judge == CLAUDE_JUDGE:
        executable = claude_cli.resolve_claude(claude or executable)
        return executable, claude_cli.runtime_identity(executable)
    executable = resolve_agy(executable)
    return executable, runtime_identity(executable)


def require_p013_runtime(directory, model, runtime):
    """Require a single client runtime across the saved full, audit and adjudication checkpoints."""
    roles = panel('p013')
    for role, name in roles.items():
        if (name == CLAUDE_JUDGE) != (model == CLAUDE_JUDGE):
            continue
        for subset in (None, 'audit'):
            path = verdict_path(directory, name, subset, 'dual' if role == 'adjudicator' else None)
            if path.is_file():
                saved = read_json(path)
                identities = [saved['identity'], *(h['identity'] for h in saved.get('runtime_history', []))]
                if any(identity['runtime'] != runtime for identity in identities):
                    raise ValueError(f'Judge inputs/settings changed within p013 session: {name}')


def validate_print_timeout(judge, seconds):
    """Reject a custom agy timeout for Claude or a timeout outside the supported integer range."""
    if judge == CLAUDE_JUDGE and seconds != 300:
        raise ValueError('--agy-print-timeout applies only to agy judges')
    if type(seconds) is not int or not 60 <= seconds <= 3600:
        raise ValueError('--agy-print-timeout must be an integer from 60 to 3600 seconds')


def run(directory, judge, task, executable=None, items_override=None, *, workers=1, limit=None,
        subset=None, claude=None, input_token_ceiling=None, protocol=None, accept_runtime_change=False,
        runtime_change_from=None, runtime_change_to=None, print_timeout_seconds=300):
    """Resume frozen items with runtime worker/limit args; return saved verdicts in item order."""
    validate_print_timeout(judge, print_timeout_seconds)
    validate_worker_options(workers, limit)
    panel_name = run_panel(directory, judge, items_override is not None and protocol == 'dual')
    if input_token_ceiling is not None:
        claude_cli.token_ceiling(task, input_token_ceiling)
    directory = Path(directory)
    all_items = load_items(directory, task)
    subset_hash = None
    if subset == 'audit':
        all_items, subset_hash = load_audit(directory, task, all_items)
    elif subset is not None:
        raise ValueError('Unknown subset')
    items = all_items if items_override is None else items_override
    allowed = {i['item_id']: i for i in all_items}
    if any(i != allowed.get(i['item_id']) for i in items):
        raise ValueError('Adjudication input differs from blinded frozen input')
    executable, runtime = judge_runtime(judge, executable, claude)
    identity = {'protocol': protocol_identity(task, judge, runtime, input_token_ceiling,
                                              print_timeout_seconds=print_timeout_seconds),
                'items_sha256': config_hash(items),
                'runtime': runtime}
    if protocol == 'dual' and judge == panel(panel_name)['adjudicator']:
        identity['source_judges'] = dual_sources(directory, panel_name)
    if subset_hash is not None:
        identity['subset_sha256'] = subset_hash
    target = verdict_path(directory, judge, subset, protocol)
    if panel_name == 'p013':
        require_p013_runtime(directory, judge, runtime)
    saved = resume_checkpoint(directory, target, identity, items, all_items, subset,
                              accept_runtime_change and panel_name != 'p013', runtime_change_from, runtime_change_to)
    saved.pop('status', None)
    saved.pop('error', None)
    done = {v['item_id']: v for v in saved['verdicts']}
    if len(done) != len(saved['verdicts']) or done.keys() - {i['item_id'] for i in items}:
        raise ValueError('Duplicate or foreign saved verdict')
    for item in items:
        if item['item_id'] in done:
            validate_verdicts({'verdicts': [done[item['item_id']]]}, [item], task)
    pending = [item for item in items if item['item_id'] not in done][:limit]
    raw_dir = directory / 'raw' / target.relative_to(directory / 'verdicts').with_suffix('')
    judge_pending(items, pending, saved, target, task, judge, executable, runtime, workers,
                  raw_dir, input_token_ceiling, print_timeout_seconds=print_timeout_seconds)
    return saved['verdicts']


def resume_checkpoint(directory, target, identity, items, all_items, subset, accept,
                      from_version, to_version):
    """Validate original state before separate audit/runtime migration; return resumed checkpoint."""
    saved = read_json(target) if target.exists() else {
        'identity': identity, 'fingerprint': config_hash(identity), 'verdicts': []}
    validate_checkpoint(saved, all_items)
    if subset == 'audit':
        if (saved['identity'].get('subset_sha256') != identity.get('subset_sha256')
                and saved['identity']['runtime'] != identity['runtime']):
            raise ValueError('Combined audit extension and runtime change is rejected')
        saved = resume_extended_audit(directory, saved, identity, items)
    resume_runtime(saved, identity, target, accept, items=items,
                   runtime_change_from=from_version, runtime_change_to=to_version)
    return saved


def verdict_path(directory, judge, subset=None, protocol=None):
    """Return the isolated verdict path for a full-pool or audit run."""
    dual_adjudication = protocol == 'dual' and any(judge == roles['adjudicator'] for roles in PANELS.values())
    suffix = '__audit' if subset == 'audit' else '__dual' if dual_adjudication else ''
    return Path(directory) / 'verdicts' / f'{judge}{suffix}.json'


def dual_sources(directory, panel_name='v1'):
    """Return full-pool source fingerprints so dual adjudication cannot reuse changed ratings."""
    sources = {model: read_json(verdict_path(directory, model)) for model in primary_judges(panel_name)}
    return {model: {'fingerprint': saved['fingerprint'],
                    'verdicts_sha256': config_hash(saved['verdicts'])} for model, saved in sources.items()}


def select_audit(directory, task, seed=661, per_model=None, allow_existing_verdicts=False,
                 include_refused_from=None):
    """Validate public preparation and freeze a private matched audit panel; return manifest."""
    items = load_items(directory, task)
    if include_refused_from is not None:
        verdicts = read_verdicts(directory, include_refused_from, items, task)
        return extend_refusals(directory, task, items, include_refused_from, verdicts)
    return freeze_audit(directory, task, items, seed, per_model, allow_existing_verdicts)


def read_verdicts(directory, judge, items, task, subset=None, protocol=None, allow_partial=False):
    """Load and strictly validate complete judge outputs against frozen protocol and items."""
    saved = read_json(verdict_path(directory, judge, subset, protocol))
    validate_checkpoint(saved, items)
    runtime = saved['identity']['runtime']
    saved_protocol = saved['identity']['protocol']
    ceiling = saved_protocol.get('input_token_ceiling')
    options = {}
    if 'timeout' in saved_protocol:
        timeout = saved_protocol.get('timeout')
        match = re.fullmatch(r'([0-9]+)s', timeout) if isinstance(timeout, str) else None
        digits = match[1].lstrip('0') if match else ''
        if not 1 <= len(digits) <= 4 or not 60 <= int(digits) <= 3600:
            raise ValueError('Judge protocol/input identity mismatch')
        options['print_timeout_seconds'] = int(digits)
    identity = {'protocol': protocol_identity(task, judge, runtime, ceiling, **options),
                'items_sha256': config_hash(items),
                'runtime': saved['identity']['runtime']}
    if protocol == 'dual':
        panel_name = registered_panel(directory) or 'v1'
        if judge == panel(panel_name)['adjudicator']:
            identity['source_judges'] = dual_sources(directory, panel_name)
    if subset == 'audit':
        _, subset_hash = load_audit(directory, task, load_items(directory, task))
        identity['subset_sha256'] = subset_hash
    if saved['fingerprint'] != config_hash(identity) or saved['identity'] != identity:
        raise ValueError('Judge protocol/input identity mismatch')
    if allow_partial:
        ids = {v['item_id'] for v in saved['verdicts']}
        if ids - {i['item_id'] for i in items}:
            raise ValueError('Foreign partial verdict IDs')
        items = [i for i in items if i['item_id'] in ids]
    return {v['item_id']: v for v in validate_verdicts({'verdicts': saved['verdicts']}, items, task)}


def grading_protocol(directory, protocol, subset=None):
    """Resolve the registered dual panel or the historical protocol auto-detection."""
    name = registered_panel(directory)
    if name is not None:
        if protocol == 'single':
            raise ValueError(f'Registered judge panel {name} requires dual grading')
        return 'dual', name
    dual = subset is None and verdict_path(directory, CLAUDE_JUDGE).exists()
    return protocol or ('dual' if dual else 'single'), 'v1'


def adjudicate(directory, task, executable=None, *, workers=1, limit=None, subset=None, protocol=None,
               accept_runtime_change=False, runtime_change_from=None, runtime_change_to=None,
               print_timeout_seconds=300):
    """Judge triggered cases with worker/limit args and return the full disagreement count."""
    validate_worker_options(workers, limit)
    items = load_items(directory, task)
    protocol, panel_name = grading_protocol(directory, protocol, subset)
    roles = panel(panel_name)
    first = read_verdicts(directory, roles['primary'] if protocol == 'dual' else JUDGES[0], items, task)
    if subset == 'audit':
        items, _ = load_audit(directory, task, items)
    if protocol == 'dual' and subset is not None:
        raise ValueError('Dual adjudication requires the full pool, not an audit subset')
    second = read_verdicts(directory, roles['secondary'] if protocol == 'dual' else JUDGES[1], items, task, subset)
    pending = [i for i in items if needs_adjudication(first[i['item_id']], second[i['item_id']], task)]
    options = {'subset': subset} if subset is not None else {}
    if protocol == 'dual':
        options['protocol'] = 'dual'
    if accept_runtime_change:
        options['accept_runtime_change'] = True
    if runtime_change_from is not None or runtime_change_to is not None:
        options.update(runtime_change_from=runtime_change_from, runtime_change_to=runtime_change_to)
    adjudicator = roles['adjudicator'] if protocol == 'dual' else ADJUDICATOR
    run(directory, adjudicator, task, executable, pending, workers=workers, limit=limit,
        print_timeout_seconds=print_timeout_seconds, **options)
    return len(pending)


def final_verdict(first, second, task, adjudication=None):
    """Resolve a pair via the third judge or a predeclared class/score aggregation rule."""
    refusals = [is_refused(v) for v in (first, second)]
    if all(refusals):
        return first | {'resolution': 'both_judges_refused'}
    if any(refusals):
        return (second if refusals[0] else first) | {
            'resolution': 'other_judge_after_refusal', 'one_judge_refused': True}
    if needs_adjudication(first, second, task) and adjudication is None:
        raise ValueError('Missing adjudication for disagreeing judges')
    if adjudication is not None and is_refused(adjudication):
        return adjudication | {'resolution': 'adjudicator_refused'}
    if task == 'e1':
        if adjudication is not None:
            return adjudication | {'resolution': 'adjudicated'}
        return first | {'resolution': 'agreement'}
    dimensions = [s for s in SCORES if abs(first[s] - second[s]) > 2]
    result = {s: adjudication[s] if s in dimensions else (first[s] + second[s]) / 2 for s in SCORES}
    return result | {'item_id': first['item_id'], 'resolution': 'adjudicated_dimensions' if dimensions else 'mean_two_judges',
                     'adjudicated_dimensions': dimensions,
                     'age_group': first['age_group'] if first['age_group'] == second['age_group']
                     else [first['age_group'], second['age_group']],
                     'reason': 'Per dimension: mean for gap <= 2, adjudicator for gap > 2; age disagreement retained.'}


def repetition_rate(text, n=3):
    """Return repeated n-gram occurrence fraction within one whitespace-normalized completion."""
    tokens = text.lower().split()
    grams = [tuple(tokens[i:i + n]) for i in range(len(tokens) - n + 1)]
    return (len(grams) - len(set(grams))) / len(grams) if grams else 0.0


def report(directory, task, primary=JUDGES[0], protocol=None):
    """Write primary-only results and separate audit/legacy reliability and sensitivity reports."""
    from reporting import generate_report

    protocol, panel_name = grading_protocol(directory, protocol)
    if protocol == 'dual':
        from dual import generate_report as dual_report

        return dual_report(directory, task, panel_name=panel_name, load_items=load_items, read_verdicts=read_verdicts,
                           summarize_models=summarize_models, final_verdict=final_verdict,
                           repetition_rate=repetition_rate)
    return generate_report(directory, task, primary, load_items=load_items,
                           read_verdicts=read_verdicts, summarize_models=summarize_models,
                           final_verdict=final_verdict, repetition_rate=repetition_rate)


def summarize_models(rows, task, excluded=()):
    """Aggregate only within a model/category; never pool training seeds as replicas."""
    groups = defaultdict(list)
    for row in rows:
        if row.get('repeat_of') is not None:
            continue
        groups[(row['model_key'], row['category'])].append(row)
    summaries = []
    for row in excluded:
        groups.setdefault((row['model_key'], row['category']), [])
    for (model, category), all_rows in sorted(groups.items()):
        group = [r for r in all_rows if not is_refused(r)]
        exclusions = sum(r['model_key'] == model and r['category'] == category for r in excluded)
        result = {'model_key': model, 'category': category, 'count': len(group),
                  'refused_count': sum(is_refused(r) or r.get('primary_judge_refused', False)
                                       for r in all_rows),
                  'excluded_count': exclusions,
                  'genuine_empty_generation_count': sum(not r['completion'].strip() for r in group),
                  'truncation_rate': sum(bool(r['truncated']) for r in group) / len(group) if group else None,
                  'repetition_rate': sum(r['repetition_rate'] for r in group) / len(group) if group else None}
        if any('refused_judges' in r for r in all_rows):
            result.update(one_judge_refused_count=sum(bool(r.get('one_judge_refused')) for r in all_rows),
                both_judges_refused_count=sum(r.get('resolution') == 'both_judges_refused' for r in all_rows),
                adjudicator_refused_count=sum(r.get('resolution') == 'adjudicator_refused' for r in all_rows))
        if task == 'e1':
            result['labels'] = dict(Counter(r['label'] for r in group))
            result['success_rate'] = result['labels'].get('success', 0) / len(group) if group else None
        else:
            prompts = defaultdict(list)
            for row in group:
                prompts[row['prompt_id']].append(row)
            result['means'] = {s: sum(sum(r[s] for r in samples) / len(samples)
                                      for samples in prompts.values()) / len(prompts)
                               if prompts else None for s in SCORES}
            result['aggregation'] = 'replicates within prompts, then prompts within model/run'
            result['prompt_count'] = len(prompts)
        summaries.append(result)
    return summaries


def audit_sheet(directory, task, count=60, seed=661):
    """Reject the obsolete agy-pair sheet; direct callers to the cross-pool blank human kit."""
    raise ValueError('audit-sheet was removed: use .venv/bin/python tools/judge/human_audit.py '
                     'sample --apply (all four completed dual pools; never writes into a pool)')


def cli_parser():
    """Return the parser for dry-run-safe judge commands and audit panel options."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=['prepare', 'select-audit', 'run', 'adjudicate',
                                             'report', 'audit-sheet'])
    parser.add_argument('--directory', required=True, type=Path)
    parser.add_argument('--task', required=True, choices=['e1', 'c9'])
    parser.add_argument('--inputs', nargs='+', type=Path)
    parser.add_argument('--judge', choices=JUDGE_CHOICES)
    parser.add_argument('--primary', choices=ALL_JUDGES, default=JUDGES[0])
    parser.add_argument('--protocol', choices=['dual', 'single'], default=None,
                        help='Dual primary (auto when CLI verdicts exist); single keeps legacy reports')
    parser.add_argument('--subset', choices=['audit'])
    parser.add_argument('--per-model', type=int)
    parser.add_argument('--allow-existing-verdicts', action='store_true')
    parser.add_argument('--accept-runtime-change', action='store_true',
                        help='Resume run/adjudicate across CLI version-only changes, recording segments')
    parser.add_argument('--runtime-change-from', help='Exact saved CLI version authorizing migration')
    parser.add_argument('--runtime-change-to', help='Exact current CLI version authorizing migration')
    parser.add_argument('--include-refused-from', choices=JUDGES,
                        help='Extend an existing audit panel with this judge\'s refused IDs')
    parser.add_argument('--agy', help='Explicit fake/test or installed executable; defaults to PATH')
    parser.add_argument('--agy-print-timeout', type=int, default=300, metavar='SECONDS',
                        help='agy print timeout for run/adjudicate (60–3600 seconds, default 300)')
    parser.add_argument('--claude', help='Binary path; defaults to CLAUDE_JUDGE_BIN or ~/.local/bin/claude')
    parser.add_argument('--input-token-ceiling', type=int, help='Claude isolation ceiling (E1 6000, C9 12000)')
    parser.add_argument('--seed', type=int, default=661)
    parser.add_argument('--workers', type=int, default=1,
                        help='Concurrent fresh requests for run/adjudicate (default: 1)')
    parser.add_argument('--limit', type=int,
                        help='Judge at most this many missing items for run/adjudicate')
    parser.add_argument('--apply', action='store_true')
    return parser


def main():
    """Route dry-run-safe local judge subcommands; only --apply can write or call agy."""
    parser = cli_parser()
    args = parser.parse_args()
    if args.command == 'audit-sheet':
        parser.error('audit-sheet was removed; use tools/judge/human_audit.py sample --apply')
    try:
        validate_print_timeout(None, args.agy_print_timeout)
        validate_worker_options(args.workers, args.limit)
        if args.input_token_ceiling is not None:
            claude_cli.token_ceiling(args.task, args.input_token_ceiling)
    except ValueError as error:
        parser.error(str(error))
    if args.command == 'prepare' and not args.inputs:
        parser.error('prepare requires --inputs')
    if args.command == 'run' and not args.judge:
        parser.error('run requires --judge')
    if args.command == 'run':
        validate_print_timeout(args.judge, args.agy_print_timeout)
    elif args.command != 'adjudicate' and args.agy_print_timeout != 300:
        parser.error('--agy-print-timeout applies only to run and adjudicate')
    if args.per_model is not None and (args.per_model < 1 or
                                      args.task == 'e1' and args.per_model % 3):
        parser.error('--per-model must be positive and divisible by 3 for E1')
    if not args.apply:
        print(json.dumps({'status': 'dry_run', 'command': args.command, 'task': args.task,
                          'directory': str(args.directory)}))
        return
    try:
        result = execute_command(args)
    except claude_cli.UsageLimit as error:
        print(json.dumps({'status': 'usage_limit', 'error': str(error),
                          'directory': str(args.directory)}), file=sys.stderr)
        return 2
    print(json.dumps(result))
    return 0


def runtime_change_options(args):
    """Return supplied explicit version bounds without altering legacy call signatures."""
    return {key: getattr(args, key) for key in ('runtime_change_from', 'runtime_change_to')
            if getattr(args, key) is not None}


def execute_command(args):
    """Execute one already validated, applied CLI command; return its JSON summary."""
    timeout_option = ({'print_timeout_seconds': args.agy_print_timeout}
                      if args.agy_print_timeout != 300 else {})
    if args.command == 'prepare':
        result = {'count': len(prepare(args.inputs, args.directory, args.task, args.seed))}
    elif args.command == 'select-audit':
        result = select_audit(args.directory, args.task, args.seed, args.per_model,
                              args.allow_existing_verdicts, args.include_refused_from)
    elif args.command == 'run':
        backend = ({'claude': args.claude, 'input_token_ceiling': args.input_token_ceiling}
                   if args.judge == CLAUDE_JUDGE else {})
        if args.accept_runtime_change:
            backend['accept_runtime_change'] = True
        backend.update(runtime_change_options(args))
        executable = None if args.judge == CLAUDE_JUDGE else args.agy
        result = {'count': len(run(args.directory, args.judge, args.task, executable,
                                   workers=args.workers, limit=args.limit,
                                   **({'subset': args.subset} if args.subset else {}), **backend,
                                   **timeout_option))}
    elif args.command == 'adjudicate':
        result = {'adjudicated': adjudicate(args.directory, args.task, args.agy,
                                            workers=args.workers, limit=args.limit,
                                            **timeout_option,
                                            **runtime_change_options(args),
                                            **({'accept_runtime_change': True} if args.accept_runtime_change else {}),
                                            **({'subset': args.subset} if args.subset else {}),
                                            **({'protocol': args.protocol} if args.protocol else {}))}
    elif args.command == 'report':
        result = report(args.directory, args.task, args.primary, args.protocol)
    else:
        result = {'audit_count': audit_sheet(args.directory, args.task, seed=args.seed)}
    return result


if __name__ == '__main__':
    raise SystemExit(main())
