"""Per-run E2 Figs 14–17 in tidy CSV, with original baselines and exact shard reduction."""

import argparse
import csv
import json
import math
import os
from collections import Counter
from datetime import datetime
from pathlib import Path

from tinystories.eval.nearest_story import FORMS, nearest_stories, reduce_results
from tinystories.eval.ngram_tables import NgramTable
from tinystories.eval.overlap_io import (
    CORPORA,
    checked_artifact,
    corpus_identity,
    corpus_rows,
    identity_fingerprint,
    identity_matches,
    job_record,
    locked,
    require_duke,
    save_artifact,
)
from tinystories.eval.samples import json_rows
from tinystories.eval.text_ngrams import (
    counts_fmeasure,
    counts_precision,
    ngrams,
    tokenizer_identity,
)
from tinystories.io_utils import (
    atomic_file,
    config_hash,
    file_info,
    read_json,
    safe_name,
    write_json,
)
from tinystories.paths import get_paths

TRACKS = {'cleaned_train': 'train_cleaned', 'cleaned_val': 'val',
          'original_v1_train': 'train_original_v1'}
FIELDS = ['model_key', 'run_seed', 'sample_set', 'decoding', 'item_id', 'source_id',
          'prompt_seed', 'p007_membership', 'role', 'figure', 'form', 'k', 'corpus',
          'corpus_track', 'value', 'weight', 'gram', 'story_index', 'story_id',
          'exclusion', 'truncated', 'context_truncated', 'reference_exceeds_cap',
          'undefined', 'undefined_pairs', 'value_zero_filled', 'genuine_empty_generation']


def model_seed(spec):
    """Return a training seed from explicit registry overrides; released models: None."""
    seeds = [int(value.split('=', 1)[1]) for value in spec.get('overrides', [])
             if value.startswith('seed=')]
    return seeds[-1] if seeds else None


def model_corpora(spec):
    """Return full cleaned/original tracks plus the model's own P007 training subset."""
    corpora = ['cleaned_train', 'original_v1_train']
    splits = [value.split('=', 1)[1] for value in spec.get('overrides', [])
              if value.startswith('train_split=')]
    if splits:
        if splits[-1] not in CORPORA:
            raise ValueError('Unknown model training subset')
        if splits[-1] not in corpora:
            corpora.append(splits[-1])
    return corpora


def load_generations(model_directory):
    """Verify completed 5a outputs and shared samples; return spec, groups, provenance."""
    directory = Path(model_directory)
    manifest = read_json(directory / 'manifest.json')
    if config_hash(manifest['inputs']) != manifest['fingerprint']:
        raise ValueError('Generation manifest fingerprint mismatch')
    spec = manifest['inputs']['spec']
    samples = read_json(directory.parent / 'e2_samples.json')
    if (config_hash(samples['identity']) != samples['fingerprint'] or
            config_hash(samples['samples']) != samples['sha256']):
        raise ValueError('Shared E2 sample checksum mismatch')
    items = [dict(row, item_id=row['track'] + ':' + row['id']) for row in samples['samples']]
    expected = [row['item_id'] for row in items]
    if len(expected) != len(set(expected)):
        raise ValueError('Duplicate frozen sample IDs')
    groups, files = {}, {}
    for task in ('e2_greedy', 'e2_temp1'):
        entry = manifest['outputs'].get(task)
        if entry is None:
            raise ValueError(f'Missing generation output: {task}')
        path = directory / f'{task}.jsonl'
        if (entry['status'] != 'done' or entry['count'] != len(items) or
                entry['expected'] != len(items) or file_info(path) != entry['file']):
            raise ValueError(f'Incomplete/corrupt generation output: {task}')
        settings = manifest['inputs']['decoding'][task]
        if entry['input_sha256'] != config_hash({'items': items, 'decoding': settings}):
            raise ValueError('Generation inputs differ from shared samples')
        rows = list(json_rows(path))
        if [row.get('item_id') for row in rows] != expected:
            raise ValueError('Generation item order/count mismatch')
        for row, item in zip(rows, items, strict=True):
            if any(row.get(key) != value for key, value in item.items()):
                raise ValueError('Generation row differs from frozen sample')
            if not row.get('exclusion') and not isinstance(row.get('completion'), str):
                raise ValueError('Missing continuation-only completion')
            if row['track'] not in TRACKS:
                raise ValueError('Unknown E2 sample track')
            groups.setdefault((TRACKS[row['track']], task.removeprefix('e2_')), []).append(row)
        files[task] = file_info(path)
    return spec, groups, {'manifest': file_info(directory / 'manifest.json'), 'outputs': files,
                          'samples': file_info(directory.parent / 'e2_samples.json'),
                          'corpora': manifest['inputs']['corpora']}


def query_texts(rows):
    """Return aligned generation+original queries, masking excluded items in both roles."""
    return [row.get(field, '') if not row.get('exclusion') else ''
            for field in ('completion', 'reference') for row in rows]


def neighbour_f1(texts, k=2, form='membership', exclusions=None):
    """Return leave-one-out max F1 and undefined-pair counts within exactly one run."""
    counts = [ngrams(text, k) for text in texts]
    exclusions = exclusions or [False] * len(counts)
    results = []
    for index, own in enumerate(counts):
        if exclusions[index]:
            results.append((math.nan, 0))
            continue
        scores = [counts_fmeasure(own, other, form) for j, other in enumerate(counts)
                  if j != index and not exclusions[j]]
        finite = [score for score in scores if math.isfinite(score)]
        maximum = max(finite) if finite else 0. if form == 'clipped' and not own else math.nan
        results.append((maximum, len(scores) - len(finite)))
    return results


def metric_row(base, figure, form, k, corpus, value, **extra):
    """Construct one tidy row with explicit undefined state and frequency weight."""
    excluded = bool(base.get('exclusion'))
    undefined = excluded or value is None or not math.isfinite(value)
    return {**base, 'figure': figure, 'form': form, 'k': k, 'corpus': corpus,
            'corpus_track': 'paper_original_v1' if corpus == 'original_v1_train' else
            'cleaned_cross_model' if corpus == 'cleaned_train' else
            'own_subset' if corpus.startswith('train_') else 'paired_continuation',
            'value': math.nan if undefined else value, 'weight': 1,
            'undefined': int(undefined), 'undefined_pairs': 0,
            'value_zero_filled': math.nan if excluded else 0. if undefined else value, **extra}


def score_group(spec, sample_set, decoding, rows, tables, nearest):
    """Yield occurrence-weighted Figs 14–17 rows for generation and original baselines."""
    texts = query_texts(rows)
    n = len(rows)
    for role_index, role in enumerate(('generation', 'original')):
        own_texts = texts[role_index * n:(role_index + 1) * n]
        neighbours = {form: neighbour_f1(own_texts, form=form,
                                        exclusions=[bool(r.get('exclusion')) for r in rows])
                      for form in FORMS}
        for index, (row, text) in enumerate(zip(rows, own_texts, strict=True)):
            base = {'model_key': spec['key'], 'run_seed': model_seed(spec),
                    'sample_set': sample_set, 'decoding': decoding, 'role': role,
                    'item_id': row['item_id'], 'source_id': row.get('source_id', ''),
                    'prompt_seed': row['seed'], 'p007_membership': json.dumps(
                        row.get('p007_membership', {}), sort_keys=True),
                    'exclusion': row.get('exclusion', ''),
                    'genuine_empty_generation': int(not row.get('exclusion') and
                                                    not row.get('completion', '').strip()),
                    'truncated': int(bool(row.get('truncated'))) if role == 'generation' else 0,
                    **{name: int(bool(row.get(name))) for name in
                       ('context_truncated', 'reference_exceeds_cap')}}
            for form in FORMS:
                reference = row.get('reference', '') if not row.get('exclusion') else ''
                value = counts_precision(ngrams(text, 2), ngrams(reference, 2), form)
                yield metric_row(base, 14, form, 2, 'own_original', value)
                value, undefined_pairs = neighbours[form][index]
                yield metric_row(base, 15, form, 2, 'same_run_neighbours', value,
                                 undefined_pairs=undefined_pairs)
            for corpus, corpus_tables in tables.items():
                for k, table in corpus_tables.items():
                    counts = ngrams(text, k)
                    grams = list(counts)
                    values = table.log_frequency(grams)
                    if not grams:
                        yield metric_row(base, 16, 'occurrence_frequency', k, corpus, math.nan,
                                         weight=0)
                    for gram, value in zip(grams, values, strict=True):
                        yield metric_row(base, 16, 'occurrence_frequency', k, corpus, float(value),
                                         weight=counts[gram], gram=json.dumps(gram))
            for corpus, searches in nearest.items():
                for k, search in searches.items():
                    for form in FORMS:
                        best = search[form][role_index * n + index]
                        yield metric_row(base, 17, form, k, corpus, best['score'],
                                         story_index=best['story_index'], story_id=best['story_id'])


def search_identity(identity, group, rows, corpus, k, shard_count, shard_size):
    """Bind resumable shards to generation, exact corpus, normalization and query order."""
    return {'inputs': identity, 'group': list(group), 'queries': config_hash(query_texts(rows)),
            'corpus': corpus, 'k': k, 'shard_count': shard_count, 'shard_size': shard_size,
            'algorithm': 'query_count_postings_v2_empty_policy'}


def shard_path(directory, corpus, k, shard_index):
    """Return a deterministic small artifact path for a corpus/k/partition."""
    return directory / 'shards' / f'{corpus}_k{k}_s{shard_index}.json'


def compute_shards(directory, groups, corpora, identity, shard_index, shard_count, shard_size):
    """Resume unfinished exact searches; publish each group/corpus/k shard atomically."""
    for group, rows in groups.items():
        target = directory / '_'.join(group)
        for corpus in corpora:
            for k in (2, 3):
                inputs = search_identity(identity, group, rows, corpus, k, shard_count, shard_size)
                path = shard_path(target, corpus, k, shard_index)
                with locked(path.with_suffix('.lock')):
                    if checked_artifact(path, inputs) is not None:
                        continue
                    result = nearest_stories(query_texts(rows), corpus_rows(corpus), k=k,
                                             shard_size=shard_size, shard_index=shard_index,
                                             shard_count=shard_count)
                    result['sample_count'] = len(rows)
                    result['excluded_count'] = sum(bool(r.get('exclusion')) for r in rows)
                    result['genuine_empty_generation_count'] = sum(
                        not r.get('exclusion') and not r.get('completion', '').strip() for r in rows)
                    save_artifact(path, inputs, result)


def load_nearest(directory, group, rows, corpora, identity, shard_count, shard_size):
    """Require complete checksum-validated shard coverage and reduce global maxima."""
    results = {}
    for corpus in corpora:
        results[corpus] = {}
        for k in (2, 3):
            inputs = search_identity(identity, group, rows, corpus, k, shard_count, shard_size)
            shards = [checked_artifact(shard_path(directory, corpus, k, index), inputs)
                      for index in range(shard_count)]
            if any(shard is None for shard in shards):
                raise ValueError(f'Missing nearest-story shards: {group}/{corpus}/k{k}')
            results[corpus][k] = reduce_results(shards)
    return results


def load_tables(corpora_identity):
    """Load primary and paper-track frequency tables once; verify current corpus identity."""
    result = {}
    for corpus in ('cleaned_train', 'original_v1_train'):
        result[corpus] = {}
        for k in (2, 3, 4, 5):
            table = NgramTable(get_paths().root / 'eval/ngram' / corpus, k)
            if not identity_matches(table.manifest['identity']['source'], corpora_identity[corpus]):
                raise ValueError('Frequency index source differs from current corpus')
            result[corpus][k] = table
    return result


def accumulate_summary(summary, metric):
    """Accumulate weighted finite and zero-filled means, excluding pre-generation exclusions."""
    summary['row_count'] += 1
    if metric['exclusion']:
        return
    summary['undefined_count'] += metric['undefined']
    weight = metric['weight']
    summary['zero_filled_weight'] += weight
    if not metric['undefined']:
        summary['defined_weight'] += weight
        summary['weighted_sum'] += metric['value'] * weight


def finish_summary(summary):
    """Return JSON-safe finite and zero-filled weighted means with explicit denominators."""
    total = summary.pop('weighted_sum')
    summary['mean'] = total / summary['defined_weight'] if summary['defined_weight'] else None
    summary['mean_zero_filled'] = (total / summary['zero_filled_weight']
                                   if summary['zero_filled_weight'] else None)
    return summary


def metric_identity(identity, group):
    """Bind metric publication to inputs, group and the exact scoring algorithm."""
    return {'identity': identity, 'group': list(group),
            'metrics_version': 'e2_exact_v2_empty_policy'}


def checked_metrics(manifest_path, csv_path, identity):
    """Return whether a metric CSV can be reused; reject identity or checksum drift."""
    if not manifest_path.exists():
        return False
    saved = read_json(manifest_path)
    # Legacy manifests saved inputs only; the old hash also pins group/version.
    previous = saved.get('identity', metric_identity(saved['inputs'], identity['group']))
    if (not identity_matches(previous, identity, saved['fingerprint'])
            or not identity_matches(saved['inputs'], identity['identity'])
            or file_info(csv_path) != saved['file']):
        raise ValueError('Published metric identity/checksum mismatch')
    return True


def publish_metrics(directory, spec, groups, corpora, identity, shard_count, shard_size):
    """Reduce all searches and atomically publish tidy CSVs plus checksum manifests."""
    tables = load_tables(identity['corpora'])
    for group, rows in groups.items():
        target = directory / '_'.join(group)
        with locked(target / '.metrics.lock'):
            nearest = load_nearest(target, group, rows, corpora, identity, shard_count, shard_size)
            csv_path, manifest_path = target / 'metrics.csv', target / 'manifest.json'
            publication = metric_identity(identity, group)
            if checked_metrics(manifest_path, csv_path, publication):
                continue
            counts, undefined = Counter(), Counter()
            summaries = {}
            excluded = sum(bool(row.get('exclusion')) for row in rows)
            empty = sum(not row.get('exclusion') and not row.get('completion', '').strip()
                        for row in rows)
            with atomic_file(csv_path) as stream:
                writer = csv.DictWriter(stream, fieldnames=FIELDS)
                writer.writeheader()
                for metric in score_group(spec, *group, rows, tables, nearest):
                    writer.writerow(metric)
                    key = f"fig{metric['figure']}:{metric['role']}:{metric['form']}:{metric['k']}:{metric['corpus']}"
                    counts[key] += 1
                    undefined[key] += metric['undefined']
                    summary = summaries.setdefault(key, {
                        'sample_count': len(rows), 'excluded_count': excluded,
                        'genuine_empty_generation_count': empty,
                        'eligible_count': len(rows) - excluded, 'row_count': 0,
                        'undefined_count': 0, 'defined_weight': 0,
                        'zero_filled_weight': 0, 'weighted_sum': 0.})
                    accumulate_summary(summary, metric)
            write_json(manifest_path, {'fingerprint': identity_fingerprint(publication),
                       'identity': publication, 'inputs': identity,
                       'file': file_info(csv_path), 'rows_by_metric': dict(counts),
                       'undefined_by_metric': dict(undefined), 'tokenizer': tokenizer_identity(),
                       'summaries': {key: finish_summary(value) for key, value in summaries.items()},
                       'sample_count': len(rows),
                       'excluded': excluded, 'genuine_empty_generation_count': empty,
                       'truncated': sum(bool(row.get('truncated')) for row in rows),
                       'fig16_weighting': 'each unique gram row has occurrence-count weight; no cross-story grams',
                       'fig15_scope': 'one model, one training run, one sample set and decoding only'})


def validate_generation_corpora(saved, current):
    """Reject scoring a generation file against changed cleaned/subset or V1 assets."""
    for identity in current.values():
        if identity['dataset'] != saved['dataset']:
            raise ValueError('Generation/corpus dataset mismatch')
        for filename, info in identity['files'].items():
            name = Path(filename).name
            expected = saved['raw'] if name == 'TinyStories-train.txt' else saved['processed'].get(name)
            if info != expected:
                raise ValueError(f'Generation/corpus source checksum mismatch: {name}')


def main(argv=None):
    """Preview or execute exact per-model shard/reduce stages on Duke CPUs."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('generation_directory', type=Path, help='5a parent run directory')
    parser.add_argument('model_key')
    parser.add_argument('--stage', choices=('compute', 'reduce', 'all'), default='all')
    parser.add_argument('--shard-index', type=int, default=int(os.environ.get('SLURM_ARRAY_TASK_ID', '0')))
    parser.add_argument('--shard-count', type=int, default=int(os.environ.get('SLURM_ARRAY_TASK_COUNT', '1')))
    parser.add_argument('--shard-size', type=int, default=4096)
    parser.add_argument('--run-id', default=f'eval-{datetime.now():%Y%m%d}-overlap')
    parser.add_argument('--git-sha', default=os.environ.get('TS_GIT_SHA', ''))
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args(argv)
    for value in (args.run_id, args.model_key):
        safe_name(value)
    if not 0 <= args.shard_index < args.shard_count or args.shard_size < 1:
        parser.error('Invalid shard index/count/size; arrays must use contiguous 0-based IDs')
    if args.stage == 'all' and args.shard_count != 1:
        parser.error('Array tasks must use --stage compute; follow with --stage reduce')
    if not args.apply:
        print(json.dumps({'status': 'dry_run', 'model': args.model_key,
                          'stage': args.stage, 'shards': args.shard_count}))
        return
    require_duke(args.git_sha)
    spec, groups, generation = load_generations(args.generation_directory / args.model_key)
    if spec['key'] != args.model_key:
        raise ValueError('Generation model identity differs from requested key')
    corpora = model_corpora(spec)
    identities = {corpus: corpus_identity(corpus) for corpus in corpora}
    validate_generation_corpora(generation['corpora'], identities)
    identity = {'generation': generation, 'corpora': identities, 'tokenizer': tokenizer_identity(),
                'commit_sha': args.git_sha, 'shard_count': args.shard_count,
                'shard_size': args.shard_size, 'metrics_version': 'e2_exact_v2_empty_policy'}
    directory = get_paths().runs / args.run_id / args.model_key
    stage = f'compute_s{args.shard_index}' if args.stage == 'compute' else args.stage
    with locked(directory / f'.{stage}.lock'):
        with job_record(directory / stage, args.git_sha, identity):
            if args.stage in ('all', 'compute'):
                compute_shards(directory, groups, corpora, identity, args.shard_index,
                               args.shard_count, args.shard_size)
            if args.stage in ('all', 'reduce'):
                publish_metrics(directory, spec, groups, corpora, identity,
                                args.shard_count, args.shard_size)


if __name__ == '__main__':
    main()
