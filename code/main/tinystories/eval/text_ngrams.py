"""Pinned word normalization and both directional ROUGE interpretations."""

from collections import Counter
from importlib.metadata import version
from math import nan

from rouge_score.tokenizers import DefaultTokenizer

_TOKENIZER = DefaultTokenizer(use_stemmer=False)


def tokenizer_identity():
    """Return the checked package version and normalization policy for manifests."""
    installed = version('rouge-score')
    if installed != '0.1.2':
        raise ValueError(f'Expected rouge_score==0.1.2, found {installed}')
    return {'package': 'rouge_score', 'version': installed, 'stemming': False,
            'tokenizer': 'rouge_score.tokenizers.DefaultTokenizer'}


def word_tokens(text):
    """Tokenize one text using pinned ROUGE normalization; return word strings."""
    return _TOKENIZER.tokenize(text)


def ngrams(text, k=2):
    """Return tuple-keyed occurrence counts within one text; require positive k."""
    if k < 1:
        raise ValueError('k must be positive')
    tokens = word_tokens(text)
    return Counter(tuple(tokens[i:i + k]) for i in range(len(tokens) - k + 1))


def counts_precision(generation, reference, form='membership'):
    """Return directional precision; empty membership is NaN, empty clipped is zero."""
    if form == 'membership':
        denominator = len(generation)
        numerator = len(generation.keys() & reference.keys())
    elif form == 'clipped':
        denominator = sum(generation.values())
        numerator = sum(min(count, reference[gram]) for gram, count in generation.items())
    else:
        raise ValueError(f'Unknown overlap form: {form}')
    return numerator / denominator if denominator else (nan if form == 'membership' else 0.)


def membership_precision(t1, t2, k=2):
    """Return set precision of generation t1 against reference t2 (empty t1: NaN)."""
    return counts_precision(ngrams(t1, k), ngrams(t2, k), 'membership')


def clipped_precision(t1, t2, k=2):
    """Return clipped-count precision of generation t1 against reference t2."""
    return counts_precision(ngrams(t1, k), ngrams(t2, k), 'clipped')


def counts_fmeasure(t1, t2, form='membership'):
    """Return symmetric F1; empty clipped inputs score zero, membership is undefined."""
    if form not in ('membership', 'clipped'):
        raise ValueError(f'Unknown overlap form: {form}')
    if not t1 or not t2:
        return nan if form == 'membership' else 0.
    precision = counts_precision(t1, t2, form)
    recall = counts_precision(t2, t1, form)
    return 2 * precision * recall / (precision + recall) if precision + recall else 0.


def fmeasure(t1, t2, k=2, form='membership'):
    """Return membership or clipped F1 on texts with the form's empty convention."""
    return counts_fmeasure(ngrams(t1, k), ngrams(t2, k), form)
