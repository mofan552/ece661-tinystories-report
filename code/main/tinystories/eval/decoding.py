"""Batched EOS-only decoding with independent, batch-invariant sampling RNGs."""

import torch

from tinystories.eval.paper_variants import PAPER_SETS, mask_logits
from tinystories.filtering import EOS


def decoding_parameters(task):
    """Return all effective sampling controls for a generation set; reject unknown sets."""
    if task not in ('e1', 'e2_greedy', 'e2_temp1', 'c9', *PAPER_SETS):
        raise ValueError(f'Unknown generation set: {task}')
    sample = task in ('e2_temp1', 'c9')
    return {'do_sample': sample, 'temperature': 1.0, 'top_k': 0, 'top_p': 1.0,
            'repetition_penalty': 1.0, 'num_beams': 1, 'no_repeat_ngram_size': 0,
            'min_new_tokens': 0, 'max_new_tokens': 400 if task == 'c9' else
            256 if task.startswith('e2') else 64, 'stop': 'eos_only',
            'context_ceiling': 512, 'dtype': 'fp32', 'use_cache': True,
            'skip_special_tokens': True, 'clean_up_tokenization_spaces': False,
            'cap_policy': 'min(task_cap, 512 - prefix_tokens); stop at EOS'}


def prepare_item(row, tokenizer, task, bos=False):
    """Encode an input without truncating its prefix; return exclusions or token budget."""
    row = dict(row)
    if row.get('exclusion'):
        return row
    ids = tokenizer.encode(row['prompt'], add_special_tokens=False)
    if bos and ids:
        ids = [EOS, *ids]
    budget = min(decoding_parameters(task)['max_new_tokens'], 512 - len(ids))
    row.update(prefix_tokens=len(ids), context_truncated=False)
    if not ids or budget <= 0 or (task.startswith('e1') and budget < 64):
        row['exclusion'] = 'prefix_exceeds_context_budget' if ids else 'empty_prefix'
        return row
    row.update(input_ids=ids, max_new_tokens=budget)
    if task.startswith('e2'):
        original = tokenizer.encode(row['reference'], add_special_tokens=False)
        row.update(reference_tokens=len(original), reference_exceeds_cap=len(original) > budget)
    row['context_truncated'] = budget < decoding_parameters(task)['max_new_tokens']
    return row


@torch.inference_mode()
def decode_batch(model, items, eos_token_id, do_sample=False, allowed=None):
    """Return generated token lists with independent seeds, per-row caps and EOS stops."""
    if not items:
        return []
    if eos_token_id is None or any(not x['input_ids'] or x['max_new_tokens'] < 1 for x in items):
        raise ValueError('Need nonempty prefixes, positive budgets and a valid EOS')
    device = next(model.parameters()).device
    width = max(len(x['input_ids']) for x in items)
    if width + max(x['max_new_tokens'] for x in items) > 512:
        by_cap = {}
        for index, item in enumerate(items):
            by_cap.setdefault(item['max_new_tokens'], []).append((index, item))
        if len(by_cap) == 1:
            raise ValueError('Batch exceeds the 512-token context ceiling')
        result = [None] * len(items)
        for group in by_cap.values():
            tokens = decode_batch(model, [item for _, item in group], eos_token_id, do_sample, allowed)
            for (index, _), value in zip(group, tokens, strict=True):
                result[index] = value
        return result
    ids = torch.full((len(items), width), eos_token_id, dtype=torch.long, device=device)
    mask = torch.zeros_like(ids)
    for i, item in enumerate(items):
        ids[i, -len(item['input_ids']):] = torch.tensor(item['input_ids'], device=device)
        mask[i, -len(item['input_ids']):] = 1
    generators = [torch.Generator(device=device).manual_seed(x['seed']) for x in items]
    generated, done, past = [[] for _ in items], [False] * len(items), None
    for step in range(max(x['max_new_tokens'] for x in items)):
        positions = mask.cumsum(-1) - 1
        positions.masked_fill_(mask == 0, 0)
        output = model(input_ids=ids, attention_mask=mask,
                       position_ids=positions if past is None else positions[:, -1:],
                       past_key_values=past, use_cache=True)
        logits = output.logits[:, -1].float()
        next_tokens = choose_tokens(logits, generators, do_sample, allowed)
        for i, token in enumerate(next_tokens.tolist()):
            if not done[i]:
                generated[i].append(token)
                done[i] = token == eos_token_id or step + 1 >= items[i]['max_new_tokens']
        if all(done):
            break
        past = output.past_key_values
        column = next_tokens[:, None]
        ids = column if past is not None else torch.cat((ids, column), dim=1)
        mask = torch.cat((mask, torch.ones_like(column)), dim=1)
    return generated


def choose_tokens(logits, generators, sample, allowed=None):
    """Return greedy or unfiltered temperature-1 tokens using a per-item RNG."""
    if not torch.isfinite(logits).all():
        raise ValueError('Nonfinite model logits')
    logits = mask_logits(logits, allowed)
    if not sample:
        return logits.argmax(-1)
    probabilities = torch.softmax(logits, dim=-1)
    return torch.stack([torch.multinomial(row, 1, generator=rng)[0]
                        for row, rng in zip(probabilities, generators, strict=True)])
