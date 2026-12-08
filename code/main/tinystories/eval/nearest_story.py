"""Exact Fig 17: query-only count postings, bounded story shards and stable argmax."""

import argparse
import json
import os
import resource
import sys
import time
from itertools import islice
from pathlib import Path

import numpy as np

from tinystories.eval.overlap_io import (
    CORPORA,
    checked_artifact,
    corpus_identity,
    corpus_rows,
    job_record,
    require_duke,
    save_artifact,
)
from tinystories.eval.samples import json_rows
from tinystories.eval.text_ngrams import ngrams, tokenizer_identity
from tinystories.io_utils import config_hash, file_info

FORMS = ('membership', 'clipped')


def query_index(queries, k):
    """Map actual query tuples to exact integer IDs and return query count maps."""
    vocabulary, counts = {}, []
    for text in queries:
        mapped = {}
        for gram, count in ngrams(text, k).items():
            if gram not in vocabulary:
                vocabulary[gram] = len(vocabulary)
            mapped[vocabulary[gram]] = count
        counts.append(mapped)
    return vocabulary, counts


def story_postings(rows, vocabulary, k):
    """Return count-bearing postings restricted to exact query tuples in one shard."""
    postings = {}
    for local, (_, row) in enumerate(rows):
        for gram, count in ngrams(row['text'], k).items():
            column = vocabulary.get(gram)
            if column is not None:
                indexes, counts = postings.setdefault(column, ([], []))
                indexes.append(local)
                counts.append(count)
    return {column: (np.array(indexes, dtype=np.int32), np.array(counts, dtype=np.int64))
            for column, (indexes, counts) in postings.items()}


def score_shard(rows, postings, queries, maxima, query_batch_size):
    """Update running maxima from bounded integer overlap arrays; ties keep lowest ID."""
    for start in range(0, len(queries), query_batch_size):
        batch = queries[start:start + query_batch_size]
        membership = np.zeros((len(batch), len(rows)), dtype=np.int64)
        clipped = np.zeros_like(membership)
        for local, query in enumerate(batch):
            for column, query_count in query.items():
                if column in postings:
                    indexes, story_counts = postings[column]
                    membership[local, indexes] += 1
                    clipped[local, indexes] += np.minimum(query_count, story_counts)
            if not query:
                index, row = rows[0]
                update_best(maxima['clipped'], start + local,
                            {'score': 0., 'story_index': index, 'story_id': row['id']})
                continue
            for form, scores, denominator in [
                    ('membership', membership[local], len(query)),
                    ('clipped', clipped[local], sum(query.values()))]:
                best_local = int(np.argmax(scores))
                index, row = rows[best_local]
                candidate = {'score': int(scores[best_local]) / denominator,
                             'story_index': index, 'story_id': row['id']}
                update_best(maxima[form], start + local, candidate)


def update_best(results, index, candidate):
    """Retain the larger exact-query score, breaking ties by global story position."""
    old = results[index]
    if candidate['score'] is None:
        return
    if (old['score'] is None or candidate['score'] > old['score'] or
            (candidate['score'] == old['score'] and candidate['story_index'] is not None
             and (old['story_index'] is None or candidate['story_index'] < old['story_index']))):
        results[index] = candidate


def nearest_stories(queries, stories, k=2, shard_size=4096, query_batch_size=32,
                    shard_index=0, shard_count=1):
    """Stream all story rows; return exact per-query maxima for one global partition."""
    if k not in (2, 3):
        raise ValueError('Nearest-story k must be 2 or 3')
    if shard_size < 1 or query_batch_size < 1 or not 0 <= shard_index < shard_count:
        raise ValueError('Invalid shard size/count/index or query batch size')
    queries = list(queries)
    vocabulary, counts = query_index(queries, k)
    empty = {'score': None, 'story_index': None, 'story_id': None}
    maxima = {form: [dict(empty) for _ in queries] for form in FORMS}
    for index, query in enumerate(counts):
        if not query:
            maxima['clipped'][index]['score'] = 0.
    rows, total, selected = [], 0, 0
    for index, row in enumerate(stories):
        total += 1
        if index % shard_count != shard_index:
            continue
        selected += 1
        rows.append((index, row))
        if len(rows) == shard_size:
            score_shard(rows, story_postings(rows, vocabulary, k), counts, maxima, query_batch_size)
            rows.clear()
    if rows:
        score_shard(rows, story_postings(rows, vocabulary, k), counts, maxima, query_batch_size)
    return {'k': k, 'query_sha256': config_hash(queries), 'shard_index': shard_index,
            'undefined_count': {form: sum(row['score'] is None for row in maxima[form])
                                for form in FORMS},
            'empty_query_count': sum(not text.strip() for text in queries),
            'shard_count': shard_count, 'total_stories': total, 'selected_stories': selected,
            'query_grams': len(vocabulary), **maxima}


def reduce_results(results):
    """Reduce a complete, compatible shard set; reject missing/duplicate partitions."""
    if not results:
        raise ValueError('No shard results')
    first = results[0]
    count = first['shard_count']
    if len(results) != count or {r['shard_index'] for r in results} != set(range(count)):
        raise ValueError('Missing or duplicate shard partitions')
    for result in results:
        if any(result[key] != first[key] for key in
               ('k', 'query_sha256', 'shard_count', 'total_stories', 'query_grams')):
            raise ValueError('Incompatible shard identities')
        if any(len(result[form]) != len(first[form]) for form in FORMS):
            raise ValueError('Incompatible shard query count')
    if sum(r['selected_stories'] for r in results) != first['total_stories']:
        raise ValueError('Incomplete corpus shard coverage')
    merged = {**first, 'shard_index': 0, 'shard_count': 1,
              'selected_stories': first['total_stories']}
    for form in FORMS:
        merged[form] = [dict(row) for row in first[form]]
        for result in results[1:]:
            for index, row in enumerate(result[form]):
                update_best(merged[form], index, row)
    merged['undefined_count'] = {form: sum(row['score'] is None for row in merged[form])
                                 for form in FORMS}
    return merged


def benchmark(queries, factory, total_stories, query_count=100, story_count=50000, **kwargs):
    """Measure exact k2/k3 search on a bounded prefix; return wall/RSS/extrapolation."""
    if query_count < 1 or story_count < 1 or total_stories < story_count:
        raise ValueError('Benchmark counts must be positive and fit the full corpus')
    queries = list(queries)[:query_count]
    if len(queries) != query_count:
        raise ValueError('Not enough eligible benchmark queries')
    start = time.perf_counter()
    results = [nearest_stories(queries, islice(factory(), story_count), k=k, **kwargs) for k in (2, 3)]
    wall = time.perf_counter() - start
    if any(result['total_stories'] != story_count for result in results):
        raise ValueError('Not enough benchmark stories')
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return {'queries': query_count, 'stories': story_count, 'k': [2, 3], 'wall_seconds': wall,
            'peak_rss_bytes': int(rss if sys.platform == 'darwin' else rss * 1024),
            'peak_rss_scope': 'process lifetime high-water mark, includes interpreter/imports',
            'full_corpus_stories': total_stories,
            'extrapolated_full_seconds': wall * total_stories / story_count,
            'extrapolation': 'linear scenario for same query count; not a measured full run',
            'query_union_sizes': {str(r['k']): r['query_grams'] for r in results},
            'shard_size': kwargs.get('shard_size', 4096), 'tokenizer': tokenizer_identity()}


def main(argv=None):
    """Preview or run C2 benchmark on Duke; never run a real-data benchmark locally."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--queries', type=Path, required=True)
    parser.add_argument('--corpus', choices=CORPORA, default='cleaned_train')
    parser.add_argument('--benchmark', nargs=2, type=int, default=[100, 50000], metavar=('QUERIES', 'STORIES'))
    parser.add_argument('--total-stories', type=int, required=True)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--git-sha', default=os.environ.get('TS_GIT_SHA', ''))
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args(argv)
    if not args.apply:
        print(json.dumps({'status': 'dry_run', 'benchmark': args.benchmark, 'corpus': args.corpus}))
        return
    require_duke(args.git_sha)
    identity = {'corpus': corpus_identity(args.corpus), 'queries': file_info(args.queries),
                'benchmark': args.benchmark, 'total_stories': args.total_stories,
                'commit_sha': args.git_sha}
    with job_record(args.out.parent, args.git_sha, identity):
        report = checked_artifact(args.out, identity)
        if report is None:
            queries = [row['completion'] for row in json_rows(args.queries) if not row.get('exclusion')]
            report = benchmark(queries, lambda: corpus_rows(args.corpus), args.total_stories,
                               *args.benchmark)
            save_artifact(args.out, identity, report)
    print(json.dumps(report))


if __name__ == '__main__':
    main()
