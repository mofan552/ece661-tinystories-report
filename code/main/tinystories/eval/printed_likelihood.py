"""Duke-only D3 teacher-forced likelihood, dry-run unless --apply.

Legacy boundary (default): E1 prepare_item encodes the
unchanged prompt with add_special_tokens=False, and decode_batch appends generated
IDs to that immutable prefix. Here we independently encode the printed continuation
with add_special_tokens=False and concatenate the two ID lists. No whitespace is
inserted, removed or normalised; no BOS/EOS is added; prompt+text is NEVER jointly
retokenised. A printed suffix starting mid-word or lacking a leading space therefore
stays exactly that suffix, even if joint BPE would merge across the boundary. This
literal-text convention cannot recover whitespace lost in PDF extraction, so its
likelihood is conditional on the extracted text, not reconstructed author tokens.
Controls use stored generated_token_ids (not re-encoded completion text), truncated
to the printed target token count, retaining EOS if reached. Short controls are
reported without padding. Each nonempty span uses one full causal forward pass.

joint_encoding_v2 scores joint BPE tokens after the prompt's own token count,
including separator-only tokens. The quote, separator, BOS and vocabulary
arms are fixed before scoring. Masked-out targets have zero support and no rank.

Positions/first_non_argmax_index are zero-based continuation indices; no divergence
is CSV blank/JSON null. Rank is one-based, descending logit, ascending token ID for
ties, matching torch.argmax. Column means/shares pool tokens, all_argmax shares pool
cells, and medians pool only non-argmax tokens. Means use log_softmax directly to
avoid probability underflow. Printed and control summaries have separate source rows.
"""

import argparse
import csv
import json
import math
import os
import re
import sys
from itertools import product
from pathlib import Path
from statistics import median

import torch

from tinystories.eval.decoding import decoding_parameters, prepare_item
from tinystories.eval.generate import (
    DATA_CONFIG,
    REFS,
    REGISTRY,
    build_items,
    frozen_prompts,
    generation_variant,
    load_model,
    load_yaml,
    locked,
    model_identity,
    update_job,
)
from tinystories.eval.generate import variant_name as generation_name
from tinystories.eval.paper_variants import (
    ASCII_PROMPTS,
    JOINT,
    ascii_quotes,
    frozen_ascii,
    joint_boundary,
    mask_logits,
    separator,
    vocabulary,
)
from tinystories.eval.samples import json_rows
from tinystories.eval.weights import checked_weights, likelihood_model_weights
from tinystories.io_utils import (
    atomic_file,
    config_hash,
    file_info,
    read_json,
    safe_name,
    write_json,
)
from tinystories.paths import DEFAULT_ROOT, configure_cache, get_paths

BOUNDARY_RULE = 'independent_literal_encoding_no_added_space_v1'
ORIGINAL_E1_COMMIT = '32d3bbe98a96fc793dde268f5afb546a8fcbea51'
EXPECTED_PRIMARY_STRICT = 21
VARIANT_FIELDS = ['boundary_rule', 'quotes', 'separator', 'bos', 'vocab_mask']
FLAG_FIELDS = ['prompt_tokens_changed', 'has_editorial_marker']
CELL_METRICS = ['first_non_argmax_index', 'n_tokens', 'mean_logprob', 'all_argmax', 'share_top5']
COLUMN_METRICS = ['n_tokens', 'median_non_argmax_rank', 'share_argmax', 'share_top5', 'mean_logprob',
                  'eligible_all_argmax_cells', 'fully_argmax_cells', 'share_all_argmax',
                  'out_of_mask_tokens', 'out_of_mask_cells']
SUMMARY_FIELDS = ['cell_scope', 'changed_prompt_cells', 'editorial_cells', 'eligible_all_argmax_cells',
                  'fully_argmax_cells', 'out_of_mask_tokens', 'out_of_mask_cells', 'mask_out_of_domain',
                  *['post_sep_' + key for key in COLUMN_METRICS]]
SOURCES = ('printed', 'greedy_control')
IDENTITY_FIELDS = ['item_id', 'column', 'model', 'prompt_id', 'source']
TOKEN_FIELDS = IDENTITY_FIELDS + ['position', 'token_id', 'token_text', 'prob', 'rank',
                                 'is_argmax', 'logprob']
CELL_FIELDS = IDENTITY_FIELDS + ['first_non_argmax_index', 'n_tokens', 'mean_logprob',
                                'all_argmax', 'share_top5', 'paper_label', 'printed_n_tokens']
COLUMN_FIELDS = ['column', 'model', 'source', 'n_cells', 'n_tokens', 'share_argmax',
                 'share_top5', 'median_non_argmax_rank', 'share_all_argmax', 'mean_logprob',
                 'short_control_cells', 'mapping_mismatch', 'mapping_note']


def encode_boundary(tokenizer, prompt, continuation):
    """Encode literal prompt/continuation separately; return two ID lists without edits."""
    prepared = prepare_item({'prompt': prompt}, tokenizer, 'e1')
    if prepared.get('exclusion'):
        raise ValueError(f"Invalid E1 prompt: {prepared['exclusion']}")
    targets = tokenizer.encode(continuation, add_special_tokens=False)
    if not targets:
        raise ValueError('Empty printed continuation')
    return prepared['input_ids'], targets


@torch.inference_mode()
def score_tokens(model, tokenizer, prefix, targets, allowed=None):
    """Score prefix/target IDs in one forward; return probability/rank rows per target."""
    ceiling = min(512, model.config.max_position_embeddings)
    if not prefix or not targets or len(prefix) + len(targets) > ceiling:
        raise ValueError('Need nonempty prefix/targets within the context ceiling; no truncation')
    if any(type(i) is not int or not 0 <= i < model.config.vocab_size for i in prefix + targets):
        raise ValueError('Invalid token ID')
    ids = torch.tensor([prefix + targets], device=next(model.parameters()).device)
    positions = torch.arange(ids.shape[1], device=ids.device)[None]
    output = model(input_ids=ids, attention_mask=torch.ones_like(ids),
                   position_ids=positions, use_cache=False)
    logits = output.logits[0, len(prefix) - 1:-1].float()
    if not torch.isfinite(logits).all():
        raise ValueError('Nonfinite model logits')
    logits = mask_logits(logits, allowed)
    labels = ids[0, len(prefix):]
    selected = logits.gather(1, labels[:, None])
    token_ids = torch.arange(logits.shape[1], device=ids.device)
    ranks = 1 + (logits > selected).sum(-1)
    ranks += ((logits == selected) & (token_ids < labels[:, None])).sum(-1)
    logs = torch.log_softmax(logits, -1).gather(1, labels[:, None]).squeeze(1).tolist()
    argmax = logits.argmax(-1).eq(labels).tolist()
    return [dict(position=i, token_id=token, token_text=tokenizer.decode(
        [token], skip_special_tokens=False, clean_up_tokenization_spaces=False),
        prob=math.exp(log), logprob=log if math.isfinite(log) else '-inf',
        rank=rank if supported else None, is_argmax=best and supported,
        in_mask=supported, in_top5=supported and rank <= 5)
        for i, (token, log, rank, best, supported) in enumerate(zip(
            targets, logs, ranks.tolist(), argmax, selected.isfinite().flatten().tolist(), strict=True))]


def mean_logprob(rows):
    """Average log-probabilities of supported targets, leaving an empty mean undefined."""
    finite = [float(r['logprob']) for r in rows if r['rank'] is not None]
    return math.fsum(finite) / len(finite) if finite else None


def cell_metrics(rows, *, allow_empty=False):
    """Reduce nonempty scored target rows to D3 cell statistics; return a dictionary."""
    if not rows:
        if allow_empty:
            return dict(first_non_argmax_index=None, n_tokens=0, mean_logprob=None,
                        all_argmax=None, share_top5=None)
        raise ValueError('Cannot summarize an empty target span')
    return {'first_non_argmax_index': next((r['position'] for r in rows
                                            if not r['is_argmax']), None),
            'n_tokens': len(rows), 'mean_logprob': mean_logprob(rows),
            'all_argmax': all(r['is_argmax'] for r in rows),
            'share_top5': sum(r['rank'] is not None and r['rank'] <= 5 for r in rows) / len(rows)}


def pooled_tokens(rows):
    """Return token-weighted column metrics, including unsupported or empty spans."""
    ranks = [r['rank'] for r in rows if not r['is_argmax'] and r['rank'] is not None]
    top5 = sum(r['rank'] is not None and r['rank'] <= 5 for r in rows)
    return dict(n_tokens=len(rows), median_non_argmax_rank=median(ranks) if ranks else None,
                share_argmax=sum(r['is_argmax'] for r in rows) / len(rows) if rows else None,
                share_top5=top5 / len(rows) if rows else None,
                mean_logprob=mean_logprob(rows) if rows else None)


def span_summary(tokens, spans, prefix=''):
    """Pool token metrics and count defined, fully argmax and unsupported cells."""
    eligible = [c for c in spans if c[prefix + 'n_tokens']]
    fully = sum(c[prefix + 'all_argmax'] for c in eligible)
    unsupported = [r for r in tokens if r['rank'] is None]
    return dict(**pooled_tokens(tokens), eligible_all_argmax_cells=len(eligible),
                fully_argmax_cells=fully, share_all_argmax=fully / len(eligible) if eligible else None,
                out_of_mask_tokens=len(unsupported),
                out_of_mask_cells=len({r['item_id'] for r in unsupported}))


def column_summaries(tokens, cells, variant=None):
    """Pool each source separately, recomputing all metrics for each registered scope."""
    groups = sorted({(c['column'], c['model'], c['source']) for c in cells})
    result = []
    for column, model, source in groups:
        group = [c for c in cells if (c['column'], c['model'], c['source']) == (column, model, source)]
        for scope in (('all', 'excluding_editorial') if variant else ('all',)):
            spans = [c for c in group if scope == 'all' or not c['has_editorial_marker']]
            ids = {c['item_id'] for c in spans}
            selected = [r for r in tokens if r['source'] == source and r['item_id'] in ids
                        and (r['column'], r['model']) == (column, model)]
            stats = span_summary(selected, spans)
            short = sum(c['n_tokens'] < c['printed_n_tokens'] for c in spans)
            row = dict(column=column, model=model, source=source, n_cells=len(spans),
                       short_control_cells=short if source == 'greedy_control' else 0, **stats)
            if variant:
                row.update(cell_scope=scope, changed_prompt_cells=sum(c['prompt_tokens_changed'] for c in spans),
                           editorial_cells=sum(c['has_editorial_marker'] for c in spans),
                           mask_out_of_domain=model == 'gpt2_xl' and variant['vocab_mask'] == 'top10k')
                if variant['separator'] != 'B1' and source == 'printed':
                    post = span_summary([r for r in selected if r['post_sep']], spans, prefix='post_sep_')
                    row.update({'post_sep_' + key: value for key, value in post.items()})
            result.append(row)
    return result


def read_plan(args):
    """Validate mapped cells/frozen prompts/registry; return cells, specs, mapping and prompts."""
    frozen = frozen_prompts()
    if file_info(args.prompts)['sha256'] != frozen['files']['fig9_11_prompts.yaml']:
        raise ValueError('D3 prompts differ from the frozen E1 prompt set')
    mappings = load_yaml(args.columns)['columns']
    mapping = {m['header']: m for m in mappings}
    if len(mapping) != len(mappings):
        raise ValueError('Duplicate column mapping')
    prompt_rows = load_yaml(args.prompts)
    prompts = {p['id']: p['text'] for p in prompt_rows}
    if len(prompts) != len(prompt_rows):
        raise ValueError('Duplicate prompt ID')
    cells_data = read_json(args.cells)
    cells = cells_data['cells']
    if len({c['cell_id'] for c in cells}) != len(cells):
        raise ValueError('Duplicate printed cell ID')
    if any(c['column_header'] not in mapping or not mapping[c['column_header']]['model']
           or c['row_prompt_id'] not in prompts for c in cells):
        raise ValueError('Unmapped printed column or unknown prompt; refuse silent omissions')
    if variant_options(args):
        frozen_cells = REFS / 'paper_fig9_11_cells_v1.json'
        if (cells_data.get('prompt_freeze') != frozen
                or file_info(args.cells)['sha256'] != file_info(frozen_cells)['sha256']):
            raise ValueError('Repaired likelihood cells differ from frozen printed extraction')
        expected = {(pid, header) for pid in prompts for header in mapping}
        actual = {(c['row_prompt_id'], c['column_header']) for c in cells}
        if len(prompts) != 24 or len(mapping) != 8 or len(cells) != len(expected) or actual != expected:
            raise ValueError('Repaired likelihood requires the full 24 by 8 printed grid')
    wanted = {mapping[c['column_header']]['model'] for c in cells}
    specs = [m for m in load_yaml(args.registry)['models'] if m['key'] in wanted]
    if not cells or {m['key'] for m in specs} != wanted or len(specs) != len(wanted):
        raise ValueError('Missing/duplicate mapped checkpoint or empty cells')
    for spec in specs:
        if spec['kind'] != 'released':
            raise ValueError('D3 accepts only mapped released checkpoints')
        safe_name(spec['key'])
        model_identity(spec, get_paths())
    return cells, specs, mapping, prompts


def read_controls(path, prompts, *, paper_only=False):
    """Read stored E1 rows; reject duplicate IDs and mismatched/non-greedy prompt records."""
    rows = {}
    for row in json_rows(path):
        key = row['prompt_id']
        if paper_only and (row.get('item_id') != key or key not in prompts):
            raise ValueError(f'Unexpected paper-only E1 control ID: {key}')
        if key not in prompts:
            continue  # The E1 file also contains new_v1 prompts, outside D3.
        if key in rows:
            raise ValueError(f'Duplicate greedy prompt: {key}')
        if (row.get('exclusion') or row.get('task') != 'e1' or row['prompt'] != prompts[key]
                or row.get('decoding') != decoding_parameters('e1')
                or not row.get('generated_token_ids')
                or row.get('generated_tokens') != len(row['generated_token_ids'])):
            raise ValueError(f'Invalid or non-greedy E1 control: {key}')
        rows[key] = row
    if paper_only and list(rows) != list(prompts):
        raise ValueError(f'Paper-only E1 control IDs/order differ from frozen prompts: {path}')
    return rows


def control_path(args, model):
    """Locate historical primary controls or the matching paper regeneration."""
    variant = variant_options(args)
    if not variant or primary(variant):
        return args.greedy_dir / model / 'e1.jsonl'
    task = 'e1_paper_ascii' if args.quotes == 'ascii' else 'e1_paper'
    return args.generation_root / model / generation_name(task, args) / 'e1.jsonl'


def expected_tokenizer(spec, data_config):
    """Return the pinned tokenizer identity expected in generation manifests for spec."""
    if spec['key'] == 'gpt2_xl':
        return {'name': spec['name'], 'revision': spec['revision']}
    return data_config['tokenizer']


def checked_control_files(args, specs, selection):
    """Require completed, manifest-bound generation for every repaired control arm."""
    variant = variant_options(args)
    files = {}
    if not variant:
        return {'greedy:' + spec['key']: control_path(args, spec['key']) for spec in specs}
    is_primary = primary(variant)
    task = 'e1' if is_primary else ('e1_paper_ascii' if args.quotes == 'ascii' else 'e1_paper')
    expected_commit = ORIGINAL_E1_COMMIT if is_primary else args.git_sha
    expected_variant = None if is_primary else generation_variant(task, args, selection)
    prompt_identity = frozen_prompts()
    items = build_items(task)
    item_ids = [item['item_id'] for item in items]
    if not item_ids or len(set(item_ids)) != len(item_ids) or (not is_primary and len(item_ids) != 24):
        raise ValueError('Matching generation requires distinct expected E1 prompt items')
    decoding = decoding_parameters('e1')
    input_sha = config_hash({'items': items, 'decoding': decoding})
    data_config = load_yaml(DATA_CONFIG)
    for spec in specs:
        model = spec['key']
        path = control_path(args, model)
        files['greedy:' + model] = path
        manifest_path = path.with_name('manifest.json')
        if not (manifest_path.is_file() and path.is_file()):
            raise FileNotFoundError(
                f'Missing matching generation for {model}: {path} and {manifest_path} required')
        manifest = read_json(manifest_path)
        inputs = manifest.get('inputs', {})
        entry = manifest.get('outputs', {}).get('e1', {})
        variant_ok = ('variant' not in inputs) if is_primary else (inputs.get('variant') == expected_variant)
        if (manifest.get('fingerprint') != config_hash(inputs)
                or inputs.get('commit_sha') != expected_commit or inputs.get('spec') != spec
                or inputs.get('model') != model_identity(spec, get_paths())
                or inputs.get('tokenizer') != expected_tokenizer(spec, data_config)
                or inputs.get('prompts') != prompt_identity or not variant_ok
                or inputs.get('decoding', {}).get('e1') != decoding
                or entry.get('input_sha256') != input_sha or entry.get('expected_item_ids') != item_ids
                or entry.get('status') != 'done' or entry.get('count') != len(item_ids)
                or entry.get('expected') != len(item_ids) or entry.get('file') != file_info(path)):
            raise ValueError(f'Incomplete or mismatched matching generation: {manifest_path}')
        if not is_primary:
            checked_weights(manifest.get('model_weights'))
        files['greedy_manifest:' + model] = manifest_path
    return files


def input_identity(args, specs):
    """Hash reference and stored-control inputs; return immutable resume provenance."""
    sources = {'cells': args.cells, 'columns': args.columns, 'prompts': args.prompts,
               'registry': args.registry, 'data_config': DATA_CONFIG,
               'prompt_freeze': REFS / 'freeze_v1.json'}
    variant = variant_options(args)
    if variant and variant['quotes'] == 'ascii':
        frozen_ascii(REFS)
        sources.update(ascii_prompts=REFS / ASCII_PROMPTS, ascii_freeze=REFS / 'freeze_p013.json')
    selection = vocabulary(get_paths().processed) if variant and args.vocab_mask == 'top10k' else None
    sources.update(checked_control_files(args, specs, selection))
    return {'files': {key: {'path': str(path), **file_info(path)}
                      for key, path in sources.items()},
            'models': {s['key']: model_identity(s, get_paths()) for s in specs},
            'specs': specs, 'commit_sha': args.git_sha, 'boundary_rule': variant['boundary_rule'] if variant else BOUNDARY_RULE,
            **({'variant': variant, 'scoring_revision': 2} if variant else {}),
            **({'vocabulary': selection} if selection else {}),
            'seed': 661, 'dtype': 'fp32', 'context_ceiling': 512}


def variant_options(args):
    """Return the explicit repaired arm, or None for historical D3 callers."""
    if getattr(args, 'boundary_rule', BOUNDARY_RULE) == BOUNDARY_RULE:
        return None
    return {field: getattr(args, field) for field in VARIANT_FIELDS}


def variant_name(variant):
    """Return a unique filesystem component for a joint-encoding arm."""
    return '{quotes}_{separator}_bos_{bos}_{vocab_mask}'.format(
        **(variant | {'bos': 'on' if variant['bos'] else 'off'}))


def all_variant_names():
    """Return all 24 registered joint-encoding likelihood arm directory names."""
    return [variant_name(dict(quotes=q, separator=s, bos=b, vocab_mask=v))
            for q, s, b, v in product(('as_printed', 'ascii'), ('B1', 'B2', 'B3'),
                                      (False, True), ('full', 'top10k'))]


def strict_member(printed_text, completion):
    """Apply the gate's registered whitespace-word prefix rule."""
    words = printed_text.split()
    return bool(words) and completion.split()[:len(words)] == words


def gate_check(printed_text, control, rows):
    """Recompute strict word-prefix membership and verify IDs and argmax on that span."""
    if not strict_member(printed_text, control['completion']):
        return None
    targets = [r['token_id'] for r in rows]
    return {'ids_equal': targets == control['generated_token_ids'][:len(targets)],
            'all_argmax': bool(rows) and all(r['is_argmax'] for r in rows)}


def primary(variant):
    """Return whether the registered gate applies to this arm."""
    return (variant['quotes'], variant['separator'], variant['bos'], variant['vocab_mask']) == (
        'as_printed', 'B1', False, 'full')


def score_cell(model, tokenizer, cell, column, prompt, control, variant=None, allowed=None):
    """Score the printed span and stored control under the selected context and mask."""
    continuation = cell['continuation']
    flags, post_start = {}, None
    bos = bool(variant and variant['bos'])
    if variant:
        if variant['quotes'] == 'ascii':
            continuation = ascii_quotes(continuation)
        sep = separator(variant['separator'], cell['row_prompt_id'], continuation)
        prefix, printed, changed, post_start = joint_boundary(tokenizer, prompt, continuation, sep, bos)
        flags = dict(prompt_tokens_changed=changed, has_editorial_marker=cell['cell_id'] == 'f10_r05_c03')
    else:
        prefix, printed = encode_boundary(tokenizer, prompt, continuation)
    control_prefix = prepare_item({'prompt': prompt}, tokenizer, 'e1', bos=bos)['input_ids']
    if control['prefix_tokens'] != len(control_prefix) or control.get('prompt', prompt) != prompt:
        raise ValueError('Stored E1 prompt or prefix token count differs from generation context')
    ids = control['generated_token_ids']
    if len(ids) > control['max_new_tokens'] or tokenizer.eos_token_id in ids[:-1]:
        raise ValueError('Stored greedy continuation violates cap/EOS policy')
    decoded = tokenizer.decode(ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)
    if decoded != control['completion']:
        raise ValueError('Stored greedy token IDs do not match completion under pinned tokenizer')
    tokens, cells = [], []
    for source, targets in zip(SOURCES, (printed, ids[:len(printed)]), strict=True):
        identity = dict(item_id=cell['cell_id'], column=cell['column_header'],
                        model=column['model'], prompt_id=cell['row_prompt_id'], source=source, **flags)
        context = prefix if source == 'printed' else control_prefix
        rows = score_tokens(model, tokenizer, context, targets, allowed) if targets else []
        metrics = cell_metrics(rows, allow_empty=bool(variant))
        if source == 'printed' and variant and variant['separator'] != 'B1':
            for row in rows:
                row['post_sep'] = row['position'] >= post_start
            post = cell_metrics(rows[post_start:], allow_empty=True)
            if post['first_non_argmax_index'] is not None:
                post['first_non_argmax_index'] -= post_start
            metrics.update({'post_sep_' + key: value for key, value in post.items()})
        tokens.extend(dict(identity, **row) for row in rows)
        cells.append(dict(identity, **metrics, paper_label=cell['paper_label'], printed_n_tokens=len(printed)))
        if source == 'printed' and variant and primary(variant):
            cells[-1]['gate_check'] = gate_check(continuation, control, rows)
    return tokens, cells


def load_state(path, fingerprint, expected):
    """Load a checksum-bound contiguous cell prefix; return resumable model state."""
    if not path.exists():
        return dict(fingerprint=fingerprint, completed=[], tokens=[], cells=[])
    saved = read_json(path)
    digest = saved.pop('sha256')
    if config_hash(saved) != digest or saved['fingerprint'] != fingerprint:
        raise ValueError('Resume state hash/inputs changed; choose a fresh run ID')
    completed = saved['completed']
    if completed != expected[:len(completed)] or len(saved['cells']) != 2 * len(completed):
        raise ValueError('Invalid resume cell prefix')
    return saved


def save_state(path, state):
    """Atomically save model state with a content checksum; return no value."""
    write_json(path, dict(state, sha256=config_hash(state)))


def verify_scoring_weights(args, model, records):
    """Bind the scorer's measured checkpoint to the corresponding saved generation evidence."""
    variant = variant_options(args)
    if not variant:
        return
    manifest = read_json(control_path(args, model).with_name('manifest.json'))
    expected = manifest.get('model_weights')
    if primary(variant):
        if expected is None:
            return  # The immutable historical E1 predates file measurements.
        if isinstance(expected, dict):
            expected = [expected]
    if checked_weights(expected) != records:
        raise ValueError(f'Generation and likelihood model_weights disagree for {model}')


def evaluate_model(spec, cells, mapping, prompts, args, output, fingerprint, allowed=None):
    """Resume cells under one released model; return scored rows and tokenizer proof."""
    subset = [c for c in cells if mapping[c['column_header']]['model'] == spec['key']]
    path = output / 'state' / f"{spec['key']}.json"
    state = load_state(path, fingerprint, [c['cell_id'] for c in subset])
    if len(state['completed']) == len(subset):
        verify_scoring_weights(args, spec['key'], checked_weights(state.get('model_weights')))
        return state
    variant = variant_options(args)
    if variant and variant['quotes'] == 'ascii':
        prompts = {r['id']: r['text'] for r in load_yaml(REFS / ASCII_PROMPTS)}
    controls = read_controls(control_path(args, spec['key']), prompts,
                             paper_only=bool(variant and not primary(variant)))
    if any(c['row_prompt_id'] not in controls for c in subset):
        raise ValueError(f"Missing greedy controls for {spec['key']}")
    model, tokenizer = load_model(spec, get_paths(), load_yaml(DATA_CONFIG))
    try:
        weights = checked_weights(getattr(model, '_p005_weights', None))
        verify_scoring_weights(args, spec['key'], weights)
        if state['completed'] and state.get('model_weights') != weights:
            raise ValueError('Resume checkpoint differs from likelihood model_weights')
        state['model_weights'] = weights
        state['tokenizer_verification'] = tokenizer._p005_identity
        for cell in subset[len(state['completed']):]:
            prompt_id = cell['row_prompt_id']
            tokens, spans = score_cell(model, tokenizer, cell, mapping[cell['column_header']],
                                       prompts[prompt_id], controls[prompt_id], variant, allowed)
            state['tokens'].extend(tokens)
            state['cells'].extend(spans)
            state['completed'].append(cell['cell_id'])
            save_state(path, state)
    finally:
        del model
        torch.cuda.empty_cache()
    return state


def write_csv(path, fields, rows):
    """Publish rows as UTF-8 CSV atomically using the explicit schema; return no value."""
    with atomic_file(path) as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def publish_gate(output, cells, variant, expected_strict=None):
    """Persist cell-level gate evidence, including failed checks, before publishing scores."""
    printed = [c for c in cells if c['source'] == 'printed']
    checks = {c['item_id']: c['gate_check'] for c in printed
              if primary(variant) and c['gate_check'] is not None}
    failed = [key for key, value in checks.items() if not all(value.values())]
    gate = dict(variant=variant, applicable=primary(variant), checks=checks, failed=failed,
                n_strict=len(checks), editorial_cells=[c['item_id'] for c in printed
                                                      if c['has_editorial_marker']],
                changed_prompt_cells=[c['item_id'] for c in printed if c['prompt_tokens_changed']],
                expected_strict=expected_strict, status='not_applicable')
    if primary(variant):
        missing_expected = type(expected_strict) is not int or expected_strict <= 0
        wrong_count = missing_expected or len(checks) != expected_strict
        gate['status'] = 'failed' if failed or wrong_count else 'passed'
        if missing_expected:
            gate['error'] = 'Primary arm gate requires a positive integer expected_strict count'
    write_json(output / 'gate.json', gate)
    if gate['status'] == 'failed':
        if primary(variant) and (type(expected_strict) is not int or expected_strict <= 0):
            raise ValueError('Primary arm gate requires a positive integer expected_strict count')
        raise ValueError(
            f'Strict-prefix gate failed: {len(checks)} matched, expected {expected_strict}, '
            f'failed cells {failed}')


def output_row(fields, row, variant):
    """Require every applicable metric and leave inapplicable post-separator fields blank."""
    data = dict(row, **variant) if variant else row
    post_applies = variant and variant['separator'] != 'B1' and row['source'] == 'printed'
    return {key: None if key.startswith('post_sep') and not post_applies else data[key]
            for key in fields}


def state_weights(states):
    """Collect one measured file list per scored model from its own resumable state."""
    files, groups = [], {}
    for state in states:
        models = {cell['model'] for cell in state['cells']}
        if len(models) != 1 or models & groups.keys():
            raise ValueError('Likelihood state must describe exactly one distinct model')
        records = checked_weights(state.get('model_weights'))
        groups[models.pop()] = list(range(len(files), len(files) + len(records)))
        files.extend(records)
    return dict(model_weights=files, model_weight_indices=groups)


def publish_outputs(output, states, mapping, inputs, fingerprint):
    """Publish aggregate CSVs and final hash manifest after all model states complete."""
    tokens = [r for state in states for r in state['tokens']]
    cells = [r for state in states for r in state['cells']]
    weights = state_weights(states)
    variant = inputs.get('variant')
    columns = column_summaries(tokens, cells, variant)
    for row in columns:
        row.update(mapping_mismatch=mapping[row['column']]['mismatch'],
                   mapping_note=mapping[row['column']]['note'])
    outputs = [('per_token.csv', TOKEN_FIELDS, tokens), ('per_cell.csv', CELL_FIELDS, cells),
               ('per_column.csv', COLUMN_FIELDS, columns)]
    if variant:
        publish_gate(output, cells, variant, inputs.get('expected_strict'))
    extras = {'per_token.csv': FLAG_FIELDS + ['in_mask', 'in_top5', 'post_sep'],
              'per_cell.csv': FLAG_FIELDS + ['post_sep_' + key for key in CELL_METRICS],
              'per_column.csv': SUMMARY_FIELDS}
    for name, fields, rows in outputs:
        if variant:
            fields = fields + VARIANT_FIELDS + extras[name]
        write_csv(output / name, fields, (output_row(fields, row, variant) for row in rows))
    manifest = dict(schema_version=2, **weights, status='done', fingerprint=fingerprint, inputs=inputs,
        model_revisions=inputs['models'], commit_sha=inputs['commit_sha'],
        boundary_rule=inputs['boundary_rule'], boundary_details=__doc__,
        tokenizer_verification={s['cells'][0]['model']: s['tokenizer_verification'] for s in states},
        outputs={name: file_info(output / name) for name, _, _ in outputs},
        printed_cells=sum(c['source'] == 'printed' for c in cells))
    if variant:
        manifest['outputs']['gate.json'] = file_info(output / 'gate.json')
    write_json(output / 'manifest.json', manifest)


def execute_locked(args, plan, directory, output=None):
    """Bind all inputs before model loading; resume or verify a finished publication."""
    cells, specs, mapping, prompts = plan
    output = output or directory / 'outputs'
    inputs = input_identity(args, specs)
    if inputs.get('variant') and primary(inputs['variant']):
        inputs['expected_strict'] = EXPECTED_PRIMARY_STRICT
    allowed = inputs.get('vocabulary', {}).get('allowed_ids')
    fingerprint = config_hash(inputs)
    manifest_path = output / 'manifest.json'
    if manifest_path.exists():
        manifest = read_json(manifest_path)
        if manifest['fingerprint'] != fingerprint:
            raise ValueError('Manifest inputs changed; choose a fresh run ID')
        if manifest['status'] == 'done':
            weights = likelihood_model_weights(manifest)
            if set(weights) != {s['key'] for s in specs}:
                raise ValueError('Incomplete likelihood model_weights coverage')
            for spec in specs:
                verify_scoring_weights(args, spec['key'], weights[spec['key']])
            if any(file_info(output / name) != info for name, info in manifest['outputs'].items()):
                raise ValueError('Published output hash mismatch')
            return
    write_json(manifest_path, dict(schema_version=1, status='running', fingerprint=fingerprint,
                                   inputs=inputs))
    states = [evaluate_model(s, cells, mapping, prompts, args, output, fingerprint, allowed) for s in specs]
    publish_outputs(output, states, mapping, inputs, fingerprint)


def registered_variant(label):
    """Return the exact manifest variant corresponding to a registered directory label."""
    for q, s, b, v in product(('as_printed', 'ascii'), ('B1', 'B2', 'B3'), (False, True), ('full', 'top10k')):
        variant = dict(boundary_rule=JOINT, quotes=q, separator=s, bos=b, vocab_mask=v)
        if variant_name(variant) == label:
            return variant
    raise ValueError(f'Unknown likelihood arm: {label}')


def strict_control_ids(panel, models, inputs):
    """Reconstruct strict IDs from the exact stored completion files bound by the arm."""
    controls = {}
    for model in models.values():
        entry = inputs['files']['greedy:' + model]
        path = Path(entry['path'])
        if file_info(path) != {k: entry[k] for k in ('sha256', 'bytes')}:
            raise ValueError(f'Greedy control changed: {model}')
        controls[model] = {r['prompt_id']: r['completion'] for r in json_rows(path)}
    return {c['cell_id'] for c in panel if strict_member(c['continuation'],
            controls[models[c['column_header']]][c['row_prompt_id']])}


def arm_output_verified(root, label, commit_sha, refs=REFS):
    """Verify files, variant, frozen model/cell identities and strict gate of a matrix arm."""
    target = root / 'outputs' / label
    try:
        variant = registered_variant(label)
        manifest = read_json(target / 'manifest.json')
        models = {r['header']: r['model'] for r in load_yaml(refs / 'paper_fig_columns_v1.yaml')['columns']}
        panel = read_json(refs / 'paper_fig9_11_cells_v1.json')['cells']
        grid = {(c['cell_id'], c['row_prompt_id'], c['column_header'], models[c['column_header']], source)
                for c in panel for source in SOURCES}
        if (manifest.get('status') != 'done' or manifest.get('commit_sha') != commit_sha
                or manifest['inputs'].get('commit_sha') != commit_sha
                or manifest['fingerprint'] != config_hash(manifest['inputs'])
                or manifest['inputs']['models'] != manifest['model_revisions']
                or manifest['inputs']['variant'] != variant or len(grid) != 384 or len(set(models.values())) != 8
                or set(manifest['model_revisions']) != set(models.values())):
            return False
        if set(likelihood_model_weights(manifest)) != set(models.values()):
            return False
        outputs = manifest['outputs']
        if set(outputs) != {'per_token.csv', 'per_cell.csv', 'per_column.csv', 'gate.json'}:
            return False
        if any(file_info(target / name) != info for name, info in outputs.items()):
            return False
        with (target / 'per_cell.csv').open(newline='') as stream:
            observed = [(r['item_id'], r['prompt_id'], r['column'], r['model'], r['source'])
                        for r in csv.DictReader(stream)]
        gate = read_json(target / 'gate.json')
        if len(observed) != len(grid) or set(observed) != grid or gate['variant'] != variant:
            return False
        if primary(variant):
            expected_ids = strict_control_ids(panel, models, manifest['inputs'])
            checks = gate['checks']
            return (gate['status'] == 'passed' and gate['applicable'] is True and gate['failed'] == []
                    and gate['expected_strict'] == gate['n_strict'] == len(checks) == 21
                    and set(checks) == expected_ids and len(expected_ids) == 21
                    and all(set(c) == {'ids_equal', 'all_argmax'} and all(v is True for v in c.values())
                            for c in checks.values()))
        return gate['status'] == 'not_applicable' and gate['applicable'] is False
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return False


def execute_job(args, plan):
    """Record done/failed Duke execution under a lock; never invoke Git or train a model."""
    configure_cache()
    directory = get_paths().runs / args.run_id
    variant = variant_options(args)
    output = None
    root = directory
    expected_arms = None
    if variant:
        label = variant_name(variant)
        directory = output = root / 'outputs' / label
        models = [s['key'] for s in plan[1]]
        expected_arms = {name: models for name in all_variant_names()}
        update_job(root, args, expected=expected_arms, plan={label: models},
                   verify=lambda arm: arm_output_verified(root, arm, args.git_sha))
    with locked(directory / '.printed_likelihood.lock'):
        target = directory / 'run.json'
        record = dict(status='running', command=sys.argv, commit_sha=args.git_sha, seed=661,
                      remote_dir=str(directory), diagnostic='p009_d3')
        if target.exists():
            previous = read_json(target)
            if (previous.get('commit_sha') != args.git_sha
                    or previous.get('diagnostic') != 'p009_d3'):
                raise ValueError('Run ID already belongs to different code/task')
        write_json(target, record)
        try:
            torch.manual_seed(661)
            execute_locked(args, plan, directory, output)
            record['status'] = 'done'
        except BaseException as error:
            record.update(status='failed', error=f'{type(error).__name__}: {error}')
            raise
        finally:
            write_json(target, record)
            if variant:
                update_job(root, args, expected=expected_arms, model=label,
                           error=record.get('error'),
                           verify=lambda arm: arm_output_verified(root, arm, args.git_sha))


def main(argv=None):
    """Parse D3 CLI args; preview without writes or run only on an allocated Duke GPU."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--boundary-rule', choices=(BOUNDARY_RULE, JOINT), default=BOUNDARY_RULE)
    parser.add_argument('--quotes', choices=('as_printed', 'ascii'), default='as_printed')
    parser.add_argument('--separator', choices=('B1', 'B2', 'B3'), default='B1')
    parser.add_argument('--bos', action='store_true')
    parser.add_argument('--vocab-mask', choices=('full', 'top10k'), default='full')
    parser.add_argument('--run-id', required=True)
    parser.add_argument('--cells', type=Path, default=REFS / 'paper_fig9_11_cells_v1.json')
    parser.add_argument('--columns', type=Path, default=REFS / 'paper_fig_columns_v1.yaml')
    parser.add_argument('--prompts', type=Path, default=REFS / 'fig9_11_prompts.yaml')
    parser.add_argument('--registry', type=Path, default=REGISTRY)
    parser.add_argument('--greedy-dir', type=Path,
                        default=get_paths().runs / 'eval-20261109-generate-v2')
    parser.add_argument('--generation-root', type=Path,
                        default=get_paths().runs / os.environ.get('P013_GENERATE_RUN_ID',
                            'eval-20261203-p013-generate') / 'outputs')
    parser.add_argument('--git-sha', default=os.environ.get('TS_GIT_SHA', ''))
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args(argv)
    safe_name(args.run_id)
    if args.boundary_rule == BOUNDARY_RULE and not primary(vars(args)):
        parser.error('Variant flags require --boundary-rule joint_encoding_v2')
    if args.quotes == 'ascii':
        frozen_ascii(REFS)
    plan = read_plan(args)
    if not args.apply:
        print(json.dumps(dict(status='dry_run', run_id=args.run_id, cells=len(plan[0]),
                              models=[s['key'] for s in plan[1]], boundary_rule=args.boundary_rule,
                              variant=variant_options(args), greedy_dir=str(args.greedy_dir),
                              generation_root=str(args.generation_root))))
        return 0
    if (not os.environ.get('SLURM_JOB_ID') or not os.environ.get('SLURMD_NODENAME')
            or not torch.cuda.is_available()
            or not get_paths().root.is_relative_to(Path(DEFAULT_ROOT))):
        parser.error('--apply requires an allocated Duke SLURM GPU at xtmp; no local experiments')
    if not re.fullmatch('[0-9a-f]{40}', args.git_sha):
        parser.error('--git-sha / TS_GIT_SHA must identify the committed rsync snapshot')
    execute_job(args, plan)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
