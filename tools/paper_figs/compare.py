"""Read-only D2 scoring/output comparison; --apply writes only the requested output directory."""

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path
from statistics import mean

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from tools.paper_figs.common import LABELS, REFS, ROOT, judge, paired_statistics, write_csv  # noqa: E402
from tools.paper_figs.scored_pool import paired_label, scored_pool  # noqa: E402

from tinystories.eval.decoding import decoding_parameters  # noqa: E402
from tinystories.io_utils import atomic_file, config_hash, file_info, read_json, write_json  # noqa: E402


def agreement_tables(pool, resamples=1000, seed=661):
    """Compare paper to final and each judge with linked prompt-cluster bootstrap intervals."""
    agreements, confusion = [], []
    categories = sorted({i['category'] for i in pool['items']})
    for rater, verdicts in pool['raters'].items():
        for category in ['overall', *categories]:
            items = [i for i in pool['items'] if category == 'overall' or i['category'] == category]
            valid = [i for i in items if pool['key'][i['item_id']]['paper_label'] in LABELS
                     and paired_label(verdicts[i['item_id']]) is not None]
            first = [pool['key'][i['item_id']]['paper_label'] for i in valid]
            second = [paired_label(verdicts[i['item_id']]) for i in valid]
            prompts = [pool['key'][i['item_id']]['prompt_id'] for i in valid]
            stats = paired_statistics(first, second, prompts, LABELS, resamples, seed)
            interval = stats['ci95']['weighted_kappa']
            agreements.append({'rater': rater, 'category': category, 'count': len(valid),
                               'weighted_kappa': stats['weighted_kappa'], 'ci_lower': interval['lower'],
                               'ci_upper': interval['upper'], 'defined_resamples': interval['defined_resamples'],
                               'agreement': stats['raw_agreement'], 'prompt_clusters': len(set(prompts)),
                               'unmapped_paper': sum(pool['key'][i['item_id']]['paper_label'] not in LABELS
                                                     for i in items),
                               'refused': sum(paired_label(verdicts[i['item_id']]) is None for i in items)})
            for a, paper in enumerate(LABELS):
                for b, ours in enumerate(LABELS):
                    confusion.append({'rater': rater, 'category': category, 'paper_label': paper,
                                      'our_label': ours, 'count': stats['matrix'][a][b]})
    return agreements, confusion


def column_counts(pool):
    """Count paper/our successes on identical printed text with explicit refusal denominators."""
    groups = defaultdict(list)
    for row in pool['rows']:
        private = pool['key'][row['item_id']]
        for figure in (private['figure'], 'all'):
            groups[(figure, private['column_header'])].append((private['paper_label'], paired_label(row)))
    return [{'figure': figure, 'column': column, 'cells': len(pairs),
             'paper_defined': sum(a in LABELS for a, _ in pairs),
             'ours_defined': sum(b in LABELS for _, b in pairs),
             'paper_success': sum(a == 'success' for a, _ in pairs),
             'our_success_on_printed': sum(b == 'success' for _, b in pairs),
             'paired': sum(a in LABELS and b in LABELS for a, b in pairs),
             'paper_success_paired': sum(a == 'success' and b in LABELS for a, b in pairs),
             'our_success_paired': sum(b == 'success' and a in LABELS for a, b in pairs)}
            for (figure, column), pairs in sorted(groups.items(), key=lambda x: (str(x[0][0]), x[0][1]))]


def column_mapping(path):
    """Read only explicit header-to-registry correspondences; unknown or null entries stay unmapped."""
    entries = yaml.safe_load(Path(path).read_text())['columns']
    result = {r['header']: r for r in entries}
    if len(result) != len(entries):
        raise ValueError('Duplicate paper column mappings')
    return result


def own_generations(root, mappings, own):
    """Validate mapped 64-token greedy E1 inputs and join to their complete dual final labels."""
    labels = {}
    for row in own['rows']:
        identity = (row['model_key'], row['prompt_id'])
        if identity in labels:
            raise ValueError('Duplicate own model/prompt labels')
        labels[identity] = row
    result, provenance = {}, {}
    for model in sorted({e['model'] for e in mappings.values() if e.get('model')}):
        path = Path(root) / model / 'e1.jsonl'
        rows, source = judge.generation_input(path, 'e1')
        metadata = read_json(path.parent / 'manifest.json')
        if metadata['inputs']['decoding']['e1'] != decoding_parameters('e1'):
            raise ValueError('Own E1 comparison requires frozen greedy 64-token decoding')
        provenance[str(path)] = {'file': file_info(path), 'source': source}
        for row in rows:
            identity = (model, row['prompt_id'])
            if row.get('exclusion'):
                result[identity] = row | {'label': None, 'comparison_status': 'generation_excluded'}
                continue
            label = labels.get(identity)
            if (label is None or label['completion'] != row['completion']
                    or label['source_item_id'] != row['item_id']):
                raise ValueError(f'Own label/generation mismatch: {identity}')
            result[identity] = row | {'label': paired_label(label), 'comparison_status': 'compared'}
    return result, provenance


def text_comparison(printed, generated):
    """Compare exact whitespace-token sequences and LCP without case or punctuation folding."""
    left, right = printed.split(), generated.split()
    prefix = 0
    for a, b in zip(left, right):
        if a != b:
            break
        prefix += 1
    return {'exact_match': left == right, 'exact_match_raw': printed == generated,
            'lcp_tokens': prefix, 'printed_tokens': len(left), 'generated_tokens': len(right),
            'printed_matches_prefix': bool(left) and prefix == len(left)}


def output_comparisons(pool, mappings, generations):
    """Keep paper/printed-judge/own labels side by side; retain unknown columns and refusal gaps."""
    result = []
    for item in pool['items']:
        uid = item['item_id']
        private, verdict = pool['key'][uid], pool['raters']['final'][uid]
        mapping = mappings.get(private['column_header'], {})
        base = {'item_id': uid, 'figure': private['figure'], 'column': private['column_header'],
                'prompt_id': private['prompt_id'], 'model': mapping.get('model'),
                'naming_mismatch': mapping.get('mismatch'), 'mapping_note': mapping.get('note', 'unmapped'),
                'paper_label': private['paper_label'], 'our_label_printed': paired_label(verdict),
                'printed_text': item['completion'], 'printed_tokens': len(item['completion'].split())}
        model = mapping.get('model')
        if not model:
            result.append(base | {'comparison_status': 'unmapped_column'})
            continue
        own = generations.get((model, private['prompt_id']))
        if own is None:
            raise ValueError(f'Missing own generation for {model}/{private["prompt_id"]}')
        if own['comparison_status'] != 'compared':
            result.append(base | {'comparison_status': own['comparison_status']})
            continue
        text = text_comparison(item['completion'], own['completion'])
        score_diff = (private['paper_label'] != paired_label(verdict)) if (
            private['paper_label'] in LABELS and paired_label(verdict) in LABELS) else None
        result.append(base | text | {'comparison_status': 'compared', 'our_label_own': own['label'],
                                    'own_text': own['completion'], 'own_model_tokens': own.get('generated_tokens'),
                                    'output_difference': not text['exact_match'],
                                    'scoring_disagreement': score_diff,
                                    'both_differ': not text['exact_match'] and score_diff is True})
    return result


def length_summary(rows):
    """Return matched-pair mean whitespace lengths by column and overall, preserving selection."""
    groups = defaultdict(list)
    for row in rows:
        if row['comparison_status'] == 'compared':
            groups['overall'].append(row)
            groups[row['column']].append(row)
    return [{'column': column, 'pairs': len(rs),
             'mean_printed_tokens': mean(r['printed_tokens'] for r in rs),
             'mean_generated_tokens': mean(r['generated_tokens'] for r in rs),
             'mean_length_difference': mean(r['generated_tokens'] - r['printed_tokens'] for r in rs)}
            for column, rs in sorted(groups.items())]


def narrative(rows, agreements, lengths):
    """Render descriptive evidence and attribution counts without presuming a diagnostic result."""
    paired = [r for r in rows if r['comparison_status'] == 'compared']
    lines = ['# P009 printed-text scoring and output alignment', '',
             'Exploratory/descriptive. Paper labels are the authors’ single-rater colour labels; '
             'agreement is rubric/judge alignment, not independent human validation.', '',
             '| Rater | Category | Paired n | Linear weighted κ | Prompt-cluster 95% CI |',
             '|---|---|---:|---:|---|']
    for row in agreements:
        lines.append(f"| {row['rater']} | {row['category']} | {row['count']} | "
                     f"{row['weighted_kappa']} | [{row['ci_lower']}, {row['ci_upper']}] |")
    lines += ['', 'Bootstrap: prompt_id clusters preserve all linked columns; 1000 draws, seed 661. '
              'Undefined κ draws are omitted, with counts in agreement.csv.', '',
              f"Matched checkpoint pairs: {len(paired)}; equal whitespace-token outputs: "
              f"{sum(r['exact_match'] for r in paired)}; differing outputs: "
              f"{sum(r['output_difference'] for r in paired)}; printed span matches prefix: "
              f"{sum(r['printed_matches_prefix'] for r in paired)}.",
              f"Scoring disagreement on printed text: {sum(r['scoring_disagreement'] is True for r in paired)}; "
              f"both output and scoring differ: {sum(r['both_differ'] for r in paired)}; "
              f"same output but scoring differs: {sum(r['exact_match'] and r['scoring_disagreement'] is True for r in paired)}.",
              f"Unmapped columns: {sum(r['comparison_status'] == 'unmapped_column' for r in rows)} cells; "
              f"other unavailable output comparisons: {sum(r['comparison_status'] not in ('compared', 'unmapped_column') for r in rows)}.", '',
              'Differing continuations are evidence of output/decoding/checkpoint differences. '
              'Disagreement on the same printed text is evidence of scoring differences. Both can hold. '
              'No causal separation of checkpoint and decoding is possible here.', '',
              'Exact match and LCP use whitespace tokens with case/punctuation retained; raw-string '
              'equality is also exported. Readable PDF text repairs layout hyphenation. The full E1 '
              'continuation has a 64 model-token cap (may stop at EOS); lengths below use whitespace '
              'tokens consistently. Span lengths describe scoring exposure, not a controlled rescore '
              'of truncated own outputs.', '', '| Column | Pairs | Mean printed tokens | Mean full-generation tokens |',
              '|---|---:|---:|---:|']
    lines.extend(f"| {r['column']} | {r['pairs']} | {r['mean_printed_tokens']:.3f} | "
                 f"{r['mean_generated_tokens']:.3f} |" for r in lengths)
    mismatches = sorted({(r['column'], r['mapping_note']) for r in rows if r.get('naming_mismatch')})
    lines += ['', 'Column correspondences are explicit in paper_fig_columns_v1.yaml; naming flags:']
    lines.extend(f'- {column}: {note}' for column, note in mismatches)
    return '\n'.join(lines) + '\n'


def compare(directory, own_directory, generations_root, mapping_path, out):
    """Validate both pools, write outputs (a)–(d) and bind all inputs to a resumable manifest."""
    pool, own = scored_pool(directory), scored_pool(own_directory)
    mappings = column_mapping(mapping_path)
    used = {k: v for k, v in mappings.items() if k in {p['column_header'] for p in pool['key'].values()}}
    generations, gen_provenance = own_generations(generations_root, used, own)
    agreements, confusion = agreement_tables(pool)
    counts = column_counts(pool)
    comparisons = output_comparisons(pool, mappings, generations)
    lengths = length_summary(comparisons)
    identity = {'paper_pool': pool['provenance'], 'own_pool': own['provenance'],
                'generations': gen_provenance, 'mapping': file_info(mapping_path),
                'algorithm': 'paper_compare_v1', 'bootstrap': {'seed': 661, 'resamples': 1000}}
    out = Path(out)
    if (out / 'manifest.json').exists():
        saved = read_json(out / 'manifest.json')
        if saved['fingerprint'] != config_hash(identity):
            raise ValueError('Comparison identity changed; choose a fresh output directory')
        if any(file_info(out / name) != info for name, info in saved['outputs'].items()):
            raise ValueError('Comparison output checksum mismatch')
        return saved
    outputs = {}
    for name, rows, fields in output_tables(agreements, confusion, counts, comparisons, lengths):
        write_csv(out / name, rows, fields)
        outputs[name] = file_info(out / name)
    with atomic_file(out / 'summary.md') as stream:
        stream.write(narrative(comparisons, agreements, lengths))
    outputs['summary.md'] = file_info(out / 'summary.md')
    saved = {'inputs': identity, 'fingerprint': config_hash(identity), 'outputs': outputs,
             'runtime_segments': pool['report'].get('runtime_segments'), 'status': 'complete'}
    write_json(out / 'manifest.json', saved)
    return saved


def output_tables(agreements, confusion, counts, comparisons, lengths):
    """Return stable schemas even for empty paired output sets."""
    return [('agreement.csv', agreements, ['rater', 'category', 'count', 'weighted_kappa',
             'ci_lower', 'ci_upper', 'defined_resamples', 'agreement', 'prompt_clusters', 'unmapped_paper', 'refused']),
            ('confusion.csv', confusion, ['rater', 'category', 'paper_label', 'our_label', 'count']),
            ('column_success.csv', counts, ['figure', 'column', 'cells', 'paper_defined', 'ours_defined',
             'paper_success', 'our_success_on_printed', 'paired', 'paper_success_paired', 'our_success_paired']),
            ('output_matches.csv', comparisons, ['item_id', 'figure', 'column', 'prompt_id', 'model',
             'naming_mismatch', 'mapping_note', 'comparison_status', 'paper_label', 'our_label_printed',
             'our_label_own', 'exact_match', 'exact_match_raw', 'lcp_tokens', 'printed_matches_prefix',
             'printed_tokens', 'generated_tokens', 'own_model_tokens', 'output_difference',
             'scoring_disagreement', 'both_differ', 'printed_text', 'own_text']),
            ('span_lengths.csv', lengths, ['column', 'pairs', 'mean_printed_tokens',
             'mean_generated_tokens', 'mean_length_difference'])]


def main(argv=None):
    """Preview by default; --apply reads existing judge files and writes comparison artifacts only."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--directory', type=Path, required=True, help='Judged paper pool')
    parser.add_argument('--own-directory', type=Path, default=ROOT / 'runs/eval-20261109-judge_e1_released')
    parser.add_argument('--generations-root', type=Path, default=ROOT / 'runs/eval-20261109-generate-v2/outputs')
    parser.add_argument('--mapping', type=Path, default=REFS / 'paper_fig_columns_v1.yaml')
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args(argv)
    if not args.apply:
        print(json.dumps({'status': 'dry_run', 'out': str(args.out)}))
        return
    saved = compare(args.directory, args.own_directory, args.generations_root, args.mapping, args.out)
    print(json.dumps({'status': saved['status'], 'outputs': list(saved['outputs'])}))


if __name__ == '__main__':
    main()
