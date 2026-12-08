"""Duke-only D1: three absent n-gram conventions on retained E2 continuations."""

import argparse
import csv
import json
import math
import os
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean, median

from tinystories.eval.ngram_tables import KS, NgramTable
from tinystories.eval.overlap_io import (
    corpus_identity,
    identity_fingerprint,
    identity_matches,
    job_record,
    locked,
    require_duke,
)
from tinystories.eval.overlap_metrics import load_generations, validate_generation_corpora
from tinystories.eval.text_ngrams import ngrams, tokenizer_identity
from tinystories.io_utils import (
    atomic_file,
    file_info,
    read_json,
    safe_name,
    write_json,
)
from tinystories.paths import get_paths

FIELDS = ['model', 'track', 'decoding', 'role', 'k', 'estimator', 'value', 'n_generations',
          'n_occurrences', 'n_types', 'share_generations_over_half', 'median']
TRACKS = ('train_original_v1', 'val')


def estimate(texts, table):
    """Compute occurrence, pooled-type and mean-story fractions; empty denominators are None."""
    pooled, fractions = Counter(), []
    for text in texts:
        counts = ngrams(text, table.k)
        pooled.update(counts)
        if counts:
            fractions.append(sum(table.frequency(counts) == 0) / len(counts))
    missing = [gram for gram, count in zip(pooled, table.frequency(pooled), strict=True) if count == 0]
    occurrences = sum(pooled.values())
    base = {'n_generations': len(texts), 'n_occurrences': occurrences, 'n_types': len(pooled),
            'share_generations_over_half': None, 'median': None}
    values = [sum(pooled[g] for g in missing) / occurrences if occurrences else None,
              len(missing) / len(pooled) if pooled else None,
              float(mean(fractions)) if fractions else None]
    result = [base | {'estimator': name, 'value': value} for name, value in zip(
        ('occurrence', 'distinct_global', 'distinct_per_story'), values, strict=True)]
    result[-1].update(median=float(median(fractions)) if fractions else None,
                     share_generations_over_half=sum(f > .5 for f in fractions) / len(fractions)
                     if fractions else None)
    return result


def score_groups(model, groups, tables):
    """Score generation and paired original on the two design tracks, excluding masked rows."""
    for (track, decoding), rows in sorted(groups.items()):
        if track not in TRACKS:
            continue
        eligible = [r for r in rows if not r.get('exclusion')]
        for role, field in [('generation', 'completion'), ('original', 'reference')]:
            for k, table in tables.items():
                base = dict(model=model, track=track, decoding=decoding, role=role, k=k)
                yield from (base | r for r in estimate([r[field] for r in eligible], table))


def overlap_sources(directory, groups, required=False):
    """Validate group CSV checksums, requiring every relevant table when explicitly selected."""
    sources = {}
    if directory is None:
        if required:
            raise ValueError('Missing required overlap directory')
        return sources
    for track, decoding in sorted(groups):
        if track not in TRACKS:
            continue
        path = Path(directory) / f'{track}_{decoding}' / 'metrics.csv'
        if not path.exists():
            if required:
                raise ValueError(f'Missing required overlap table: {path}')
            continue
        manifest = path.with_name('manifest.json')
        info = file_info(path)
        if read_json(manifest)['file'] != info:
            raise ValueError(f'P005 overlap checksum mismatch: {path}')
        sources[f'{track}/{decoding}'] = {'path': str(path), 'file': info,
                                         'manifest': file_info(manifest)}
    return sources


def sentinel_masses(path):
    """Stream exact -10 sentinel mass by role/k without loading large P005 CSVs into RAM."""
    totals, absent = Counter(), Counter()
    with Path(path).open() as stream:
        for row in csv.DictReader(stream):
            if (row['figure'] != '16' or row['corpus'] != 'original_v1_train'
                    or row['form'] != 'occurrence_frequency' or row.get('exclusion')
                    or row.get('undefined') == '1'):
                continue
            value, weight = float(row['value']), int(row['weight'])
            if not math.isfinite(value):
                continue
            key = (row['role'], int(row['k']))
            totals[key] += weight
            absent[key] += weight if value == -10 else 0
    return {key: absent[key] / count for key, count in totals.items() if count}


def sentinel_check(rows, sources):
    """Compare occurrence rows to available P005 sentinel masses; return max difference."""
    checks = []
    for group, source in sources.items():
        track, decoding = group.split('/')
        masses = sentinel_masses(source['path'])
        for row in rows:
            key = (row['role'], int(row['k']))
            if (row['track'] == track and row['decoding'] == decoding
                    and row['estimator'] == 'occurrence' and row['value'] not in (None, '')
                    and key in masses):
                checks.append(abs(float(row['value']) - masses[key]))
    maximum = max(checks) if checks else None
    return {'compared': len(checks), 'max_absolute_difference': maximum,
            'exact_equal': maximum == 0 if checks else None}


def publish(directory, model, groups, tables, identity, sources):
    """Publish one atomic CSV+manifest; resume unchanged outputs and reject input/output drift."""
    directory = Path(directory)
    with locked(directory / '.absent.lock'):
        manifest, output = directory / 'manifest.json', directory / 'absent_ngrams.csv'
        if manifest.exists():
            saved = read_json(manifest)
            if not identity_matches(saved.get('inputs'), identity, saved['fingerprint']):
                raise ValueError('Absent n-gram identity changed; choose a fresh run')
            if not output.exists() or saved['file'] != file_info(output):
                raise ValueError('Absent n-gram output checksum mismatch')
            return saved
        rows = list(score_groups(model, groups, tables))
        check = sentinel_check(rows, sources)
        with atomic_file(output) as stream:
            writer = csv.DictWriter(stream, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(rows)
        saved = {'fingerprint': identity_fingerprint(identity), 'inputs': identity,
                 'file': file_info(output),
                 'rows': len(rows), 'sentinel_check': check,
                 'included_source_train_baseline': included_baseline(rows),
                 'source_excluded_train': 'unavailable: tables contain aggregate counts only; '
                 'no story contributions are stored; no approximation was made',
                 'empty_policy': 'Excluded rows omitted in both roles; no k-grams: undefined. '
                 'Story mean, median and share use only nonempty k-gram stories. '
                 'n_generations counts eligible stories; n_types is global pooled types.',
                 'group_counts': {f'{a}/{b}': {'total': len(rs), 'excluded': sum(
                     bool(r.get('exclusion')) for r in rs)} for (a, b), rs in groups.items()
                     if a in TRACKS}}
        write_json(manifest, saved)
        return saved


def included_baseline(rows):
    """Report the included-source zero expectation explicitly, preserving undefined baselines."""
    baseline = [r['value'] for r in rows if r['role'] == 'original'
                and r['track'] == 'train_original_v1']
    values = [v for v in baseline if v is not None]
    return {'defined_estimators': len(values), 'undefined_estimators': len(baseline) - len(values),
            'maximum_absent_fraction': max(values) if values else None,
            'all_defined_zero': all(v == 0 for v in values) if values else None}


def model_directories(list_path, root):
    """Read unique model generation paths from a commentable list relative to TS_ROOT."""
    paths = [Path(line.split('#', 1)[0].strip()) for line in Path(list_path).read_text().splitlines()
             if line.split('#', 1)[0].strip()]
    paths = [p if p.is_absolute() else root / p for p in paths]
    if not paths or len({p.name for p in paths}) != len(paths):
        raise ValueError('Model list must be nonempty with unique model names')
    return paths


def find_overlap(root, model, overlap_root=None):
    """Locate model tables under an explicit root or the legacy cohort; reject ambiguity."""
    cohort = 'released' if model.startswith('released_') else 'ours'
    parent = (Path(root) / overlap_root if overlap_root is not None else
              Path(root) / 'runs' / f'eval-20261109-overlap-{cohort}')
    candidates = [p for p in (parent / model, parent / 'outputs' / model) if p.is_dir()]
    if len(candidates) > 1:
        raise ValueError(f'Ambiguous overlap directories: {candidates}')
    if not candidates and overlap_root is not None:
        raise ValueError(f'Missing required overlap directory: {parent / model}')
    return candidates[0] if candidates else None


def majority_summary(rows):
    """Return >.5 counts for released checkpoints per track/decoding/k/convention."""
    groups = defaultdict(list)
    for row in rows:
        if row['model'].startswith('released_') and row['role'] == 'generation' and row['k'] in (4, 5):
            groups[(row['track'], row['decoding'], row['k'], row['estimator'])].append(row)
    return [{'track': t, 'decoding': d, 'k': k, 'estimator': e, 'primary': d == 'greedy',
             'models': len(rs), 'defined': sum(r['value'] is not None for r in rs),
             'over_half': sum(r['value'] is not None and r['value'] > .5 for r in rs)}
            for (t, d, k, e), rs in sorted(groups.items())]


def run_models(args):
    """Validate Duke inputs once, then resume model outputs and publish run-level decisions."""
    paths = get_paths()
    directories = model_directories(args.models_file, paths.root)
    corpus = corpus_identity('original_v1_train')
    tables = {k: NgramTable(paths.root / 'eval/ngram/original_v1_train', k) for k in KS}
    if any(not identity_matches(t.manifest['identity']['source'], corpus) for t in tables.values()):
        raise ValueError('Table source identity differs from original V1 corpus')
    base = {'code_sha': args.git_sha, 'tokenizer': tokenizer_identity(), 'corpus': corpus,
            'models_file': file_info(args.models_file), 'models': [str(p) for p in directories],
            'tables': {str(k): t.manifest for k, t in tables.items()}, 'algorithm': 'absent_v1'}
    if args.overlap_root is not None:
        base['overlap_root'] = str(paths.root / args.overlap_root)
    out = paths.runs / args.run_id
    all_rows, checks = [], []
    with job_record(out, args.git_sha, base):
        for directory in directories:
            model = safe_name(directory.name)
            spec, groups, generation = load_generations(directory)
            if spec['key'] != model:
                raise ValueError('Model directory and generation identity differ')
            validate_generation_corpora(generation['corpora'], {'original_v1_train': corpus})
            sources = overlap_sources(find_overlap(paths.root, model, args.overlap_root), groups,
                                      required=args.overlap_root is not None)
            identity = base | {'generation_directory': str(directory), 'generation': generation,
                               'overlap': sources}
            target = out / 'outputs' / model
            saved = publish(target, model, groups, tables, identity, sources)
            print(json.dumps({'model': model, **saved['sentinel_check']}), flush=True)
            checks.append(saved['sentinel_check'])
            with (target / 'absent_ngrams.csv').open() as stream:
                all_rows.extend(dict(r, k=int(r['k']), value=float(r['value']) if r['value'] else None)
                                for r in csv.DictReader(stream))
        decisions = majority_summary(all_rows)
        write_json(out / 'majority_summary.json', {'rows': decisions, 'rule': 'strictly > 0.5',
                   'interpretation': interpretation(decisions), 'sentinel_checks': checks})


def interpretation(rows):
    """Apply the fixed rule by track/k using greedy released-model results only."""
    result = []
    for track in TRACKS:
        for k in (4, 5):
            subset = [r for r in rows if r['track'] == track and r['k'] == k and r['primary']]
            complete = len(subset) == 3 and all(r['models'] == r['defined'] == 7 for r in subset)
            conventions = [r['estimator'] for r in subset if r['over_half']]
            result.append({'track': track, 'k': k, 'majority_conventions': conventions,
                           'status': 'incomplete' if not complete else 'convention-dependent'
                           if conventions else 'non-replication under all three conventions'})
    return result


def main(argv=None):
    """Preview model-list execution; --apply requires the shared Duke allocation guard."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--models-file', type=Path, required=True)
    parser.add_argument('--run-id', required=True)
    parser.add_argument('--overlap-root', type=Path,
                        help='overlap cohort directory, absolute or relative to TS_ROOT; '
                             'requires matching tables instead of searching the legacy cohort')
    parser.add_argument('--git-sha', default=os.environ.get('TS_GIT_SHA', ''))
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args(argv)
    safe_name(args.run_id)
    if not args.apply:
        preview = {'status': 'dry_run', 'models_file': str(args.models_file)}
        if args.overlap_root is not None:
            preview['overlap_root'] = str(args.overlap_root)
        print(json.dumps(preview))
        return
    require_duke(args.git_sha)
    run_models(args)


if __name__ == '__main__':
    main()
