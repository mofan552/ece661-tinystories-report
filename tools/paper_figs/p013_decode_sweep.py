"""Prepare, score and diagnose the exploratory Figures 9–11 decoding sweep."""

import argparse
import itertools
import json
import os
import platform
import tempfile
from pathlib import Path

import torch
import transformers
from tools.paper_figs import p013_beam_check as beam
from tools.paper_figs import p013_sweep_ext as ext
from tools.paper_figs import p013_sweep_worker as worker
from tools.paper_figs.common import REFS, ROOT, write_csv
from tools.paper_figs.matching import RULES
from tools.paper_figs.p013_inputs import load_panel
from tools.paper_figs.p013_sweep_rank import ARMS as ARMS
from tools.paper_figs.p013_sweep_rank import parse_arms, rank_bound
from tools.paper_figs.p013_sweep_rank import read_csv as read_csv
from tools.paper_figs.p013_sweep_worker import Setting, read_setting
from transformers import AutoTokenizer
from transformers.utils.hub import cached_file

from tinystories.eval.decoding import prepare_item
from tinystories.eval.generate import DATA_CONFIG, REGISTRY, load_model, load_yaml, model_identity
from tinystories.eval.overlap_io import require_duke
from tinystories.eval.paper_variants import ASCII_PROMPTS
from tinystories.eval.weights import checked_weights
from tinystories.io_utils import file_info, read_json, write_json
from tinystories.paths import get_paths

STATUS = 'post hoc, exploratory, not registered'
ARCHIVE = ROOT / 'key-results/p013_repro_fix/beam_check'
VOCABULARY = ARCHIVE.parent / 'top10k_vocabulary.json'
VOCAB_SHA256 = worker.VOCAB_SHA256
MAIN_CELLS = ARCHIVE.parent / 'decode_sweep/score/sweep_cells.csv'
BASE_AXES = ('stack', 'beams', 'dtype', 'bos', 'no_repeat', 'prompt_set')
STANDARD = {'released_1m', 'released_3m', 'released_8m', 'released_28m', 'released_33m'}
STACKS = ('current', 'y2023')
REFERENCE = Setting('current', 5, 'fp32', 'off', 0, 'ascii')


def encoded(texts, tokenizer, bos):
    """Args: texts maps prompt IDs to strings, tokenizer encodes, bos toggles EOS prefix.
    Returns: Registered untruncated E1 token IDs per prompt.
    """
    result = {}
    for pid, text in texts.items():
        item = prepare_item({'prompt': text}, tokenizer, 'e1', bos=bos)
        if item.get('exclusion'):
            raise ValueError(f"Invalid prefix {pid}: {item['exclusion']}")
        result[pid] = item['input_ids']
    return result


def inspect_model(spec, paths, data, sets, **load_options):
    """Args: registry spec, Duke paths, data config and literal sets. Returns: Model record and IDs."""
    identity = model_identity(spec, paths)
    model, tokenizer = load_model(spec, paths, data, **load_options)
    if tokenizer.eos_token_id != 50256:
        raise ValueError(f"Unexpected tokenizer EOS for {spec['key']}")
    weights = checked_weights(model._p005_weights)
    # cached_file preserves the snapshot path; resolve() would follow the blob symlink.
    filename = weights[0]['file']
    selected = cached_file(identity['name'], filename, revision=identity['revision'],
                           local_files_only=True)
    snapshot = Path(selected).parents[len(Path(filename).parts) - 1]
    record = dict(key=spec['key'], **identity, snapshot_dir=str(snapshot), model_weights=weights)
    worker.verify_snapshot(record)
    prompts = {name: {'bos_off': encoded(texts, tokenizer, False),
                      'bos_on': encoded(texts, tokenizer, True)} for name, texts in sets.items()}
    return record, prompts


def prepare(destination, sha, extension=False):
    """Args: destination is a new plan.json and sha the deployed revision. Returns: None."""
    pdf, columns, _, _, _ = load_panel(REFS)
    sets = dict(pdf={pid: row['text'] for pid, row in pdf.items()},
                ascii={row['id']: row['text'] for row in load_yaml(REFS / ASCII_PROMPTS)})
    registry = {spec['key']: spec for spec in load_yaml(REGISTRY)['models']}
    paths, data = get_paths(), load_yaml(DATA_CONFIG)
    models, prompts = {}, None
    options = dict(device='cpu') if extension else {}
    vocabulary = None
    if extension:
        vocabulary = dict(path=str(VOCABULARY), sha256=VOCAB_SHA256, count=10001)
        worker.load_allowed(vocabulary, 50256)
    for key in columns.values():
        models[key], ids = inspect_model(registry[key], paths, data, sets, **options)
        if prompts is not None and ids != prompts:
            raise ValueError(f'Prompt token IDs differ across models: {key}')
        prompts = ids
    plan = dict(status=STATUS, source_url=beam.SOURCE, commit_sha=sha, prompts=prompts,
                models=models, eos_token_id=50256)
    if vocabulary:
        plan['vocabulary'] = vocabulary
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=destination.parent) as stage:
        staged = Path(stage) / 'plan.json'
        write_json(staged, plan)
        os.link(staged, destination)  # atomic publication, including concurrent no-clobber


def settings(stacks=STACKS):
    """Args: selected stack names. Returns: Iterator over their decoding settings."""
    for stack, beams, repeat in [('current', (1, 2, 3, 4, 5, 6, 8, 10, 16), (0, 3)),
                                 ('y2023', (1, 3, 5, 10), (0,))]:
        if stack not in stacks:
            continue
        for values in itertools.product(beams, ('fp32', 'fp16'), ('off', 'on'), repeat, ('ascii', 'pdf')):
            yield Setting(stack, *values)


def check_grid(root, models, stacks=STACKS, grid=None):
    """Args: root contains generations for models. Returns: None or raises with every missing path."""
    paths = (s.path(root, key) for s in (grid or settings)(stacks) for key in models)
    missing = [str(path) for path in paths if not path.is_file()]
    if missing:
        raise FileNotFoundError('Missing sweep files:\n' + '\n'.join(missing))


def manifest_coverage(directory, stack, key, plan_sha, hashes, versions, gpus, ext_plan=None):
    """Args: model task directory, identities and provenance ledgers. Returns: Attested setting IDs."""
    covered = set()
    for path in sorted(directory.glob('*.json')):
        task = read_json(path)
        if (task['stack'], task['model'], task['plan_sha256']) != (stack, key, plan_sha):
            raise ValueError(f'Worker stack, model or plan_sha256 mismatch: {path}')
        runtime = {field: task[field] for field in ('python', 'torch', 'transformers', 'tokenizers')}
        if not all(isinstance(v, str) and v for v in [*runtime.values(), task['gpu']]):
            raise ValueError(f'Missing worker version or GPU: {path}')
        if versions.setdefault(stack, runtime) != runtime:
            raise ValueError(f'Inconsistent worker versions within {stack}: {path}')
        gpus.add(task['gpu'])
        task_ids = set()
        for field in ('settings_run', 'settings_skipped'):
            ids = task[field]
            if not isinstance(ids, list) or not all(isinstance(s, str) for s in ids):
                raise ValueError(f'Invalid {field}: {path}')
            task_ids.update(ids)
        if ext_plan is not None:
            ext.check_manifest(task, task_ids, ext_plan, path)
        covered.update(task_ids)
        hashes[str(path)] = file_info(path)
    return covered


def worker_provenance(args, models, hashes, grid=None, ext_plan=None):
    """Args: scoring inputs, model keys and hash ledger. Returns: Verified per-stack runtimes."""
    versions = {}
    plan_sha = hashes[str(args.plan)]['sha256']
    for stack in args.stacks:
        expected = list((grid or settings)([stack]))
        gpus = set()
        for key in models:
            directory = args.sweep / 'manifests' / stack / key
            covered = manifest_coverage(directory, stack, key, plan_sha, hashes, versions, gpus, ext_plan)
            missing = [str(s.path(args.sweep, key)) for s in expected if s.setting_id not in covered]
            if missing:
                raise ValueError('Settings absent from worker manifests:\n' + '\n'.join(missing))
        versions[stack]['gpu'] = next(iter(gpus)) if len(gpus) == 1 else sorted(gpus)
    return versions


def control_arm(setting):
    """Args: setting selects a sweep arm. Returns: Archived control arm name or None."""
    if (setting.mask, setting.early_stopping, setting.horizon) != ('full', False, 'h64'):
        return None
    if setting.stack == 'current' and (setting.dtype, setting.bos, setting.no_repeat) == ('fp32', 'off', 0):
        return {1: 'greedy_h64_check', 5: 'beam5_h64'}.get(setting.beams)
    return None


def control_rows(path, hashes, issues):
    """Args: archive JSONL, hash and issue ledgers. Returns: Readable archived token rows."""
    rows = {}
    try:
        hashes[str(path)] = file_info(path)
        lines = path.read_text(encoding='utf-8').splitlines()
    except (OSError, UnicodeError) as exc:
        hashes.setdefault(str(path), None)
        issues.append(dict(file=str(path), error=str(exc)))
        return rows
    for number, line in enumerate(lines, 1):
        try:
            row = json.loads(line)
            pid = row['prompt_id']
            rows[pid] = None if pid in rows else row['token_ids']
        except (TypeError, KeyError, ValueError) as exc:
            issues.append(dict(file=str(path), line=number, error=str(exc)))
    return rows


def compare_control(control, cell, setting, observed, archived):
    """Args: control accumulator, printed cell, setting and both ID lists. Returns: None."""
    if 'by_prompt_set' in control:
        counts = control['by_prompt_set'].setdefault(setting.prompt_set, dict(compared=0, identical=0))
        counts['compared'] += 1
        counts['identical'] += int(observed == archived)
    control['compared'] += 1
    if observed != archived:
        control['mismatches'].append(dict(cell_id=cell['cell_id'], column=cell['column_header'],
                                         prompt_set=setting.prompt_set, setting_id=setting.setting_id,
                                         observed=observed, archived=archived))
        control['all_equal'] = False


def column_records(root, setting, key, cells, plan, tokenizer, controls, hashes, long_counts=None, allowed=None):
    """Args: sweep inputs for one column/setting plus control/hash ledgers. Returns: Scored rows."""
    prefixes = plan['prompts'][setting.prompt_set]['bos_' + setting.bos]
    path = setting.path(root, key)
    tokens = read_setting(path, setting, prefixes, plan['eos_token_id'], allowed if setting.mask == 'top10k' else None)
    hashes[str(path)] = file_info(path)
    arm = control_arm(setting)
    if arm:
        control_path = ARCHIVE / 'generations' / arm / setting.prompt_set / f'{key}.jsonl'
        archived = control_rows(control_path, hashes, controls[arm]['input_issues'])
    rows = []
    for cell in cells:
        pid, cid = cell['row_prompt_id'], cell['cell_id']
        completion = tokenizer.decode(tokens[pid], skip_special_tokens=True, clean_up_tokenization_spaces=False)
        flags = beam.match_flags(cell['continuation'], completion, setting.setting_id, cid)
        row = dict(cell_id=cid, prompt_id=pid, column=cell['column_header'], model=key,
                   setting_id=setting.setting_id, **{k: getattr(setting, k) for k in BASE_AXES})
        row.update({name: flags[f'{name}_{setting.setting_id}'] for name in RULES})
        rows.append(row)
        if arm:
            compare_control(controls[arm], cell, setting, tokens[pid], archived.get(pid))
    if setting.horizon == 'long':
        path = ARCHIVE / 'generations/beam5_long' / setting.prompt_set / f'{key}.jsonl'
        issues = []
        archived = control_rows(path, hashes, issues)
        if issues:
            raise ValueError(f'Invalid long-horizon archive: {issues}')
        by_set = long_counts.setdefault(setting.prompt_set, {})
        for field, value in ext.compare_long(rows, cells, tokens, archived, tokenizer).items():
            by_set[field] = by_set.get(field, 0) + value
    return rows


def counts(setting, rows, column):
    """Args: setting, scored rows and column or pooled label. Returns: All three match counts."""
    return dict(setting_id=setting.setting_id, **{k: getattr(setting, k) for k in BASE_AXES}, column=column, total=len(rows),
                **{rule: sum(row[rule] for row in rows) for rule in RULES})


def summarize(records, totals, columns, controls, stacks):
    """Args: scored grid, per-setting totals, columns and control ledger. Returns: JSON summary."""
    column_results = {}
    for column in columns:
        selected = [r for r in totals if r['column'] == column]
        best = max(r['boundary'] for r in selected)
        ever = sorted({r['cell_id'] for r in records if r['column'] == column and r['boundary']})
        reference = next((r['boundary'] for r in selected if r['setting_id'] == REFERENCE.setting_id), None)
        column_results[column] = dict(best_count=best, best_settings=sorted(
            r['setting_id'] for r in selected if r['boundary'] == best),
            ever_matched=len(ever), ever_matched_cell_ids=ever, reference_count=reference)
    winners = {}
    for stack in stacks:
        candidates = [r for r in totals if r['column'] == 'all' and r['stack'] == stack]
        winners[stack] = min(candidates, key=lambda r: (-r['boundary'], r['setting_id']))
    for control in controls.values():
        control['mismatch_count'] = len(control['mismatches'])
        control['identical'] = control['compared'] - control['mismatch_count']
    return dict(status=STATUS, metric='boundary', stacks=stacks,
                reference_setting=REFERENCE.setting_id if 'current' in stacks else None,
                columns=column_results, controls=controls, best_per_stack=winners,
                stack_tie_break='lexicographically first setting_id among tied boundary counts')


def collect_scores(args, grid, columns, cells, plan, tokenizer, hashes, allowed):
    """Score every planned setting and accumulate control and long-horizon comparisons."""
    by_column = {c: [r for r in cells if r['column_header'] == c] for c in columns}
    arms = ('beam5_h64',) if args.command == 'score-ext' else ('beam5_h64', 'greedy_h64_check')
    long_counts = {}
    controls = {k: dict(all_equal=True, compared=0, mismatches=[], input_issues=[])
                for k in arms if 'current' in args.stacks}
    if args.command == 'score-ext':
        controls['beam5_h64']['by_prompt_set'] = {}
    records, totals = [], []
    for setting in grid(args.stacks):
        panel = []
        for column, key in columns.items():
            rows = column_records(args.sweep, setting, key, by_column[column], plan, tokenizer,
                                  controls, hashes, long_counts, allowed)
            totals.append(counts(setting, rows, column))
            panel.extend(rows)
        totals.append(counts(setting, panel, 'all'))
        totals.append(counts(setting, [r for r in panel if r['model'] in STANDARD], 'standard_five'))
        records.extend(panel)
    return records, totals, controls, long_counts


def score(args, out, sha):
    """Args: score CLI inputs, staging directory and commit. Returns: None after writing reports."""
    plan = read_json(args.plan)
    prompts, columns, cells, _, files = load_panel(REFS)
    if (plan['commit_sha'] != sha or set(columns.values()) != plan['models'].keys()
            or plan['eos_token_id'] != 50256):
        raise ValueError('Sweep plan differs from deployed commit, model grid or EOS')
    extension = args.command == 'score-ext'
    grid = worker.extension_settings if extension else settings
    check_grid(args.sweep, columns.values(), args.stacks, grid)
    for variants in plan['prompts'].values():
        if any(ids.keys() != prompts.keys() for ids in variants.values()):
            raise ValueError('Plan prompt IDs differ from printed grid')
    spec = load_yaml(DATA_CONFIG)['tokenizer']
    tokenizer = AutoTokenizer.from_pretrained(spec['name'], revision=spec['revision'], local_files_only=True)
    hashes = {str(p): file_info(p) for p in [args.plan, DATA_CONFIG, REGISTRY, *files]}
    allowed = None
    if extension:
        record = plan['vocabulary']
        if record['count'] != 10001 or record['sha256'] != VOCAB_SHA256:
            raise ValueError('Unexpected planned vocabulary')
        allowed = frozenset(worker.load_allowed(record, plan['eos_token_id']))
        hashes[str(MAIN_CELLS)] = file_info(MAIN_CELLS)
        hashes[record['path']] = file_info(Path(record['path']))
    versions = worker_provenance(args, columns.values(), hashes, grid, plan if extension else None)
    records, totals, controls, long_counts = collect_scores(args, grid, columns, cells, plan, tokenizer, hashes, allowed)
    summary = summarize(records, totals, columns, controls, args.stacks)
    if extension:
        ext.extension_summary(records, totals, summary, MAIN_CELLS, long_counts)
        summary['setting_axes'] = {
            s.setting_id: dict(stack=s.stack, prompt_set=s.prompt_set, vocab_mask=s.mask,
                               early_stopping=s.early_stopping, horizon=s.horizon) for s in grid(args.stacks)}
    fields = ['cell_id', 'prompt_id', 'column', 'model', 'stack', 'setting_id',
              'beams', 'dtype', 'bos', 'no_repeat', 'prompt_set', *RULES]
    write_csv(out / 'sweep_cells.csv', records, fields)
    write_csv(out / 'sweep_summary.csv', totals, list(totals[0]))
    write_json(out / 'sweep_summary.json', summary)
    write_json(out / 'manifest.json', dict(commit_sha=sha, status=STATUS, inputs=hashes, stacks=versions, scored_stacks=args.stacks,
               tokenizer=spec, python=platform.python_version(), torch=torch.__version__,
               transformers=transformers.__version__))


def main(argv=None):
    """Args: argv optionally overrides the CLI. Returns: None after preview or atomic publication."""
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    for name, flags in [('prepare', ('out-plan',)), ('prepare-ext', ('out-plan',)),
                        ('score', ('plan', 'sweep', 'out')), ('score-ext', ('plan', 'sweep', 'out')),
                        ('rank-bound', ('likelihood-root', 'beam-cells', 'out'))]:
        command = commands.add_parser(name)
        for flag in flags:
            command.add_argument('--' + flag, type=Path, required=True)
        if name == 'score':
            command.add_argument('--stacks', default=','.join(STACKS), type=lambda s: worker.axis(s, STACKS))
        if name == 'rank-bound':
            command.add_argument('--arms', type=parse_arms, default=ARMS)
            command.add_argument('--sweep-cells', type=Path, default=MAIN_CELLS)
        if name == 'score-ext':
            command.set_defaults(stacks=list(STACKS))
        command.add_argument('--apply', action='store_true')
    args = parser.parse_args(argv)
    destination = args.out_plan / 'plan.json' if args.command.startswith('prepare') else args.out
    if args.command == 'score' and destination.name == 'score' and tuple(args.stacks) != STACKS:
        destination = destination.with_name('score_' + '_'.join(args.stacks))
    if os.path.lexists(destination):
        parser.error(f'Destination already exists: {destination}')
    if not args.apply:
        print(json.dumps(dict(status='dry_run', command=args.command, destination=str(destination))))
        return
    sha = os.environ.get('TS_GIT_SHA', '')
    require_duke(sha)
    if args.command.startswith('prepare'):
        if os.environ.get('HF_HUB_OFFLINE') != '1':
            parser.error('prepare requires offline HF cache')
        if args.command == 'prepare' and not torch.cuda.is_available():
            parser.error('main sweep prepare requires allocated CUDA')
        prepare(destination, sha, extension=args.command == 'prepare-ext')
        return
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=destination.parent) as stage:
        staged = Path(stage) / 'output'
        if args.command.startswith('score'):
            score(args, staged, sha)
        else:
            rank_bound(args, staged)
        destination.mkdir()  # refuse a concurrent publisher
        os.replace(staged, destination)


if __name__ == '__main__':
    main()
