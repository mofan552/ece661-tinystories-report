"""Generate deterministic token IDs from a frozen plan under either Transformers stack."""

import argparse
import hashlib
import itertools
import json
import os
import platform
import tempfile
import time
from contextlib import contextmanager
from importlib.metadata import version
from pathlib import Path
from typing import NamedTuple

import torch
import transformers
from transformers import AutoModelForCausalLM, LogitsProcessor, LogitsProcessorList

VOCAB_SHA256 = '36cf8c44019320816c86f24745a07043a8b33075324434ead20cd69d990e98eb'
MASK_SEMANTICS = 'renormalized top-10K (log_softmax over allowed IDs)'


class Setting(NamedTuple):
    """One deterministic decoding configuration, shared by generation and scoring."""

    stack: str
    beams: int
    dtype: str
    bos: str
    no_repeat: int
    prompt_set: str
    mask: str = 'full'
    early_stopping: bool = False
    horizon: str = 'h64'

    def budget(self, prefix_length):
        """Return this horizon's new-token limit for an unpadded prefix length."""
        limit = 512 - prefix_length if self.horizon == 'long' else 64
        if prefix_length < 1 or limit < 1 or prefix_length + limit > 512:
            raise ValueError(f'Invalid prefix length for {self.horizon}: {prefix_length}')
        return limit

    @property
    def setting_id(self):
        """Args: self is a setting. Returns: Its stable on-disk identifier."""
        return (f's{self.stack}_b{self.beams}_{self.dtype}_bos{self.bos}'
                f'_nr{self.no_repeat}_{self.prompt_set}'
                + ('_top10k' if self.mask == 'top10k' else '')
                + ('_es1' if self.early_stopping else '')
                + ('_long' if self.horizon == 'long' else ''))

    def path(self, root, key):
        """Args: root is the sweep directory and key the model. Returns: JSONL path."""
        return root / 'generations' / self.stack / key / (self.setting_id + '.jsonl')

    def kwargs(self, eos, prefix_length=1):
        """Args: eos is the plan EOS token. Returns: All scalar generation arguments."""
        return dict(do_sample=False, num_beams=self.beams, num_return_sequences=1,
                    max_new_tokens=self.budget(prefix_length), eos_token_id=eos, pad_token_id=eos,
                    length_penalty=1.0, early_stopping=self.early_stopping, repetition_penalty=1.0,
                    no_repeat_ngram_size=self.no_repeat)


def extension_settings(stacks, smoke=False):
    """Yield the four five-beam variants per stack on both prompt sets."""
    for stack in stacks:
        control_horizon = 'long' if stack == 'y2023' or smoke else 'h64'
        variants = [('top10k', False, 'h64'), ('full', True, 'h64'),
                    ('top10k', True, 'h64'), ('full', False, control_horizon)]
        for variant, prompt_set in itertools.product(variants, ('ascii', 'pdf')):
            yield Setting(stack, 5, 'fp32', 'off', 0, prompt_set, *variant)


class VocabularyMask(LogitsProcessor):
    """Exclude disallowed token IDs from every parent beam."""

    def __init__(self, allowed):
        """Store allowed IDs and lazily materialize the mask on the model device."""
        self.allowed = frozenset(allowed)
        self.blocked = None

    def __call__(self, input_ids, scores):
        """Return conditional log probabilities over allowed tokens for each parent."""
        if (self.blocked is None or self.blocked.device != scores.device
                or self.blocked.numel() != scores.size(-1)):
            self.blocked = torch.ones(scores.size(-1), dtype=torch.bool, device=scores.device)
            self.blocked[list(self.allowed)] = False
        masked = scores.masked_fill(self.blocked, -torch.inf)
        if scores.dtype == torch.float16:
            return masked.float().log_softmax(dim=-1).to(scores.dtype)
        return masked.log_softmax(dim=-1)


def load_allowed(record, eos):
    """Read the planned vocabulary once and validate its digest, IDs, size and EOS."""
    raw = Path(record['path']).read_bytes()
    if hashlib.sha256(raw).hexdigest() != record['sha256']:
        raise ValueError('Vocabulary sha256 mismatch')
    ids = json.loads(raw)['allowed_ids']
    if (not isinstance(ids, list) or any(type(i) is not int or not 0 <= i <= eos for i in ids)
            or len(ids) != record['count'] or len(set(ids)) != len(ids) or eos not in ids):
        raise ValueError('Invalid planned vocabulary')
    return ids


def digest(path):
    """Args: path is a local file. Returns: Its SHA-256 without loading it into RAM."""
    value = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            value.update(block)
    return value.hexdigest()


def verify_snapshot(record):
    """Args: record identifies a pinned HF checkpoint. Returns: Its verified directory."""
    directory = Path(record['snapshot_dir'])
    weights = record['model_weights']
    names = {r['file'] for r in weights}
    if not weights or len(names) != len(weights):
        raise ValueError('Missing or duplicated weight files')
    candidates = ('model.safetensors', 'model.safetensors.index.json',
                  'pytorch_model.bin', 'pytorch_model.bin.index.json')
    on_disk = {p.relative_to(directory).as_posix() for p in directory.rglob('*')
               if p.name.endswith(('.safetensors', '.bin')) or p.name in candidates}
    if on_disk != names:
        raise ValueError(f'Weight inventory differs from plan: {sorted(on_disk ^ names)}')
    for row in weights:
        name = Path(row['file'])
        if name.is_absolute() or '..' in name.parts:
            raise ValueError(f'Invalid snapshot-relative path: {name}')
        path = directory / name
        if path.stat().st_size != row['bytes'] or digest(path) != row['sha256']:
            raise ValueError(f'Weight size or sha256 mismatch: {path}')
    # HF may prefer safetensors to a previously pinned bin checkpoint.
    selected = next((name for name in candidates if (directory / name).is_file()), None)
    if selected not in names:
        raise ValueError(f'Unverified checkpoint selection: {selected}')
    shards = set()
    if selected.endswith('.index.json'):
        shards = set(json.loads((directory / selected).read_text())['weight_map'].values())
    if names != shards | {selected}:
        raise ValueError(f'Checkpoint shard inventory differs from plan: {selected}')
    return directory


@contextmanager
def atomic_output(path):
    """Args: path is a final filename. Returns: Context yielding a unique staging stream."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, mode='w', encoding='utf-8',
                                     delete=False) as stream:
        temporary = Path(stream.name)
        try:
            yield stream
            stream.flush()
            os.fsync(stream.fileno())
            os.replace(temporary, path)
        finally:
            temporary.unlink(missing_ok=True)


def read_setting(path, setting, prompts, eos, allowed=None, expected_count=24):
    """Args: path, setting, prompts and eos define one JSONL contract. Returns: IDs by prompt."""
    rows = {}
    with path.open(encoding='utf-8') as stream:
        for line in stream:
            row = json.loads(line)
            pid, tokens = row['prompt_id'], row['new_token_ids']
            if (pid not in prompts or pid in rows or row['prompt_set'] != setting.prompt_set
                    or row['bos'] != setting.bos or not isinstance(tokens, list)
                    or not 1 <= len(tokens) <= setting.budget(len(prompts[pid])) or type(row['n_new_tokens']) is not int
                    or len(tokens) != row['n_new_tokens']
                    or any(type(t) is not int or not 0 <= t <= eos for t in tokens)
                    or eos in tokens[:-1] or row['stopped_on_eos'] is not (tokens[-1] == eos)
                    or (setting.mask == 'top10k' and row.get('vocab_mask_semantics') != MASK_SEMANTICS)
                    or (allowed is not None and not allowed.issuperset(tokens))
                    or (len(tokens) < setting.budget(len(prompts[pid])) and tokens[-1] != eos)):
                raise ValueError(f'Invalid generation row in {path}: {pid}')
            rows[pid] = tokens
    if len(prompts) != expected_count or rows.keys() != prompts.keys():
        raise ValueError(f'Incomplete prompt coverage: {path}')
    return rows


def complete(path, setting, prompts, eos, allowed=None, expected_count=24):
    """Args: path and expected row contract. Returns: Whether the setting is restartable."""
    try:
        read_setting(path, setting, prompts, eos, allowed, expected_count)
    except (FileNotFoundError, ValueError, KeyError, TypeError):
        return False
    return True


@torch.inference_mode()
def generate_file(path, model, setting, prompts, eos, processor=None):
    """Args: path, loaded model, setting, input IDs and EOS. Returns: None after publication."""
    processors = {}
    if setting.mask == 'top10k':
        if processor is None:
            raise ValueError('Masked generation requires the planned vocabulary')
        processors['logits_processor'] = LogitsProcessorList([processor])
    with atomic_output(path) as stream:
        for pid, prefix in prompts.items():
            ids = torch.tensor([prefix], dtype=torch.long, device=model.device)
            sequence = model.generate(input_ids=ids, attention_mask=torch.ones_like(ids),
                                      **setting.kwargs(eos, len(prefix)), **processors)
            tokens = sequence[0, len(prefix):].tolist()
            row = dict(prompt_id=pid, prompt_set=setting.prompt_set, bos=setting.bos,
                       new_token_ids=tokens, n_new_tokens=len(tokens), stopped_on_eos=tokens[-1] == eos)
            if processor is not None and setting.mask == 'top10k':
                row['vocab_mask_semantics'] = MASK_SEMANTICS
            stream.write(json.dumps(row) + '\n')


def task_settings(args, dtype):
    """Yield the settings assigned to one worker dtype by its matrix row."""
    if args.extension:
        if (args.beams, dtype, args.bos, args.no_repeat, args.prompt_sets) != (
                [5], 'fp32', ['off'], [0], ['ascii', 'pdf']):
            raise ValueError('Unexpected extension matrix axes')
        yield from extension_settings([args.stack], smoke=args.smoke_test)
    else:
        for axes in itertools.product(args.beams, args.bos, args.no_repeat, args.prompt_sets):
            beams, bos, no_repeat, prompt_set = axes
            yield Setting(args.stack, beams, dtype, bos, no_repeat, prompt_set)


def run_dtype(args, plan, directory, dtype, device, manifest, processor):
    """Args: task inputs, verified directory, dtype, device, manifest. Returns: None."""
    model = None
    eos = plan['eos_token_id']
    for setting in task_settings(args, dtype):
        prompts = plan['prompts'][setting.prompt_set]['bos_' + setting.bos]
        expected_count = 1 if args.smoke_test else 24
        if len(prompts) != expected_count:
            raise ValueError(f'Expected {expected_count} prompts for {setting.setting_id}')
        path = setting.path(args.out, args.model)
        manifest['generate_kwargs'][setting.setting_id] = setting.kwargs(eos)
        if setting.horizon == 'long':
            manifest['generate_kwargs'][setting.setting_id]['max_new_tokens'] = {
                pid: setting.budget(len(prefix)) for pid, prefix in prompts.items()}
        allowed = processor.allowed if setting.mask == 'top10k' else None
        if complete(path, setting, prompts, eos, allowed, expected_count):
            manifest['settings_skipped'].append(setting.setting_id)
            continue
        if model is None:
            model = AutoModelForCausalLM.from_pretrained(
                directory, local_files_only=True, torch_dtype=torch.float32).eval().to(device)
            if dtype == 'fp16':
                model.half()
        generate_file(path, model, setting, prompts, eos, processor)
        manifest['settings_run'].append(setting.setting_id)


def check_stack(stack):
    """Args: stack names the intended GPU software stack. Returns: None or raises on drift."""
    python = platform.python_version_tuple()[:2]
    torch_version = torch.__version__.split('+')[0]
    expected = {'current': (('3', '12'), '2.11', '4.57.6'),
                'y2023': (('3', '10'), '2.0.1', '4.29.2')}
    if stack == 'current':
        torch_version = '.'.join(torch_version.split('.')[:2])
    actual = python, torch_version, transformers.__version__
    if actual != expected[stack] or (stack == 'y2023' and version('tokenizers') != '0.13.3'):
        raise RuntimeError(f'{stack} stack mismatch: {actual}, tokenizers={version("tokenizers")}')


def run(args):
    """Args: args is a parsed worker invocation. Returns: Completed task manifest."""
    start = time.monotonic()
    raw = args.plan.read_bytes()
    plan = json.loads(raw)
    if not args.allow_cpu:
        check_stack(args.stack)
        if os.environ.get('TS_GIT_SHA', plan['commit_sha']) != plan['commit_sha']:
            raise ValueError('Worker deployment differs from the plan commit')
    if args.smoke_test and (not args.extension or plan.get('synthetic_smoke') is not True
                            or plan['eos_token_id'] >= 10000):
        raise ValueError('--smoke-test requires a synthetic tiny-vocabulary extension plan')
    record = plan['models'][args.model]
    directory = verify_snapshot(record)
    if not args.allow_cpu and not torch.cuda.is_available():
        raise RuntimeError('Sweep requires CUDA')
    device = 'cpu' if args.allow_cpu else 'cuda'
    manifest = dict(stack=args.stack, model=args.model, python=platform.python_version(),
                    torch=torch.__version__, transformers=transformers.__version__, tokenizers=version('tokenizers'),
                    gpu=torch.cuda.get_device_name() if device == 'cuda' else None,
                    plan_sha256=hashlib.sha256(raw).hexdigest(), model_weights=record['model_weights'],
                    settings_run=[], settings_skipped=[], generate_kwargs={},
                    tensor_kwargs='input_ids=[plan prefix]; attention_mask=ones_like(input_ids)')
    processor = None
    if args.extension:
        record = plan['vocabulary']
        if not args.smoke_test and record['sha256'] != VOCAB_SHA256:
            raise ValueError('Unexpected production vocabulary sha256')
        manifest['vocab_mask_semantics'] = MASK_SEMANTICS
        processor = VocabularyMask(load_allowed(record, plan['eos_token_id']))
        manifest['vocabulary'] = dict(sha256=record['sha256'], count=len(processor.allowed))
    for dtype in args.dtypes:
        run_dtype(args, plan, directory, dtype, device, manifest, processor)
    manifest['wall_seconds'] = time.monotonic() - start
    task = os.environ.get('SLURM_ARRAY_TASK_ID', 'local')
    path = args.out / 'manifests' / args.stack / args.model / (task + '.json')
    with atomic_output(path) as stream:
        json.dump(manifest, stream, indent=2)
    return manifest


def axis(raw, allowed, convert=str):
    """Args: raw CSV, allowed values and converter. Returns: Distinct validated values."""
    values = [convert(value) for value in raw.split(',')]
    if len(values) != len(set(values)) or any(value not in allowed for value in values):
        raise ValueError(f'Invalid sweep axis: {raw}')
    return values


def main(argv=None):
    """Args: argv optionally overrides process arguments. Returns: Completed task manifest."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--plan', required=True, type=Path)
    parser.add_argument('--stack', required=True, choices=('current', 'y2023'))
    parser.add_argument('--model', required=True)
    parser.add_argument('--out', required=True, type=Path)
    parser.add_argument('--beams', required=True, type=lambda s: axis(s, range(1, 17), int))
    parser.add_argument('--dtypes', required=True, type=lambda s: axis(s, ('fp16', 'fp32')))
    parser.add_argument('--bos', required=True, type=lambda s: axis(s, ('on', 'off')))
    parser.add_argument('--no-repeat', required=True, type=lambda s: axis(s, (0, 3), int))
    parser.add_argument('--prompt-sets', required=True, type=lambda s: axis(s, ('ascii', 'pdf')))
    parser.add_argument('--extension', action='store_true')
    parser.add_argument('--smoke-test', action='store_true',
                        help='Use a synthetic one-prompt plan, fixture mask and long horizon on both stacks')
    parser.add_argument('--allow-cpu', action='store_true', help='Use CPU for synthetic tests only')
    return run(parser.parse_args(argv))


if __name__ == '__main__':
    main()
