"""Bind the likelihood CSV grid to the registered printed panel and generation rows."""

import re
from functools import lru_cache

from tools.paper_figs.p013_inputs import load_rows

from tinystories.eval.generate import DATA_CONFIG, REGISTRY, load_yaml
from tinystories.eval.paper_variants import ascii_quotes, joint_boundary, separator, vocabulary
from tinystories.eval.printed_likelihood import primary
from tinystories.filtering import EOS, VOCAB_SIZE


@lru_cache(maxsize=2)
def pinned_tokenizer(xl):
    """Use the same locally cached tokenizer pin as the likelihood producer."""
    from transformers import AutoTokenizer

    spec = (next(s for s in load_yaml(REGISTRY)['models'] if s['key'] == 'gpt2_xl')
            if xl else load_yaml(DATA_CONFIG)['tokenizer'])
    return AutoTokenizer.from_pretrained(spec['name'], revision=spec['revision'], local_files_only=True)


def control_reader(new_root, gen_rows, prompts, sha):
    """Return a cached lookup of historical primary or matching regenerated controls."""
    @lru_cache(maxsize=None)
    def rows(model, quotes, bos, mask, historical):
        """Read verified IDs and text from the exact model and generation setting."""
        if historical:
            return gen_rows[model, 'pdf']
        task = 'e1_paper_ascii' if quotes == 'ascii' else 'e1_paper'
        label = task + ('__bos' if bos else '') + ('__top10k' if mask == 'top10k' else '')
        return load_rows(new_root / model / label / 'e1.jsonl', model, label, prompts, sha,
                         generation_variant=dict(prompt_set=task, bos=bos, vocab_mask=mask))[0]

    def control(model, variant, pid):
        """Select one generation row for a scored cell."""
        return rows(model, variant['quotes'], variant['bos'], variant['vocab_mask'], primary(variant))[pid]
    return control


def panel_contract(panel, prompts, columns, variant, control):
    """Derive printed and control targets, separators and cell identities from verified inputs."""
    expected = {}
    for cell in panel:
        pid, column = cell['row_prompt_id'], cell['column_header']
        model = columns[column]
        prompt, text = prompts[pid]['text'], cell['continuation']
        if variant['quotes'] == 'ascii':
            prompt, text = ascii_quotes(prompt), ascii_quotes(text)
        sep = separator(variant['separator'], pid, text)
        _, targets, changed, start = joint_boundary(pinned_tokenizer(model == 'gpt2_xl'), prompt, text, sep,
                                                   variant['bos'])
        ids = control(model, variant, pid).get('generated_token_ids')
        if not targets or not isinstance(ids, list) or not all(type(i) is int for i in ids):
            raise ValueError(f"Missing printed targets or generated token IDs: {cell['cell_id']}")
        for source, tokens in [('printed', targets), ('greedy_control', ids[:len(targets)])]:
            expected[column, model, source, cell['cell_id']] = (pid, len(targets), tokens, changed, start)
    return expected


def verify_span(row, tokens, variant, reference):
    """Require ordered positions, registered flags and independently reconstructed targets."""
    n = len(tokens)
    printed = int(row['printed_n_tokens'])
    editorial = row['item_id'] == 'f10_r05_c03'
    if not tokens and (row['source'] == 'printed' or reference[2]):
        raise ValueError(f"Forbidden empty span for registered generation: {row['item_id']}")
    if (printed <= 0 or (row['source'] == 'printed' and n != printed)
            or [t['position'] for t in tokens] != list(range(n))
            or row['has_editorial_marker'] != str(editorial)
            or any(t['prompt_id'] != row['prompt_id'] or t['has_editorial_marker'] != editorial
                   or str(t['prompt_tokens_changed']) != row['prompt_tokens_changed'] for t in tokens)):
        raise ValueError(f"Invalid cell token count, positions or identity: {row['item_id']}")
    pid, expected_n, ids, changed, start = reference
    if (row['prompt_id'] != pid or printed != expected_n or row['prompt_tokens_changed'] != str(changed)
            or [t['token_id'] for t in tokens] != ids):
        raise ValueError(f"Cell disagrees with frozen panel or generation: {row['item_id']}")
    if row['source'] == 'printed' and variant['separator'] != 'B1':
        positions = [t['position'] for t in tokens if t['post_sep']]
        if positions and positions != list(range(positions[0], n)):
            raise ValueError(f"Non-contiguous post_sep suffix: {row['item_id']}")
        if positions != list(range(start, n)):
            raise ValueError(f"Wrong registered start of post_sep suffix: {row['item_id']}")


def mask_archive(inputs, tokens, previous, processed_dir):
    """Verify the archived counting corpus, allowed IDs, mask membership and inter-arm identity."""
    selection = inputs.get('vocabulary', {})
    ids = selection.get('allowed_ids')
    if (not isinstance(ids, list) or len(ids) != 10001 or EOS not in ids
            or not all(type(i) is int and 0 <= i < VOCAB_SIZE for i in ids)
            or len(set(ids)) != len(ids) or selection.get('source') != 'token_counts.npy'):
        raise ValueError('Incomplete archived top-10K mask selection')
    for source in (selection, selection.get('train_bin', {})):
        if not re.fullmatch('[a-f0-9]{64}', source.get('sha256', '')) or source.get('bytes', 0) <= 0:
            raise ValueError('Incomplete top-10K cleaned training corpus or count provenance')
    reconstructed = vocabulary(processed_dir)
    allowed = set(ids)
    if (set(reconstructed['allowed_ids']) != allowed
            or any(reconstructed[k] != selection.get(k) for k in ('sha256', 'bytes', 'train_bin'))):
        raise ValueError('Archived mask differs from reconstructed top-10K vocabulary')
    if any(t['in_mask'] != (t['token_id'] in allowed) for t in tokens):
        raise ValueError('Token mask flag differs from archived allowed IDs')
    archive = selection | {'counting_corpus': 'cleaned TinyStories training split',
                           'tie_rule': 'descending count, then ascending token ID; EOS included separately'}
    if previous is not None and archive != previous:
        raise ValueError('Registered top-10K arms use different masks or counting corpora')
    return archive
