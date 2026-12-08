"""Compare paper, printed, matched-length and full E1 labels without running judges."""

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from tools.paper_figs.build_truncated_pool import truncate_text  # noqa: E402
from tools.paper_figs.common import LABELS, ROOT, write_csv  # noqa: E402
from tools.paper_figs.scored_pool import paired_label, scored_pool  # noqa: E402

from tinystories.io_utils import atomic_file, config_hash, file_info, read_json, write_json  # noqa: E402

LABEL_FIELDS = ('a_paper_printed', 'b_ours_printed', 'c_ours_truncated', 'd_ours_full')


def index_rows(pool, fields):
    """Index validated final rows by private fields; reject duplicate comparison identities."""
    result = {}
    public = {i['item_id']: i for i in pool['items']}
    for row in pool['rows']:
        private = pool['key'][row['item_id']]
        identity = tuple(private[f] for f in fields)
        if identity in result:
            raise ValueError(f'Duplicate comparison identity: {identity}')
        result[identity] = row | public[row['item_id']]
    return result


def validate_match(item, private, printed, full):
    """Require literal prefix, common prompts and recorded whitespace counts for one matched item."""
    if any(item[k] != other[k] for other in (printed, full) for k in ('prompt', 'category', 'rubric')):
        raise ValueError('Matched pools differ in prompt/category/rubric')
    printed_count, own_count = len(printed['completion'].split()), len(full['completion'].split())
    expected = {'printed_tokens': printed_count, 'own_tokens': own_count,
                'truncated_tokens': min(printed_count, own_count),
                'shorter_than_printed': own_count < printed_count}
    if any(private.get(k) != v for k, v in expected.items()):
        raise ValueError('Matched pool token counts/shorter flag mismatch')
    if (item['completion'] != truncate_text(full['completion'], printed_count)
            or private['own_source_item_id'] != full['source_item_id']):
        raise ValueError('Matched text/source differs from full own generation')


def matched_rows(truncated, paper, own):
    """Join all three scored pools by private cell/model/prompt, never by blind item IDs."""
    printed_rows = index_rows(paper, ('source_item_id',))
    full_rows = index_rows(own, ('model_key', 'prompt_id'))
    truncated_rows = index_rows(truncated, ('paper_cell_id',))
    if {p['paper_cell_id'] for p in truncated['key'].values()} != {i[0] for i in printed_rows}:
        raise ValueError('Truncated and printed cell coverage differs')
    rows = []
    for item in truncated_rows.values():
        private = truncated['key'][item['item_id']]
        printed = printed_rows[(private['paper_cell_id'],)]
        full = full_rows.get((private['model_key'], private['prompt_id']))
        if full is None:
            raise ValueError('Missing full own model/prompt label')
        original = paper['key'][printed['item_id']]
        if any(private[k] != original[k] for k in ('figure', 'column_header', 'column_index',
                                                  'paper_label', 'prompt_id')):
            raise ValueError('Truncated private paper provenance differs')
        validate_match(item, private, printed, full)
        rows.append({'item_id': item['item_id'], 'paper_item_id': printed['item_id'],
                     'full_item_id': full['item_id'], 'cell_id': private['paper_cell_id'],
                     'figure': private['figure'], 'column': private['column_header'],
                     'model': private['model_key'], 'prompt_id': private['prompt_id'],
                     **{k: private[k] for k in ('printed_tokens', 'own_tokens', 'truncated_tokens',
                                                'shorter_than_printed', 'naming_mismatch', 'mapping_note')},
                     'a_paper_printed': original['paper_label'] if original['paper_label'] in LABELS else None,
                     'b_ours_printed': paired_label(printed), 'c_ours_truncated': paired_label(item),
                     'd_ours_full': paired_label(full), 'full_status': full.get('status', 'scored'),
                     'truncated_status': item.get('status', 'scored')})
    return rows


def success_counts(rows):
    """Return a–d successes/defined counts by figure/column and pooled margins, without imputation."""
    groups = defaultdict(list)
    for row in rows:
        for figure in (row['figure'], 'all'):
            for column in (row['column'], 'overall'):
                groups[(figure, column)].append(row)
    result = []
    for (figure, column), values in sorted(groups.items(), key=lambda v: (str(v[0][0]), v[0][1])):
        counts = {'figure': figure, 'column': column, 'items': len(values),
                  'shorter_than_printed': sum(r['shorter_than_printed'] for r in values)}
        for field in LABEL_FIELDS:
            valid = [r[field] for r in values if r[field] in LABELS]
            counts.update({field + '_success': valid.count('success'), field + '_defined': len(valid),
                           field + '_unavailable': len(values) - len(valid),
                           field + '_rate': valid.count('success') / len(valid) if valid else None})
        for name, first, second in [('c_minus_d', 'c_ours_truncated', 'd_ours_full'),
                                    ('b_minus_c', 'b_ours_printed', 'c_ours_truncated')]:
            paired = [r for r in values if r[first] in LABELS and r[second] in LABELS]
            delta = sum((r[first] == 'success') - (r[second] == 'success') for r in paired)
            counts.update({name + '_paired': len(paired), name + '_success': delta,
                           name + '_rate': delta / len(paired) if paired else None})
        result.append(counts)
    return result


def narrative(counts):
    """Render descriptive counts and the binding interpretation, including truncation/refusal limits."""
    lines = ['# P010 matched-length rescoring', '',
             'Descriptive only; no test statistics. a = paper label on printed text; b = our label '
             'on printed text; c = our label on truncated own greedy text; d = our label on full '
             '64-model-token-cap own greedy text (possibly EOS-shortened). Counts are success/defined.', '',
             '| Figure | Column | a | b | c | d | Shorter than printed |',
             '|---|---|---|---|---|---|---:|']
    for row in counts:
        scores = [f"{row[f + '_success']}/{row[f + '_defined']}" for f in LABEL_FIELDS]
        lines.append(f"| {row['figure']} | {row['column']} | " + ' | '.join(scores)
                     + f" | {row['shorter_than_printed']} |")
    lines += ['', '(c) − (d) is the span-length effect within our pipeline; (b) − (c) is the '
              'remaining difference attributable to different text. CSV deltas use only jointly '
              'defined labels and give that denominator; refusals/unmapped labels are unavailable, '
              'never failures. Transitions retain every item, including unavailable labels.', '',
              'Whitespace-token lengths are matched by a literal prefix; no other text edits. '
              'Shorter own answers are kept whole and flagged. Truncation can cut mid-sentence; '
              'an answer which has not yet stated the required fact is scored as written using '
              'the same frozen rubric/calibration. Paper labels are single-rater alignment '
              'evidence, not independent validation on own generations. Naming mismatches remain '
              'in transitions.csv. This comparison does not identify the cause of different text.']
    return '\n'.join(lines) + '\n'


def compare(directory, paper_directory, own_directory, out):
    """Validate three dual pools and publish hash-bound CSV/Markdown artifacts; resume immutably."""
    truncated, paper, own = [scored_pool(p) for p in (directory, paper_directory, own_directory)]
    if 'truncated_inputs' not in read_json(Path(directory) / 'prepare_manifest.json'):
        raise ValueError('Expected a P010 matched-length pool')
    rows = matched_rows(truncated, paper, own)
    counts = success_counts(rows)
    identity = {'algorithm': 'matched_length_4way_v1', 'truncated': truncated['provenance'],
                'paper': paper['provenance'], 'own': own['provenance']}
    out = Path(out)
    manifest = out / 'manifest.json'
    if manifest.exists():
        saved = read_json(manifest)
        if saved['fingerprint'] != config_hash(identity):
            raise ValueError('Comparison identity changed; choose a fresh output directory')
        if any(file_info(out / n) != info for n, info in saved['outputs'].items()):
            raise ValueError('Comparison output checksum mismatch')
        return saved
    if out.exists() and any(out.iterdir()):
        raise ValueError('Nonempty unregistered output directory')
    write_csv(out / 'column_success_4way.csv', counts, list(counts[0]))
    write_csv(out / 'transitions.csv', rows, list(rows[0]))
    with atomic_file(out / 'summary.md') as stream:
        stream.write(narrative(counts))
    outputs = {n: file_info(out / n) for n in ('column_success_4way.csv', 'transitions.csv', 'summary.md')}
    saved = {'inputs': identity, 'fingerprint': config_hash(identity), 'outputs': outputs,
             'status': 'complete', 'runtime_segments': truncated['report'].get('runtime_segments')}
    write_json(manifest, saved)
    return saved


def main(argv=None):
    """Preview CLI output path; --apply compares saved verdicts only, never launches judges."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--directory', type=Path, required=True)
    parser.add_argument('--paper-directory', type=Path, default=ROOT / 'runs/eval-20261110-paper_fig9_11')
    parser.add_argument('--own-directory', type=Path, default=ROOT / 'runs/eval-20261109-judge_e1_released')
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args(argv)
    if not args.apply:
        print(json.dumps({'status': 'dry_run', 'out': str(args.out)}))
        return
    saved = compare(args.directory, args.paper_directory, args.own_directory, args.out)
    print(json.dumps({'status': saved['status'], 'outputs': list(saved['outputs'])}))


if __name__ == '__main__':
    main()
