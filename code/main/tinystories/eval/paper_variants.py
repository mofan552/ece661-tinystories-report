"""Shared inputs and decoding policy for the paper-prompt sensitivity arms."""

import numpy as np
import torch

from tinystories.filtering import EOS, VOCAB_SIZE, rank_tokens
from tinystories.io_utils import file_info, read_json

ASCII_PROMPTS = 'fig9_11_prompts_ascii_v1.yaml'
PAPER_SETS = ('e1_paper', 'e1_paper_ascii')
JOINT = 'joint_encoding_v2'
BLANK_LINE = {'f9_05', 'f9_06', 'f11_01', 'f11_03', 'f11_05'}


def ascii_quotes(text):
    """Map exactly four typographic quotes in text, preserving all other characters."""
    return text.translate(str.maketrans({'“': '"', '”': '"', '‘': "'", '’': "'"}))


def frozen_ascii(refs):
    """Verify the registered ASCII asset and return both file identities."""
    freeze = refs / 'freeze_p013.json'
    asset = file_info(refs / ASCII_PROMPTS)
    saved = read_json(freeze)
    if (saved['status'] != 'frozen_before_generation'
            or saved['files'] != {ASCII_PROMPTS: asset['sha256']}):
        raise ValueError('ASCII prompt freeze mismatch')
    return {'freeze': file_info(freeze), ASCII_PROMPTS: asset}


def separator(rule, prompt_id, continuation):
    """Return the preregistered separator before this printed continuation."""
    if rule == 'B3' and prompt_id == 'f9_07':
        return '.\n\n'
    if rule in ('B2', 'B3') and prompt_id in BLANK_LINE:
        return '\n\n'
    if rule not in ('B1', 'B2', 'B3'):
        raise ValueError(f'Unknown separator rule: {rule}')
    return '' if continuation.startswith(',') else ' '


def joint_boundary(tokenizer, prompt, continuation, sep, bos=False):
    """Return joint prefix, scored targets, prompt-change flag and post-separator start."""
    original = tokenizer.encode(prompt, add_special_tokens=False)
    encoded = tokenizer(prompt + sep + continuation, add_special_tokens=False,
                        return_offsets_mapping=True)
    ids = encoded['input_ids']
    changed = ids[:len(original)] != original
    split = len(original)
    if not original or not continuation:
        raise ValueError('Joint encoding requires nonempty prompt and continuation text')
    prefix = ([EOS] if bos else []) + ids[:split]
    # A token crossing into continuation text belongs to the post-separator span.
    offsets = encoded['offset_mapping'][split:]
    post_start = next((i for i, (_, end) in enumerate(offsets) if end > len(prompt + sep)),
                      len(offsets))
    return prefix, ids[split:], changed, post_start


def top_ids(counts, k, eos):
    """Select the k highest-count lexical IDs with deterministic ties, plus EOS."""
    if (counts.ndim != 1 or counts.dtype.kind != 'i' or np.any(counts < 0)
            or not 0 <= eos < len(counts) or counts[eos] or not 0 < k < len(counts)):
        raise ValueError('Invalid cleaned-train token counts or vocabulary size')
    ranks = rank_tokens(counts, eos)
    return np.flatnonzero(ranks < k).tolist()


def vocabulary(processed):
    """Read registered Duke counts and return the allowed IDs and source provenance."""
    name = 'token_counts.npy'
    manifest = read_json(processed / 'manifest.json')
    registration = manifest['derived_splits']['p007']
    info = file_info(processed / name)
    if (info != manifest['outputs'][name] or info != registration['outputs'][name]
            or registration['source']['train_assets']['train.bin'] != manifest['outputs']['train.bin']):
        raise ValueError('Cleaned-train count provenance mismatch')
    counts = np.load(processed / name, allow_pickle=False)
    if counts.shape != (VOCAB_SIZE,):
        raise ValueError('Counts differ from the pinned GPT-2 vocabulary size')
    return {'source': name, **info, 'train_bin': manifest['outputs']['train.bin'],
            'allowed_ids': top_ids(counts, 10000, EOS)}


def mask_logits(logits, allowed):
    """Set logits outside allowed token IDs to negative infinity on the same device."""
    if allowed is None:
        return logits
    keep = torch.zeros(logits.size(-1), dtype=torch.bool, device=logits.device)
    keep[allowed] = True
    return logits.masked_fill(~keep, -torch.inf)
