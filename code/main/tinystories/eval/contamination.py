"""Streaming lexical contamination screen; no model outputs or ROUGE semantics."""

import re
from collections import Counter, defaultdict

BOILERPLATE = {('once', 'upon', 'a', 'time', 'there', 'was'),
               ('upon', 'a', 'time', 'there', 'was', 'a')}
NORMALIZATION = 'lowercase_unicode_word_v1'


def words(text):
    """Return lowercased Unicode word tokens for lexical screening, not ROUGE."""
    return tuple(re.findall(r'\w+', text.lower()))


def spans(tokens, size=6):
    """Return overlapping size-word tuples from one story; never cross boundaries."""
    return {tokens[i:i + size] for i in range(len(tokens) - size + 1)}


def screen(prompts, corpora, nearest_count=3):
    """Stream split→story iterables; return bounded hit evidence and nearest matches."""
    if not prompts or not corpora or nearest_count < 1:
        raise ValueError('Need prompts, corpora and a positive nearest count')
    queries = {p['id']: words(p['text']) for p in prompts}
    if len(queries) != len(prompts) or any(not q for q in queries.values()):
        raise ValueError('Prompt IDs must be unique and have at least one word')
    gram_index, word_index = defaultdict(set), defaultdict(set)
    for key, tokens in queries.items():
        for gram in spans(tokens):
            gram_index[gram].add(key)
        for word in set(tokens):
            word_index[word].add(key)
    results = {key: {'id': key, 'boilerplate_hits': [], 'non_boilerplate_hits': [],
                     'blocking_matches': [], 'blocking_story_count': 0,
                     'hit_counts': {}, 'nearest': {}, 'normalized_substring_hits': 0}
               for key in queries}
    sizes = {}
    for split, stories in corpora.items():
        sizes[split] = scan_split(stories, split, queries, gram_index, word_index,
                                  results, nearest_count)
        if not sizes[split]:
            raise ValueError(f'Empty corpus: {split}')
    return {'schema_version': 2, 'normalization': NORMALIZATION, 'span_words': 6,
            'gate': 'single_story_12_words_or_30_percent_six_spans_or_whole_prompt',
            'name': 'lexical contamination screen', 'corpus_stories': sizes,
            'passed': not any(r['blocking_story_count'] for r in results.values()),
            'boilerplate_allowlist': [' '.join(g) for g in sorted(BOILERPLATE)],
            'nearest_definition': 'non-boilerplate six-word hits, all six-word hits, word-set Jaccard descending',
            'prompts': list(results.values())}


def scan_split(stories, split, queries, gram_index, word_index, results, limit):
    """Update bounded per-prompt evidence from a split; return number of stories."""
    count = 0
    query_sizes = {key: len(set(query)) for key, query in queries.items()}
    normalized_queries = {key: ' ' + ' '.join(query) + ' ' for key, query in queries.items()}
    long_spans = {key: spans(query, 12) for key, query in queries.items()}
    query_spans = {key: Counter(query[i:i + 6] for i in range(len(query) - 5))
                   for key, query in queries.items()}
    for story in stories:
        count += 1
        tokens = words(story['text'])
        token_set = set(tokens)
        normalized_story = ' ' + ' '.join(tokens) + ' '
        story_long_spans = spans(tokens, 12)
        gram_hits, candidates = defaultdict(set), Counter()
        for gram in spans(tokens) & gram_index.keys():
            for key in gram_index[gram]:
                gram_hits[key].add(gram)
        for word in token_set & word_index.keys():
            candidates.update(word_index[word])
        if count <= limit:
            for key in queries:
                candidates.setdefault(key, 0)
        for key, overlap in candidates.items():
            result = results[key]
            hits = gram_hits[key]
            for gram in hits:
                label = 'boilerplate_hits' if gram in BOILERPLATE else 'non_boilerplate_hits'
                hit_key = split + ':' + ' '.join(gram)
                result['hit_counts'][hit_key] = result['hit_counts'].get(hit_key, 0) + 1
                if sum(h['span'] == ' '.join(gram) and h['split'] == split
                       for h in result[label]) < limit:
                    result[label].append({'split': split, 'story_id': story['id'],
                                          'span': ' '.join(gram)})
            whole_prompt = normalized_queries[key] in normalized_story
            if whole_prompt:
                result['normalized_substring_hits'] += 1
            shared_positions = sum(query_spans[key][gram] for gram in hits)
            span_count = len(queries[key]) - 5
            reasons = []
            if long_spans[key] & story_long_spans:
                reasons.append('contiguous_12_words')
            if span_count > 0 and shared_positions * 10 >= span_count * 3:
                reasons.append('six_span_coverage_at_least_30_percent')
            if whole_prompt:
                reasons.append('whole_normalized_prompt')
            if reasons:
                result['blocking_story_count'] += 1
                if len(result['blocking_matches']) < limit:
                    result['blocking_matches'].append({
                        'split': split, 'story_id': story['id'], 'reasons': reasons,
                        'shared_six_span_positions': shared_positions,
                        'prompt_six_span_positions': span_count,
                        'six_span_coverage': shared_positions / span_count if span_count > 0 else None})
            score = overlap / (query_sizes[key] + len(token_set) - overlap)
            nearest = result['nearest'].setdefault(split, [])
            rank = (-len(hits - BOILERPLATE), -len(hits), -score, story['id'])
            if len(nearest) == limit:
                tail = nearest[-1]
                if rank >= (-tail['non_boilerplate_hits'], -tail['six_word_hits'],
                            -tail['word_jaccard'], tail['story_id']):
                    continue
            match = {'story_id': story['id'], 'six_word_hits': len(hits),
                     'non_boilerplate_hits': len(hits - BOILERPLATE),
                     'word_jaccard': score, 'text': story['text']}
            nearest.append(match)
            nearest.sort(key=lambda m: (-m['non_boilerplate_hits'], -m['six_word_hits'],
                                        -m['word_jaccard'], m['story_id']))
            del nearest[limit:]
    return count
