"""Duke-only aggregation of staged P012 dual judging, matched sessions and overlap."""

import argparse
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
for directory in (ROOT, ROOT / 'code/main'):
    if str(directory) not in sys.path:
        sys.path.insert(0, str(directory))

from tools.aggregate.cohort_inputs import RULE, TrackedInputs, staged_registry  # noqa: E402
from tools.aggregate.cohort_judges import (  # noqa: E402
    DESIGN,
    assert_published,
    c9_summary,
    contrast_tables,
    e1_summary,
    load_pool,
    reliability_rows,
    run_rows,
)
from tools.aggregate.cohort_overlap import collect_overlap  # noqa: E402
from tools.aggregate.cohort_regrade import (  # noqa: E402
    c9_comparison,
    e1_comparison,
    match_reference,
    transitions,
)
from tools.aggregate.io import model_identities, safe_output, write_csv  # noqa: E402

from tinystories.eval.overlap_io import require_duke  # noqa: E402
from tinystories.io_utils import atomic_file, write_json  # noqa: E402
from tinystories.paths import DEFAULT_ROOT, get_paths  # noqa: E402


def published_judges(inputs, pools):
    """Assert all published reference estimate and denominator fields before any output writes."""
    common = ('value', 'scored_count', 'item_count', 'refused_count', 'prompt_count',
              'truncation_rate', 'repetition_rate', 'one_judge_refused_count',
              'both_judges_refused_count', 'adjudicator_refused_count')
    for task, filename in (('e1', 'e1_success_grid'), ('c9', 'c9_dimension_means')):
        stored = inputs.read(f'key-results/p005_reproduction/{filename}.csv', 'csv')
        fields = (*common, 'successes') if task == 'e1' else common
        assert_published(run_rows(pools[task, 1], True), stored, fields)


def judge_tables(inputs, spec, design=DESIGN):
    """Load four strict dual pools; return cohort and matched-session tables with published checks."""
    pools = {(task, session): load_pool(inputs, spec, task, session, design)
             for task in ('e1', 'c9') for session in (1, 2)}
    for role in ('primary', 'secondary', 'adjudicator'):
        versions = {s['cli_version'] for task in ('e1', 'c9')
                    for s in pools[task, 2]['versions'][role] if s['item_count']}
        if len(versions) > 1:
            raise ValueError(f'Second grading session pools have different client versions: {role}')
    published_judges(inputs, pools)
    e1, c9 = [run_rows(pools[task, 2]) for task in ('e1', 'c9')]
    e1_means, c9_means = e1_summary(e1, design), c9_summary(c9)
    counts = {'e1': 5 * sum(design['e1'].values()),
              'c9': 5 * design['c9']['prompts'] * design['c9']['draws']}
    pairs = {task: match_reference(pools[task, 1], pools[task, 2], counts[task]) for task in counts}
    tables = {'cohort_e1_per_run': e1, 'cohort_e1_summary': e1_means,
        'cohort_c9_per_run': c9, 'cohort_c9_summary': c9_means,
        'cohort_contrasts': contrast_tables(e1_means, c9_means),
        'cohort_reliability': [r for task in counts for r in reliability_rows(pools[task, 2])],
        'regrade_e1_transitions': transitions(pools['e1', 1], pools['e1', 2], pairs['e1']),
        'regrade_e1_summary': e1_comparison(pools['e1', 1], pools['e1', 2], pairs['e1'], design),
        'regrade_c9_summary': c9_comparison(pools['c9', 1], pools['c9', 2], pairs['c9'])}
    versions = {f'{task}_session_{session}': pool['versions'] for (task, session), pool in pools.items()}
    return tables, counts, versions


def markdown_table(rows, fields):
    """Render selected fields as escaped Markdown cells, retaining undefined values."""
    lines = ['| ' + ' | '.join(fields) + ' |',
             '| ' + ' | '.join('---' for _ in fields) + ' |']
    for row in rows:
        values = []
        for key in fields:
            value = row.get(key)
            text = 'undefined' if value is None else f'{value:.8g}' if isinstance(value, float) else str(value)
            values.append(text.replace('|', '\\|').replace('\n', ' '))
        lines.append('| ' + ' | '.join(values) + ' |')
    return lines


def table_text(name, rows):
    """Render every CSV field in bounded-width Markdown tables, linking the full CSV."""
    fields = list(dict.fromkeys(k for row in rows for k in row))
    lines = [f'## {name}', '', f'Full table: [{name}.csv]({name}.csv).', '']
    if name == 'regrade_e1_summary':
        sessions = [r['session'] for r in rows]
        transposed = [{'field': field, **{r['session']: r.get(field) for r in rows}}
                      for field in fields if field != 'session']
        return lines + markdown_table(transposed, ['field', *sessions])
    identifiers = [f for f in ('model', 'configuration', 'panel', 'category', 'metric',
                               'stage', 'dimension', 'track', 'decoding', 'role', 'k', 'estimator')
                   if f in fields]
    details = [f for f in fields if f not in identifiers]
    for offset in range(0, len(details), 6):
        lines += markdown_table(rows, identifiers + details[offset:offset + 6]) + ['']
    return lines


def summary_text(summary):
    """Render all numerical tables and neutral matched-reference session statements."""
    counts = summary['reference_matched_counts']
    lines = ['# P012 judged cohort', '', '> ' + RULE, '',
        'Estimator: Dual-judge primary. Contrasts are descriptive, within-cohort only, '
        'not registered as a decision.', '',
        f'Reference completions matched byte-for-byte: E1 {counts["e1"]}; C9 {counts["c9"]}.',
        'The same reference text was graded in the first grading session and the second grading session.',
        'The comparison records labels and scores; it does not attribute a cause.',
        'C9 session comparisons use jointly scored matched items; per-session five-seed means '
        'retain the published replicate-to-prompt-to-run estimator.',
        'Overlap train in Table 2 is train_original_v1; train_cleaned is reported separately.',
        'Published reference checks: passed for E1, C9, overlap and absent n-grams.', '']
    for row in summary['tables']['regrade_e1_summary']:
        lines.append(f'{row["session"].capitalize()}: resolved reference successes '
            f'paper {row["resolved_paper_successes"]}, new {row["resolved_new_successes"]}; '
            f'adjudicated items {row["adjudicated_count"]}.')
    lines.append('')
    for name, rows in summary['tables'].items():
        lines.extend(table_text(name, rows) + [''])
    return '\n'.join(lines) + '\n'


def publish(out, summary, inputs):
    """Write only requested CSV/JSON/Markdown artifacts; publish the input manifest last."""
    inputs.verify_unchanged()
    out.mkdir(parents=True, exist_ok=True)
    for name, rows in summary['tables'].items():
        with atomic_file(out / f'{name}.csv') as stream:
            write_csv(stream.name, rows)
    write_json(out / 'cohort_summary.json', summary)
    with atomic_file(out / 'cohort_summary.md') as stream:
        stream.write(summary_text(summary))
    write_json(out / 'cohort_manifest.json', {'schema_version': 1, 'commit_sha': summary['commit_sha'],
        'status': 'complete', 'inputs': sorted(inputs.records.values(), key=lambda r: r['path']),
        'outputs': [f'{name}.csv' for name in summary['tables']] +
        ['cohort_summary.json', 'cohort_summary.md', 'cohort_manifest.json']})


def build(input_root, out, commit_sha, *, old_overlap_root=None,
          new_overlap_root='runs/eval-20261116-overlap-p012', old_absent_root=None,
          new_absent_root='runs/eval-20261116-absent-p012', design=DESIGN):
    """Aggregate staged artifacts with synthetic-testable helpers; write after all guards pass."""
    inputs = TrackedInputs(input_root)
    spec, identities = staged_registry(inputs)
    with model_identities(identities):
        tables, matched, versions = judge_tables(inputs, spec, design)
        tables.update(collect_overlap(inputs, spec, old_overlap_root, new_overlap_root,
                                      old_absent_root, new_absent_root))
    summary = {'schema_version': 1, 'commit_sha': commit_sha, 'status': 'complete',
        'estimator': 'Dual-judge primary', 'within_cohort_rule': RULE,
        'reference_matched_counts': matched, 'client_versions': versions,
        'published_reference_checks': dict.fromkeys(('e1', 'c9', 'overlap', 'absent_ngrams'), 'passed'),
        'tables': tables}
    publish(Path(out), summary, inputs)
    return summary


def main(argv=None):
    """Preview without reading data; require allocation, xtmp paths and explicit apply to write."""
    parser = argparse.ArgumentParser(description=__doc__)
    root = get_paths().root
    parser.add_argument('--input-root', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--commit-sha', default=os.environ.get('TS_GIT_SHA', ''))
    parser.add_argument('--old-overlap-root')
    parser.add_argument('--new-overlap-root', default='runs/eval-20261116-overlap-p012')
    parser.add_argument('--old-absent-root')
    parser.add_argument('--new-absent-root', default='runs/eval-20261116-absent-p012')
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args(argv)
    out = safe_output(args.input_root, args.out)
    if out.is_relative_to(ROOT) or out.is_relative_to(args.input_root.resolve()):
        parser.error('--out must be separate from deployed code and staged inputs')
    if not args.apply:
        print(json.dumps({'status': 'dry_run', 'expected_e1_items': 810,
                          'expected_c9_items': 2250, 'out': str(out)}))
        return 0
    require_duke(args.commit_sha)
    if any(not p.resolve().is_relative_to(Path(DEFAULT_ROOT)) for p in (root, args.input_root, out)):
        parser.error('--apply requires input and output paths under the xtmp project root')
    summary = build(args.input_root, out, args.commit_sha, **{k: getattr(args, k) for k in
        ('old_overlap_root', 'new_overlap_root', 'old_absent_root', 'new_absent_root')})
    print(json.dumps({'status': summary['status'], 'reference_matched_counts': summary['reference_matched_counts']}))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
