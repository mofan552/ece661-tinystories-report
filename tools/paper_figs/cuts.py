"""Literal whitespace-word and punctuation-based cuts for paper comparisons.

The stored identifier of the punctuation-based cut is `sentence_cut`; reports map it to
its published name (see tools/aggregate/p013_markdown.py).
"""

import re


def word_cut(text, count):
    """Return a literal prefix of text through count whitespace tokens; preserve shorter text."""
    spans = list(re.finditer(r'\S+', text))
    if len(spans) <= count:
        return text
    return text[:spans[count - 1].end()] if count else ''


def sentence_cut(text, count):
    """Keep the first terminator in word count or later and adjacent closing quotes."""
    words = list(re.finditer(r'\S+', text))
    if len(words) < count or not words:
        return text
    start = words[max(count - 1, 0)].start()
    end = re.search(r"""[.!?]+["'”’]*""", text[start:])
    return text[:start + end.end()] if end else text
