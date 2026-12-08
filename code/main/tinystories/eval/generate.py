"""Duke-only P005 generation CLI; dry run unless --apply, no implicit downloads of data."""

import argparse
import fcntl
import json
import os
import re
import sys
from contextlib import contextmanager
from datetime import datetime
from pathlib import Path

import torch
import yaml

from tinystories.eval.contamination import screen
from tinystories.eval.decoding import decode_batch, decoding_parameters, prepare_item
from tinystories.eval.paper_variants import ASCII_PROMPTS, PAPER_SETS, frozen_ascii, vocabulary
from tinystories.eval.samples import freeze_samples, json_rows, prompt_seed
from tinystories.eval.tokenizer_contract import tokenizer_signature, verify_tokenizer
from tinystories.eval.weights import checked_weights, resolved_weight_files
from tinystories.io_utils import (
    atomic_file,
    config_hash,
    file_info,
    read_json,
    safe_name,
    write_json,
)
from tinystories.paths import configure_cache, get_paths

ROOT = Path(__file__).resolve().parents[4]
REFS = ROOT / 'references/eval'
REGISTRY = ROOT / 'code/main/configs/eval_models.yaml'
DATA_CONFIG = ROOT / 'code/main/configs/data.yaml'
SETS = ('e1', 'e2_greedy', 'e2_temp1', 'c9')


@contextmanager
def locked(path):
    """Hold an exclusive POSIX lock at path, serializing shared freeze/publication."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('a') as stream:
        fcntl.flock(stream, fcntl.LOCK_EX)
        yield


def load_yaml(path):
    """Read a YAML source file and return its content without executing tags."""
    return yaml.safe_load(Path(path).read_text(encoding='utf-8'))


def frozen_prompts(refs=REFS):
    """Check all frozen source hashes and return source identities; fail on drift."""
    frozen = read_json(refs / 'freeze_v1.json')
    if frozen['status'] != 'frozen_before_generation':
        raise ValueError('Prompt set is not frozen')
    required = {'calibration_v1.yaml', 'rubrics_v1.yaml', 'fig9_11_prompts.yaml',
                'new_prompts_v1.yaml', 'gpteval_prompts_v1.yaml'}
    if set(frozen['files']) != required:
        raise ValueError('Prompt freeze must bind all five prompt/rubric/calibration assets')
    actual = {name: file_info(refs / name)['sha256'] for name in frozen['files']}
    if actual != frozen['files']:
        raise ValueError('Prompt files differ from freeze_v1.json')
    return {'files': actual, 'freeze': file_info(refs / 'freeze_v1.json')}


def checked_corpora(paths, data_config):
    """Verify prepared story, subset and V1 provenance hashes; return input identities."""
    manifest = read_json(paths.processed / 'manifest.json')
    if manifest['config']['dataset'] != data_config['dataset']:
        raise ValueError('Pinned original V1 dataset revision differs from P004')
    names = ['stories_train.jsonl', 'stories_val.jsonl']
    names += [f'{s}_ids.txt' for s in
              ['train_topk', *(f'train_random_s{s}' for s in range(661, 666))]]
    actual = {name: file_info(paths.processed / name) for name in names}
    if any(info != manifest['outputs'].get(name) for name, info in actual.items()):
        raise ValueError('Prepared corpus/subset hash differs from P004/P007 manifest')
    raw = file_info(paths.raw / 'TinyStories-train.txt')
    if raw != manifest['source_files']['TinyStories-train.txt']:
        raise ValueError('Original V1 raw corpus hash differs from pinned P004 source')
    return {'processed': actual, 'raw': raw, 'dataset': data_config['dataset'],
            'manifest': file_info(paths.processed / 'manifest.json')}


def contamination_gate(directory, paths, prompts_identity, corpora_identity):
    """Publish or hash-verify the shared pre-generation screen; block lexical hits."""
    fingerprint = config_hash({'prompts': prompts_identity, 'corpora': corpora_identity,
                               'algorithm': 'lexical_v2_12w_30pct_whole'})
    target = directory / 'contamination_report.json'
    with locked(directory / '.contamination.lock'):
        if target.exists():
            report = read_json(target)
            check = dict(report)
            digest = check.pop('report_sha256')
            if report['fingerprint'] != fingerprint or config_hash(check) != digest:
                raise ValueError('Stale or corrupt contamination report; choose a fresh run')
        else:
            prompts = load_yaml(REFS / 'new_prompts_v1.yaml')
            prompts += [p for p in load_yaml(REFS / 'gpteval_prompts_v1.yaml')
                        if p['source'] == 'new_v1']
            corpora = {s: json_rows(paths.processed / f'stories_{s}.jsonl')
                       for s in ('train', 'val')}
            report = screen(prompts, corpora)
            report.update(fingerprint=fingerprint, source_identity=corpora_identity,
                          inspection='Nearest text is retained for manual human review; '
                                     'all six-word hits are reported; boilerplate never bypasses blocking rules.')
            report['report_sha256'] = config_hash(report)
            write_json(target, report)
    if not report['passed']:
        raise ValueError('Lexical contamination gate failed: inspect contamination_report.json; '
                         'revise and refreeze prompts before any model generation')
    return file_info(target)


def build_items(task, samples=None):
    """Return paired model-independent prompt records for a generation set."""
    if task.startswith('e2'):
        return [dict(row, item_id=row['track'] + ':' + row['id']) for row in samples['samples']]
    if task == 'e1' or task in PAPER_SETS:
        name = ASCII_PROMPTS if task == 'e1_paper_ascii' else 'fig9_11_prompts.yaml'
        prompts = load_yaml(REFS / name)
        if task == 'e1':
            prompts += load_yaml(REFS / 'new_prompts_v1.yaml')
        return [dict(prompt_id=p['id'], item_id=p['id'], category=p['category'],
                     prompt=p['text'], seed=prompt_seed(p['id'])) for p in prompts]
    return [dict(prompt_id=p['id'], item_id=f"{p['id']}:s{seed}", prompt=p['text'],
                 seed=seed, sample_index=seed, category='story')
            for p in load_yaml(REFS / 'gpteval_prompts_v1.yaml') for seed in range(3)]


def saved_rows(directory, task, items, manifest):
    """Validate restart rows and their hashes; return verified prefix and done flag."""
    target = directory / f'{task}.jsonl'
    expected = [row['item_id'] for row in items]
    if len(set(expected)) != len(expected):
        raise ValueError('Duplicate generation item IDs')
    recover_publication(directory, task, items, manifest)
    entry = manifest['outputs'].get(task)
    if entry is None:
        if target.exists():
            raise ValueError('Unregistered output exists; choose a fresh run directory')
        return [], False
    identity = config_hash({'items': items, 'decoding': decoding_parameters(task)})
    if entry['input_sha256'] != identity:
        raise ValueError('Generation inputs changed; choose a fresh run directory')
    if not target.exists() or file_info(target) != entry['file']:
        raise ValueError('Output hash mismatch; refusing skip/resume')
    rows = list(json_rows(target))
    if [r.get('item_id') for r in rows] != expected[:len(rows)] or len(rows) != entry['count']:
        raise ValueError('Output IDs/count mismatch')
    if any(not r.get('exclusion') and 'completion' not in r for r in rows):
        raise ValueError('Incomplete generation record')
    done = len(rows) == len(items)
    if entry['status'] == 'done' and not done:
        raise ValueError('Incomplete file marked done')
    return rows, done


def recover_publication(directory, task, items, manifest):
    """Finish an interrupted output+manifest transaction only after all identities verify."""
    pending = directory / f'.{task}_pending.json'
    if not pending.exists():
        return
    saved = read_json(pending)
    identity = config_hash({'items': items, 'decoding': decoding_parameters(task)})
    if saved['fingerprint'] != manifest['fingerprint'] or saved['entry']['input_sha256'] != identity:
        raise ValueError('Pending generation identity mismatch')
    target, staged = directory / f'{task}.jsonl', directory / f'.{task}_next.jsonl'
    if staged.exists() and file_info(staged) == saved['entry']['file']:
        os.replace(staged, target)
    if not target.exists() or file_info(target) != saved['entry']['file']:
        raise ValueError('Pending generation output hash mismatch')
    manifest['outputs'][task] = saved['entry']
    write_json(directory / 'manifest.json', manifest)
    pending.unlink()


def publish_rows(directory, task, rows, items, manifest):
    """Publish a checksum-bound recoverable output+manifest transaction; return nothing."""
    staged = directory / f'.{task}_next.jsonl'
    with atomic_file(staged) as stream:
        for row in rows:
            stream.write(json.dumps(row, ensure_ascii=False, allow_nan=False) + '\n')
    entry = {
        'input_sha256': config_hash({'items': items, 'decoding': decoding_parameters(task)}),
        'count': len(rows), 'expected': len(items), 'file': file_info(staged),
        'status': 'done' if len(rows) == len(items) else 'partial',
        'exclusions': sum(bool(r.get('exclusion')) for r in rows),
        'truncations': sum(bool(r.get('truncated')) for r in rows),
        'expected_item_ids': [row['item_id'] for row in items],
        'genuine_empty_generation_count': sum(not r.get('exclusion') and
                                              not r.get('completion', '').strip() for r in rows)}
    write_json(directory / f'.{task}_pending.json',
               {'fingerprint': manifest['fingerprint'], 'entry': entry})
    recover_publication(directory, task, items, manifest)


def generate_set(model, tokenizer, items, task, directory, manifest, batch_size=8):
    """Resume one set in bounded batches; save only decoded continuations and metadata."""
    if batch_size < 1:
        raise ValueError('Batch size must be positive')
    rows, done = saved_rows(directory, task, items, manifest)
    if done:
        return
    variant = manifest.get('inputs', {}).get('variant', {})
    allowed = variant.get('vocabulary', {}).get('allowed_ids')
    settings = decoding_parameters(task)
    for start in range(len(rows), len(items), batch_size):
        batch = [prepare_item(row, tokenizer, task, bos=variant.get('bos', False))
                 for row in items[start:start + batch_size]]
        active = [row for row in batch if not row.get('exclusion')]
        outputs = iter(decode_batch(model, active, tokenizer.eos_token_id, settings['do_sample'], allowed))
        for row in batch:
            row.update(decoding=dict(settings), task=task)
            if not row.get('exclusion'):
                ids = next(outputs)
                row.update(completion=tokenizer.decode(ids, skip_special_tokens=True,
                                                       clean_up_tokenization_spaces=False),
                           generated_token_ids=ids, generated_tokens=len(ids),
                           stop_reason='eos' if ids[-1] == tokenizer.eos_token_id else 'length',
                           truncated=ids[-1] != tokenizer.eos_token_id)
                row['decoding']['max_new_tokens'] = row['max_new_tokens']
                row.pop('input_ids')
            rows.append(row)
        publish_rows(directory, task, rows, items, manifest)


def model_identity(spec, paths):
    """Return a pinned HF identity or trusted local final-checkpoint content hash."""
    if spec['kind'] == 'released':
        if not re.fullmatch('[0-9a-f]{40}', spec['revision']):
            raise ValueError(f"{spec['key']}: TODO resolve immutable HF revision on Duke")
        return {'name': spec['name'], 'revision': spec['revision']}
    checkpoint = paths.root / spec['checkpoint'] / 'state.pt'
    return {'checkpoint': spec['checkpoint'], 'state': file_info(checkpoint)}


def load_model(spec, paths, data_config, device='cuda'):
    """Load fp32 weights onto the requested device; return an eval model and pinned tokenizer."""
    from transformers import AutoModelForCausalLM, AutoTokenizer, GPTNeoForCausalLM

    from tinystories.model import build_config
    from tinystories.train import load_config

    tokenizer_spec = data_config['tokenizer']
    if spec['key'] == 'gpt2_xl':
        tokenizer_spec = spec
    tokenizer = AutoTokenizer.from_pretrained(tokenizer_spec['name'],
                                              revision=tokenizer_spec['revision'])
    if spec['key'] == 'gpt2_xl':
        proof = {'status': 'gpt2_xl_e1_only', 'actual': tokenizer_signature(tokenizer)}
    elif spec['kind'] == 'released':
        released = AutoTokenizer.from_pretrained(spec['name'], revision=spec['revision'])
        proof = verify_tokenizer(released, tokenizer)
        proof['released_source'] = {'name': spec['name'], 'revision': spec['revision']}
    else:
        proof = {'status': 'pinned_training_tokenizer', 'actual': tokenizer_signature(tokenizer)}
    tokenizer._p005_identity = dict(proof, tokenizer_source={
        'name': tokenizer_spec['name'], 'revision': tokenizer_spec['revision']})
    if spec['kind'] == 'released':
        model = AutoModelForCausalLM.from_pretrained(spec['name'], revision=spec['revision'],
                                                    torch_dtype=torch.float32)
    else:
        checkpoint = paths.root / spec['checkpoint'] / 'state.pt'
        state = torch.load(checkpoint, map_location='cpu', weights_only=False)
        config = load_config(ROOT / spec['config'], spec['overrides'])
        if state['config_hash'] != config_hash(config) or state['train_split'] != config['train_split']:
            raise ValueError('Final checkpoint does not match matrix config/subset')
        model = GPTNeoForCausalLM(build_config(**config['model']))
        model.load_state_dict(state['model'], strict=True)
    if model.config.vocab_size != len(tokenizer):
        raise ValueError('Model/tokenizer vocabulary mismatch')
    loaded = model.float().to(device).eval()
    loaded._p005_weights = resolved_weight_files(spec, paths)
    return loaded, tokenizer


def run_model(spec, tasks, directory, paths, identity, data_config, args, samples):
    """Serialize one model job, validate identities and generate its requested missing sets."""
    if spec['key'] == 'gpt2_xl' and any(not task.startswith('e1') for task in tasks):
        raise ValueError('GPT2-XL is E1-only')
    for group in task_groups(tasks, args):
        target = directory / safe_name(spec['key'])
        jobs = {task: build_items(task, samples) for task in group}
        inputs = identity | {'model': model_identity(spec, paths), 'spec': spec,
                             'commit_sha': args.git_sha,
                             'decoding': {task: decoding_parameters(task) for task in SETS},
                             'tokenizer': data_config['tokenizer'] if spec['key'] != 'gpt2_xl' else
                             {'name': spec['name'], 'revision': spec['revision']}}
        if group[0] in PAPER_SETS or args.bos or args.vocab_mask != 'full':
            task = group[0]
            target = directory / 'outputs' / spec['key'] / variant_name(task, args)
            selection = vocabulary(paths.processed) if args.vocab_mask == 'top10k' else None
            inputs['variant'] = generation_variant(task, args, selection)
            if task in PAPER_SETS:
                jobs = {'e1': jobs[task]}
        run_sets(target, jobs, inputs, spec, paths, data_config, args)


def generation_variant(task, args, selection):
    """Describe the exact prompt and decoding inputs shared with control consumers."""
    variant = dict(prompt_set=task, bos=args.bos, vocab_mask=args.vocab_mask)
    if task == 'e1_paper_ascii':
        variant['ascii_prompts'] = frozen_ascii(REFS)
    if args.vocab_mask == 'top10k':
        variant['vocabulary'] = selection
    return variant


def variant_name(task, args):
    """Return the directory component for one set and its requested decoding options."""
    return task + ('__bos' if args.bos else '') + ('__top10k' if args.vocab_mask == 'top10k' else '')


def task_groups(tasks, args):
    """Group legacy sets in their original directory and isolate each variant."""
    if args.bos or args.vocab_mask != 'full':
        return [[task] for task in tasks]
    legacy = [task for task in tasks if task not in PAPER_SETS]
    return ([legacy] if legacy else []) + [[task] for task in tasks if task in PAPER_SETS]


def run_sets(target, jobs, inputs, spec, paths, data_config, args):
    """Generate the missing rows of a single locked manifest and record completion."""
    with locked(target / '.generation.lock'):
        fingerprint = config_hash(inputs)
        manifest_path = target / 'manifest.json'
        manifest = read_json(manifest_path) if manifest_path.exists() else {
            'schema_version': 3, 'fingerprint': fingerprint, 'inputs': inputs, 'outputs': {}}
        if manifest['fingerprint'] != fingerprint:
            raise ValueError('Model/inputs changed; choose a fresh evaluation run')
        write_json(manifest_path, manifest)
        missing = [task for task in jobs if not saved_rows(target, task, jobs[task], manifest)[1]]
        record = {'status': 'running', 'command': sys.argv, 'commit_sha': args.git_sha,
                  'seed': 661, 'remote_dir': str(target), 'model_key': spec['key'], 'sets': list(jobs)}
        write_json(target / 'run.json', record)
        try:
            if missing:
                model, tokenizer = load_model(spec, paths, data_config)
                manifest['tokenizer_verification'] = tokenizer._p005_identity
                weights = getattr(model, '_p005_weights', None)
                if manifest['outputs'] and manifest.get('model_weights') != weights:
                    raise ValueError('Resume checkpoint differs from generation model_weights')
                manifest['model_weights'] = checked_weights(weights)
                write_json(manifest_path, manifest)
                for task in missing:
                    generate_set(model, tokenizer, jobs[task], task, target, manifest, args.batch_size)
                del model
                torch.cuda.empty_cache()
            checked_weights(manifest.get('model_weights'))
            record['status'] = 'done'
        except BaseException as error:
            record.update(status='failed', error=f'{type(error).__name__}: {error}')
            raise
        finally:
            write_json(target / 'run.json', record)


def parse_sets(value):
    """Expand e2 to greedy+temperature1, preserving unique valid requested set names."""
    result = []
    for name in value.split(','):
        for task in ('e2_greedy', 'e2_temp1') if name == 'e2' else (name,):
            if task not in (*SETS, *PAPER_SETS):
                raise ValueError(f'Unknown set: {task}')
            if task not in result:
                result.append(task)
    return result


def main():
    """Parse CLI, print a write-free preview or run generation on an allocated Duke GPU."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('model_key')
    parser.add_argument('--sets', default='e1,e2,c9')
    parser.add_argument('--run-id', default=f'eval-{datetime.now():%Y%m%d}-generate')
    parser.add_argument('--registry', type=Path, default=REGISTRY)
    parser.add_argument('--bos', action='store_true')
    parser.add_argument('--vocab-mask', choices=('full', 'top10k'), default='full')
    parser.add_argument('--batch-size', type=int, default=8)
    parser.add_argument('--git-sha', default=os.environ.get('TS_GIT_SHA', ''))
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    tasks = parse_sets(args.sets)
    models = load_yaml(args.registry)['models']
    models = models if args.model_key == 'all' else [m for m in models if m['key'] == args.model_key]
    if not models or args.batch_size < 1:
        parser.error('Unknown model or nonpositive batch size')
    safe_name(args.run_id)
    families = {s: s.split('_', 1)[0] for s in tasks}
    plan = {m['key']: [s for s in tasks if families[s] in m['sets']] for m in models}
    models = [m for m in models if plan[m['key']]]
    plan = {key: sets for key, sets in plan.items() if sets}
    frozen_prompts()
    if 'e1_paper_ascii' in tasks:
        frozen_ascii(REFS)
    if not args.apply or not models:
        print(json.dumps({'status': 'dry_run', 'run_id': args.run_id, 'models': plan}))
        return
    if not os.environ.get('SLURM_JOB_ID') or not torch.cuda.is_available():
        parser.error('--apply requires an allocated Duke SLURM GPU; no local experiments')
    if not re.fullmatch('[0-9a-f]{40}', args.git_sha):
        parser.error('--git-sha / TS_GIT_SHA must identify the committed rsync snapshot')
    execute_job(models, plan, args)


def execute_job(models, plan, args):
    """Record the whole Duke job, including preflight failures, then resume requested models."""
    configure_cache()
    paths, data_config = get_paths(), load_yaml(DATA_CONFIG)
    directory = paths.runs / args.run_id
    scoped = any(t in PAPER_SETS for tasks in plan.values() for t in tasks) or (
        args.bos or args.vocab_mask != 'full')
    status_plan = {f'{key}/{variant_name(task, args)}': [task]
                   for key, tasks in plan.items() for task in tasks} if scoped else plan
    matrix_path = os.environ.get('TS_P013_GENERATION_MATRIX')
    matrix = generation_matrix(Path(matrix_path)) if matrix_path else None
    if matrix is not None and any(matrix.get(k) != v for k, v in status_plan.items()):
        raise ValueError('Generation request is outside the registered matrix')

    def report(**changes):
        """Bind each status transition to the complete design and on-disk evidence."""
        update_job(directory, args, expected=matrix, verify=lambda label: generation_verified(
            directory, label, args.git_sha), **changes)

    report(plan=status_plan)
    try:
        identity, samples = prepare_job(directory, paths, data_config, models, plan)
        for spec in models:
            key = spec['key']
            groups = [[task] for task in plan[key]] if scoped else [plan[key]]
            for group in groups:
                label = f'{key}/{variant_name(group[0], args)}' if scoped else key
                try:
                    run_model(spec, group, directory, paths, identity, data_config, args, samples)
                except BaseException as error:
                    report(model=label, error=f'{type(error).__name__}: {error}')
                    raise
                report(model=label, completed_sets=group)
    except BaseException as error:
        report(error=f'{type(error).__name__}: {error}')
        raise


def prepare_job(directory, paths, data_config, models, plan):
    """Resolve all pins, verify sources, screen new prompts and freeze paired E2 inputs."""
    for spec in models:
        model_identity(spec, paths)
    if all(task in PAPER_SETS for tasks in plan.values() for task in tasks):
        return {'prompts': frozen_prompts()}, None
    corpora = checked_corpora(paths, data_config)
    prompts = frozen_prompts()
    identity = {'prompts': prompts, 'corpora': corpora,
                'contamination_report': contamination_gate(directory, paths, prompts, corpora)}
    samples = None
    if any(task.startswith('e2') for tasks in plan.values() for task in tasks):
        with locked(directory / '.samples.lock'):
            samples = freeze_samples(directory, paths.processed, paths.raw / 'TinyStories-train.txt',
                                     data_config['dataset'])
    return identity, samples


def generation_matrix(path):
    """Read the model/task/decoding design supplied to the one-based array."""
    parser = argparse.ArgumentParser()
    parser.add_argument('model')
    parser.add_argument('--sets', required=True, choices=PAPER_SETS)
    parser.add_argument('--bos', action='store_true')
    parser.add_argument('--vocab-mask', choices=('top10k', 'full'), default='full')
    expected = {}
    for line in path.read_text().splitlines():
        row = parser.parse_args(line.split())
        label = f'{row.model}/{variant_name(row.sets, row)}'
        if label in expected:
            raise ValueError(f'Duplicate generation matrix row: {label}')
        expected[label] = [row.sets]
    return expected


def generation_verified(root, label, sha):
    """Check model/arm/commit, manifest fingerprint and completed output bytes."""
    target = root / 'outputs' / label
    try:
        manifest = read_json(target / 'manifest.json')
        inputs = manifest['inputs']
        checked_weights(manifest.get('model_weights'))
        variant = inputs['variant']
        name = variant['prompt_set'] + ('__bos' if variant['bos'] else '') + (
            '__top10k' if variant['vocab_mask'] == 'top10k' else '')
        entry = manifest['outputs']['e1']
        return (label == inputs['spec']['key'] + '/' + name and inputs['commit_sha'] == sha
                and variant['prompt_set'] in PAPER_SETS and type(variant['bos']) is bool
                and variant['vocab_mask'] in ('full', 'top10k')
                and manifest['fingerprint'] == config_hash(inputs) and entry['status'] == 'done'
                and entry['count'] == entry['expected'] == 24 and entry['file'] == file_info(target / 'e1.jsonl'))
    except (OSError, KeyError, ValueError, TypeError):
        return False


def register_requests(record, expected, plan):
    """Preserve completed work only for the exact requested task set."""
    if expected is not None:
        expected_keys = sorted(expected)
        if 'expected_models' in record and record['expected_models'] != expected_keys:
            raise ValueError('Expected matrix changed; choose a new run ID')
        record['expected_models'] = expected_keys
        record['status_scope'] = 'complete_matrix'
        for name, sets in expected.items():
            existing = record['models'].get(name, {})
            if set(existing.get('sets', [])) != set(sets):
                record['models'][name] = {'sets': sets, 'status': 'pending'}
    if plan is not None:
        for name, sets in plan.items():
            existing = record['models'].get(name, {})
            if existing.get('status') != 'done' or set(existing['sets']) != set(sets):
                record['models'][name] = {'sets': sets, 'status': 'pending'}


def update_job(directory, args, plan=None, model=None, error=None, expected=None, verify=None, completed_sets=None):
    """Merge requested model states into a shared lock-protected run record."""
    with locked(directory / '.run.lock'):
        target = directory / 'run.json'
        record = read_json(target) if target.exists() else {
            'status': 'running', 'command': sys.argv, 'commit_sha': args.git_sha,
            'seed': 661, 'remote_dir': str(directory), 'models': {},
            'status_scope': 'only jobs requested so far, not the full matrix'}
        if record['commit_sha'] != args.git_sha:
            raise ValueError('Run SHA changed; choose a new run ID')
        if (expected is not None or 'expected_models' in record) and verify is None:
            raise ValueError('A matrix verifier is required')
        register_requests(record, expected, plan)
        if model:
            entry = record['models'][model]
            if completed_sets is not None and set(entry['sets']) != set(completed_sets):
                return  # A newer request already replaced this task set under the same lock.
            entry['status'] = 'failed' if error else 'done'
            if error:
                entry['error'] = error
            else:
                entry.pop('error', None)
        failed = next((entry for entry in record['models'].values()
                       if entry['status'] == 'failed'), None)
        if error or failed:
            record.update(status='failed', error=error or failed.get('error', 'Model job failed'))
        else:
            expected_keys = record.get('expected_models')
            if expected_keys is not None:
                complete = bool(expected_keys) and all(
                    record['models'].get(name, {}).get('status') == 'done'
                    for name in expected_keys)
                if complete and verify is not None:
                    complete = all(verify(name) for name in expected_keys)
            else:
                complete = bool(record['models']) and all(
                    m['status'] == 'done' for m in record['models'].values())
            record['status'] = 'done' if complete else 'running'
            record.pop('error', None)
        write_json(target, record)


if __name__ == '__main__':
    main()
