"""Exact vocabulary, ordered BPE merges and EOS identities for generation provenance."""

import json

from tinystories.io_utils import config_hash


def tokenizer_signature(tokenizer):
    """Return hashes of sorted token/id items and ordered merges, plus EOS; reject non-BPE."""
    if hasattr(tokenizer, 'backend_tokenizer'):
        model = json.loads(tokenizer.backend_tokenizer.to_str())['model']
        if model.get('type') != 'BPE' or 'merges' not in model:
            raise ValueError('Expected a BPE tokenizer with inspectable merges')
        merges = [merge.split(' ') if isinstance(merge, str) else merge
                  for merge in model['merges']]
    elif hasattr(tokenizer, 'bpe_ranks'):
        merges = [list(pair) for pair, rank in sorted(tokenizer.bpe_ranks.items(),
                                                      key=lambda item: item[1])]
    else:
        raise ValueError('Tokenizer merges cannot be verified')
    if tokenizer.eos_token_id is None:
        raise ValueError('Tokenizer missing EOS')
    return {'vocab_sha256': config_hash(sorted(tokenizer.get_vocab().items())),
            'merges_sha256': config_hash(merges), 'eos_token_id': tokenizer.eos_token_id}


def verify_tokenizer(candidate, pinned):
    """Return both exact signatures only when candidate matches pinned vocab, merges and EOS."""
    actual, reference = tokenizer_signature(candidate), tokenizer_signature(pinned)
    if actual != reference:
        raise ValueError('Released tokenizer differs from pinned vocab mapping, merges or EOS')
    return {'status': 'equal_to_pinned', 'actual': actual, 'pinned': reference}
