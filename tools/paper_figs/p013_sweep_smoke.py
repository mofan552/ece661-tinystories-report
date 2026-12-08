"""Exercise the deployed CUDA worker on tiny local checkpoints under one target stack."""

import json
import os
import platform
import subprocess
import sys
from importlib.metadata import version
from pathlib import Path

import torch
from tools.paper_figs import p013_sweep_worker as worker
from transformers import AutoModelForCausalLM, GPT2Config, GPTNeoConfig


def build_plan(root):
    """Save seeded Neo and GPT-2 snapshots, the synthetic vocabulary and one prompt per set."""
    common = dict(vocab_size=64, eos_token_id=63, pad_token_id=63, bos_token_id=63)
    configs = {
        'neo': GPTNeoConfig(**common, num_layers=2, hidden_size=16, num_heads=2,
                            attention_types=[[['global', 'local'], 1]], max_position_embeddings=512),
        'gpt2': GPT2Config(**common, n_layer=2, n_embd=16, n_head=2, n_positions=512),
    }
    torch.manual_seed(661)
    models = {}
    for name, config in configs.items():
        snapshot = root / name
        AutoModelForCausalLM.from_config(config).save_pretrained(snapshot, safe_serialization=True)
        file = snapshot / 'model.safetensors'
        models[name] = dict(snapshot_dir=str(snapshot), model_weights=[
            dict(file=file.name, bytes=file.stat().st_size, sha256=worker.digest(file))])
    vocab = root / 'allowed.json'
    ids = [3, 7, 15, 18, 25, 32, 41, 63]
    vocab.write_text(json.dumps(dict(allowed_ids=ids)))
    plan = dict(synthetic_smoke=True, commit_sha=os.environ['TS_GIT_SHA'], eos_token_id=63,
                vocabulary=dict(path=str(vocab), sha256=worker.digest(vocab), count=len(ids)),
                models=models, prompts={s: dict(bos_off={'p': [1, 2] * n})
                                        for s, n in [('ascii', 220), ('pdf', 222)]})
    (root / 'plan.json').write_text(json.dumps(plan))
    return plan, frozenset(ids)


def verify(root, plan, allowed, stack, name):
    """Check fresh GPU receipts and all generated rows for both prompt sets and four variants."""
    task = os.environ.get('SLURM_ARRAY_TASK_ID', 'local')
    manifest = json.loads((root / 'manifests' / stack / name / (task + '.json')).read_text())
    settings = list(worker.extension_settings([stack], smoke=True))
    assert {(s.mask, s.early_stopping, s.horizon) for s in settings} == {
        ('top10k', False, 'h64'), ('full', True, 'h64'),
        ('top10k', True, 'h64'), ('full', False, 'long')}
    assert manifest['gpu'] and not manifest['settings_skipped']
    assert set(manifest['settings_run']) == {s.setting_id for s in settings}
    assert manifest['vocab_mask_semantics'] == worker.MASK_SEMANTICS
    for setting in settings:
        prompts = plan['prompts'][setting.prompt_set]['bos_off']
        kwargs = manifest['generate_kwargs'][setting.setting_id]
        assert kwargs['num_beams'] == 5 and kwargs['early_stopping'] is setting.early_stopping
        assert kwargs['max_new_tokens'] == (
            {pid: 512 - len(ids) for pid, ids in prompts.items()} if setting.horizon == 'long' else 64)
        worker.read_setting(setting.path(root, name), setting, prompts, plan['eos_token_id'],
                            allowed if setting.mask == 'top10k' else None, expected_count=1)


def main(stack):
    """Use this stack's interpreter for both model families and fail on any worker or output error."""
    print(f'{stack} python={platform.python_version()} torch={torch.__version__} '
          f'transformers={version("transformers")} tokenizers={version("tokenizers")} '
          f'cuda={torch.version.cuda}', flush=True)
    if not __debug__:
        raise RuntimeError('Smoke checks require Python assertions enabled')
    root = Path(os.environ['TMPDIR']) / stack
    root.mkdir()
    plan, allowed = build_plan(root)
    for name in plan['models']:
        subprocess.run([sys.executable, worker.__file__, '--plan', str(root / 'plan.json'),
                        '--stack', stack, '--model', name, '--extension', '--smoke-test',
                        '--beams', '5', '--dtypes', 'fp32', '--bos', 'off', '--no-repeat', '0',
                        '--prompt-sets', 'ascii,pdf', '--out', str(root)], check=True)
        verify(root, plan, allowed, stack, name)


if __name__ == '__main__':
    main(sys.argv[1])
