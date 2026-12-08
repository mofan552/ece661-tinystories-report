"""Registered prefix comparisons for printed and generated continuations."""

import re

from tools.paper_figs.compare import text_comparison

QUOTES = str.maketrans({'“': '"', '”': '"', '‘': "'", '’': "'"})
BIDI = dict.fromkeys(range(0x202A, 0x202F))


def strict(printed, generated):
    """Return the original nonempty whitespace-token prefix flag."""
    return text_comparison(printed, generated)['printed_matches_prefix']


def quote_unified(printed, generated):
    """Compare whitespace tokens after translating the four registered quote characters."""
    return strict(printed.translate(QUOTES), generated.translate(QUOTES))


def boundary(printed, generated):
    """Compare normalized literal prefixes, rejecting any ending inside a word span."""
    left, right = (' '.join(s.translate(QUOTES).translate(BIDI).split()) for s in (printed, generated))
    if not left or not right.startswith(left):
        return False
    cut = len(left)
    return not any(m.start() < cut < m.end() for m in re.finditer(r"\w+(?:['-]\w+)*", right))


RULES = {'strict': strict, 'quote_unified': quote_unified, 'boundary': boundary}
