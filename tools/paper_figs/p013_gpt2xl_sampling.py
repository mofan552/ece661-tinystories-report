"""Post hoc, not registered. Default-pipeline sampling diagnostic for 24 GPT2-XL cells.

For each frozen PDF/ASCII prompt, score all six BOS-off, full-vocabulary arms:
as-printed/ASCII continuations crossed with B1/B2/B3 separators. B3 uses a period
and two newlines before the continuation on f9_07 and otherwise matches B2.
Jointly tokenize the prompt, separator and continuation. Length is feasible
iff prompt_tokens + span_tokens <= 50. In fp32, sum the conditional token log
probabilities renormalized over the top 50 (temperature 1, top_p 1); a token below
the cutoff gives -inf. Include cutoff ties as in Transformers' TopKLogitsWarper.
At each prompt draw 2,000 exact-span-length samples (CPU torch.Generator seeds
0..1999, inverse CDF). Percentile = fraction of sampled log probabilities <=
printed log probability. Compare decoded samples to the literal printed span by
strict, quote_unified and boundary prefix rules. Counts / 2,000 give empirical
rates at the fixed horizon, including for length-infeasible spans. Sampling runs
through EOS for this fixed-length reference. The real pipeline can stop at EOS.
A cell is excluded if no arm is both length-feasible and supported at every token.
Among eligible arms select the highest log probability (first arm on ties).
If its percentile fraction is < 0.01 the cell is implausible; otherwise consistent.
Also report the highest conditional probability ignoring the length restriction.
Measure effective settings and output length of one seeded, no-generation-argument
4.29.2 text-generation pipeline call on the registry checkpoint. The historical
configuration cited for the hypothesis is revision 33cdb5c0db5423c1879b1b9f16c352988e8754a8.
"""

import argparse
import fcntl
import math
import os
import re
from pathlib import Path
from unittest.mock import patch

import torch
import yaml

from tinystories.io_utils import config_hash, file_info, read_json, write_json
from tinystories.paths import DEFAULT_ROOT, get_paths

ROOT = Path(__file__).resolve().parents[2]
REFS = ROOT / 'references/eval'
REGISTRY = ROOT / 'code/main/configs/eval_models.yaml'
BEAM = ROOT / 'key-results/p013_repro_fix/beam_check/manifest.json'
COLUMN = 'GPT2-XL (1.5B)'
N = 2000
ARMS = [(quote, sep) for quote in ('as_printed', 'ascii') for sep in ('B1', 'B2', 'B3')]
EXPECTED = dict(do_sample=True, top_k=50, top_p=1.0, temperature=1.0, max_length=50, max_new_tokens=None)
SETS = ('pdf', 'ascii')
CLASSES = ('excluded', 'implausible', 'consistent')


def inputs():
    """Args: none. Returns: Registry spec, beam provenance and immutable analysis metadata."""
    spec, = (s for s in yaml.safe_load(REGISTRY.read_text())['models'] if s['key'] == 'gpt2_xl')
    beam = read_json(BEAM)['models']['gpt2_xl']
    if spec['name'] != 'openai-community/gpt2-xl' or any(spec[k] != v for k, v in beam['model'].items()):
        raise ValueError('GPT2-XL registry differs from frozen beam identity')
    paths = [REGISTRY, BEAM, *(REFS / name for name in (
        'fig9_11_prompts.yaml', 'fig9_11_prompts_ascii_v1.yaml', 'freeze_p013.json',
        'freeze_v1.json', 'rubrics_v1.yaml', 'paper_fig_columns_v1.yaml', 'paper_fig9_11_cells_v1.json'))]
    return spec, beam, dict(definitions=__doc__, git_sha=os.environ['TS_GIT_SHA'], model=beam['model'],
                            model_weights=beam['model_weights'], seeds=list(range(N)), arms=arm_names(),
                            input_hashes={str(p.relative_to(ROOT)): file_info(p)['sha256'] for p in paths})


def arm_names():
    """Args: none. Returns: Ordered rank-check arm identifiers."""
    return [f'{q}_{s}_bos_off_full' for q, s in ARMS]


def initialize(root, metadata):
    """Args: shared output root and frozen metadata. Returns: None; publish definitions before results."""
    root.mkdir(parents=True, exist_ok=True)
    path = root / 'summary.json'
    with (root / '.summary.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        if not path.exists():
            write_json(path, dict(status='planned', **metadata))
        else:
            saved = read_json(path)
            if any(saved.get(k) != v for k, v in metadata.items()):
                raise ValueError('Run root belongs to different inputs')


def feasible(prompt_tokens, span_tokens):
    """Args: positive prompt and span lengths. Returns: Inclusive pipeline length feasibility."""
    if min(prompt_tokens, span_tokens) <= 0:
        raise ValueError('Expected nonempty prompt and span')
    return prompt_tokens + span_tokens <= 50


def top_distribution(logits):
    """Args: batched next-token logits. Returns: Supported IDs and renormalized fp32 log probabilities."""
    scores = logits.float()
    values, ids = scores.topk(min(51, scores.shape[-1]), dim=-1)
    if values.shape[-1] > 50 and (values[..., 49] == values[..., 50]).any():
        cutoff = values[..., 49:50]
        values = scores.masked_fill(scores < cutoff, -torch.inf)
        ids = torch.arange(scores.shape[-1], device=scores.device).expand_as(values)
    else:
        ids = ids[..., :50].sort().values
        values = scores.gather(-1, ids)
    return ids, values.log_softmax(dim=-1)


def printed_logprob(logits, targets):
    """Args: per-position vocabulary logits and target IDs. Returns: Joint truncated log probability."""
    ids, logs = top_distribution(logits)
    token_logs = logs.masked_fill(ids != targets[:, None], -torch.inf).amax(dim=-1)
    return token_logs.double().sum().item()


def percentile(log_probability, sample_logs):
    """Args: printed log probability and nonempty reference scores. Returns: Inclusive lower-tail fraction."""
    if sample_logs.numel() == 0:
        raise ValueError('Empty Monte Carlo reference')
    return (sample_logs <= log_probability).sum().item() / sample_logs.numel()


def classify(rows):
    """Args: ordered rows for one cell/set. Returns: Class, best eligible arm and unconditional best arm."""
    raw = max(rows, key=lambda row: float(row['log_probability']))
    eligible = [r for r in rows if r['feasible'] and math.isfinite(float(r['log_probability']))]
    if not eligible:
        return 'excluded', None, raw
    best = max(eligible, key=lambda row: float(row['log_probability']))
    return ('implausible' if best['percentile'] < 0.01 else 'consistent'), best, raw


def sample_batch(model, prefix, length, seeds):
    """Args: causal model, prefix IDs, target length and seeds. Returns: CPU token and step-log tensors."""
    uniforms = torch.stack([torch.rand(length, generator=torch.Generator().manual_seed(s), dtype=torch.float64)
                            for s in seeds]).to(model.device)
    ids = torch.tensor(prefix, device=model.device).expand(len(seeds), -1)
    past, tokens, logs = None, [], []
    for step in range(length):
        output = model(input_ids=ids, past_key_values=past, use_cache=True, logits_to_keep=1)
        past = output.past_key_values
        choices, log_probs = top_distribution(output.logits[:, -1])
        cdf = log_probs.double().exp().cumsum(dim=-1)
        draw = uniforms[:, step:step + 1] * cdf[:, -1:]
        index = torch.searchsorted(cdf, draw.contiguous(), right=True)
        ids = choices.gather(1, index)
        tokens.append(ids)
        logs.append(log_probs.gather(1, index))
    return torch.cat(tokens, dim=1).cpu(), torch.cat(logs, dim=1).cpu()


def reference(model, prefix, length, n=N, batch=32):
    """Args: model, prompt, longest horizon, count and batch size. Returns: Seed-ordered samples and logs."""
    blocks = [sample_batch(model, prefix, length, range(i, min(n, i + batch))) for i in range(0, n, batch)]
    tokens, logs = zip(*blocks)
    return torch.cat(tokens), torch.cat(logs)


def measure(model, tokenizer, prefix, targets, printed, reference_draws):
    """Args: loaded pair, rank arm IDs, literal text and draws. Returns: One arm's measurements."""
    from tools.paper_figs.matching import RULES

    ids = torch.tensor(prefix + targets, device=model.device)
    logits = model(input_ids=ids[:-1][None], use_cache=False).logits[0, len(prefix) - 1:]
    logp = printed_logprob(logits, ids[len(prefix):])
    length = len(targets)
    samples, step_logs = reference_draws
    span_ids = samples[:, :length]
    scores = step_logs[:, :length].double().sum(dim=-1)
    # Identical token paths have identical mathematical scores despite fp32 batch/kernel rounding.
    if math.isfinite(logp):
        scores[(span_ids == torch.tensor(targets)).all(dim=-1)] = logp
    texts = tokenizer.batch_decode(span_ids.tolist(), skip_special_tokens=True, clean_up_tokenization_spaces=False)
    row = dict(prompt_tokens=len(prefix), span_tokens=length, feasible=feasible(len(prefix), length),
               log_probability=logp if math.isfinite(logp) else '-inf', percentile=percentile(logp, scores))
    for name, rule in RULES.items():
        count = sum(rule(printed, text) for text in texts)
        row.update({f'{name}_matches': count, f'{name}_rate': count / len(texts)})
    return row


def score_cell(model, tokenizer, cell, prompt, name):
    """Args: model, tokenizer, printed cell, frozen prompt and set. Returns: Ordered arm rows."""
    from tinystories.eval.paper_variants import ascii_quotes, joint_boundary, separator

    pid, printed = cell['row_prompt_id'], cell['continuation']
    arms = []
    for (quote, sep), label in zip(ARMS, arm_names()):
        text = ascii_quotes(printed) if quote == 'ascii' else printed
        prefix, targets, changed, _ = joint_boundary(tokenizer, prompt, text, separator(sep, pid, text))
        if changed or not targets:
            raise ValueError(f'Joint encoding no longer conditions on the frozen prompt: {pid}/{label}')
        arms.append((label, targets))
    draws = reference(model, prefix, max(len(t) for _, t in arms))
    cache, rows = {}, []
    for label, targets in arms:
        key = tuple(targets)
        if key not in cache:
            cache[key] = measure(model, tokenizer, prefix, targets, printed, draws)
        rows.append(dict(cell_id=cell['cell_id'], prompt_id=pid, prompt_set=name, arm=label, **cache[key]))
    return rows


def panel(name):
    """Args: frozen prompt set. Returns: Selected literal prompts and the validated GPT2-XL column."""
    from tools.paper_figs.p013_inputs import load_panel

    prompts, columns, cells, _, _ = load_panel(REFS)
    if columns[COLUMN] != 'gpt2_xl':
        raise ValueError('Unexpected GPT2-XL column identity')
    prompts = {pid: row['text'] for pid, row in prompts.items()}
    if name == 'ascii':
        from tinystories.eval.paper_variants import ASCII_PROMPTS

        prompts = {r['id']: r['text'] for r in yaml.safe_load((REFS / ASCII_PROMPTS).read_text())}
    return prompts, [c for c in cells if c['column_header'] == COLUMN]


@torch.inference_mode()
def score(root, name, spec, beam, fingerprint):
    """Args: output root, set, model spec, frozen manifest and fingerprint. Returns: None; checkpoint per cell."""
    from tinystories.eval.generate import DATA_CONFIG, load_model, load_yaml
    from tinystories.eval.weights import checked_weights

    model, tokenizer = load_model(spec, get_paths(), load_yaml(DATA_CONFIG))
    if checked_weights(model._p005_weights) != beam['model_weights'] or tokenizer._p005_identity != beam['tokenizer']:
        raise ValueError('Weights or tokenizer differ from the frozen beam check')
    prompts, cells = panel(name)
    for cell in cells:
        path = root / name / (cell['cell_id'] + '.json')
        if path.exists():
            read_rows(path, fingerprint, name, cell)
            continue
        rows = score_cell(model, tokenizer, cell, prompts[cell['row_prompt_id']], name)
        write_json(path, dict(fingerprint=fingerprint, rows=rows))


def observe_pipeline(pipe, prompt):
    """Args: loaded 4.29.2 pipeline and prompt. Returns: Actual generation config, lengths and decoded output."""
    config, lengths = {}, {}
    processors, generate = pipe.model._get_logits_processor, pipe.model.generate

    def observe_config(*args, **kwargs):
        """Args: original processor builder arguments. Returns: Unmodified generation processors."""
        effective = kwargs['generation_config']
        config.update({key: getattr(effective, key) for key in EXPECTED})
        return processors(*args, **kwargs)

    def observe_ids(*args, **kwargs):
        """Args: pipeline generation call. Returns: Unmodified generated IDs after observing lengths."""
        ids = generate(*args, **kwargs)
        lengths.update(prompt_tokens=kwargs['input_ids'].shape[-1], output_tokens=ids.shape[-1])
        return ids

    with patch.object(pipe.model, '_get_logits_processor', observe_config), patch.object(pipe.model, 'generate', observe_ids):
        output = pipe(prompt)
    if not config or not lengths:
        raise RuntimeError('Pipeline observation incomplete')
    return dict(effective_config=config, matches_expected=config == EXPECTED, **lengths,
                new_tokens=lengths['output_tokens'] - lengths['prompt_tokens'], output=output)


def pipeline_check(root, spec, beam, fingerprint):
    """Args: output root and pinned model provenance. Returns: None; record a real default pipeline call."""
    import transformers

    from tinystories.eval.weights import resolved_weight_files

    if resolved_weight_files(spec, get_paths()) != beam['model_weights']:
        raise ValueError('Pipeline weights differ from frozen beam check')
    pipe = transformers.pipeline('text-generation', model=spec['name'], revision=spec['revision'], device=0)
    prompt = yaml.safe_load((REFS / 'fig9_11_prompts.yaml').read_text())[0]
    torch.manual_seed(0)
    record = observe_pipeline(pipe, prompt['text'])
    write_json(root / 'pipeline.json', dict(fingerprint=fingerprint, transformers=transformers.__version__,
               torch=torch.__version__, seed=0, prompt_id=prompt['id'], prompt=prompt['text'],
               expected_config=EXPECTED, model=beam['model'], **record))


def read_rows(path, fingerprint, name, cell):
    """Args: checkpoint path and expected provenance/identity. Returns: Validated ordered arm rows."""
    saved = read_json(path)
    rows = saved['rows']
    if saved['fingerprint'] != fingerprint or [r['arm'] for r in rows] != arm_names():
        raise ValueError(f'Invalid checkpoint fingerprint or arms: {path}')
    for r in rows:
        if ((r['prompt_set'], r['cell_id'], r['prompt_id']) != (name, cell['cell_id'], cell['row_prompt_id'])
                or r['feasible'] != feasible(r['prompt_tokens'], r['span_tokens'])
                or not float(r['log_probability']) <= 0 or not 0 <= r['percentile'] <= 1):
            raise ValueError(f'Invalid cell record: {path}')
        for rule in ('strict', 'quote_unified', 'boundary'):
            count = r[f'{rule}_matches']
            if type(count) is not int or not 0 <= count <= N or r[f'{rule}_rate'] != count / N:
                raise ValueError(f'Invalid {rule} reproduction count: {path}')
    return rows


def aggregate(root, metadata, fingerprint):
    """Args: output root and expected provenance. Returns: None; publish complete grid and class counts."""
    from tools.paper_figs.common import write_csv

    pipeline = read_json(root / 'pipeline.json')
    if pipeline['fingerprint'] != fingerprint:
        raise ValueError('Mismatched pipeline provenance')
    counts, best_cells, records = {}, {}, []
    for name in SETS:
        counts[name], best_cells[name] = dict.fromkeys(CLASSES, 0), {}
        for cell in panel(name)[1]:
            cid = cell['cell_id']
            rows = read_rows(root / name / (cid + '.json'), fingerprint, name, cell)
            label, best, raw = classify(rows)
            counts[name][label] += 1
            best_cells[name][cid] = {'class': label, 'best_eligible': best, 'highest_log_probability_arm': raw}
            records.extend(r | {'class': label} for r in rows)
    write_csv(root / 'cells.csv', records, list(records[0]))
    write_json(root / 'summary.json', dict(status='complete', **metadata, class_counts=counts,
               best_arms=best_cells, pipeline_check=pipeline, cells_sha256=file_info(root / 'cells.csv')['sha256']))


def main(argv=None):
    """Args: optional CLI arguments. Returns: None after the assigned offline stage completes."""
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    worker = sub.add_parser('score')
    worker.add_argument('--prompt-set', choices=SETS, required=True)
    worker.add_argument('--out', type=Path, required=True)
    sub.add_parser('pipeline-check').add_argument('--out', type=Path, required=True)
    sub.add_parser('aggregate').add_argument('--root', type=Path, required=True)
    args = parser.parse_args(argv)
    if (not os.environ.get('SLURM_JOB_ID') or not os.environ.get('SLURMD_NODENAME')
            or not get_paths().root.is_relative_to(Path(DEFAULT_ROOT))
            or not re.fullmatch('[0-9a-f]{40}', os.environ.get('TS_GIT_SHA', ''))):
        parser.error('Expected a Duke compute allocation and committed snapshot SHA')
    spec, beam, metadata = inputs()
    root = args.root if args.command == 'aggregate' else args.out
    initialize(root, metadata)
    fingerprint = config_hash(metadata)
    if args.command == 'aggregate':
        return aggregate(root, metadata, fingerprint)
    from tools.paper_figs.p013_sweep_worker import check_stack

    if not torch.cuda.is_available() or not all(os.environ.get(k) == '1' for k in ('HF_HUB_OFFLINE', 'TRANSFORMERS_OFFLINE')):
        parser.error('GPU workers require an allocated CUDA GPU and offline caches')
    check_stack('current' if args.command == 'score' else 'y2023')
    torch.backends.cuda.matmul.allow_tf32 = False
    if args.command == 'score':
        score(root, args.prompt_set, spec, beam, fingerprint)
    else:
        pipeline_check(root, spec, beam, fingerprint)


if __name__ == '__main__':
    main()
