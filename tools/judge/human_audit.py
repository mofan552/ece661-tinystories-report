#!/usr/bin/env python3
"""Build a blinded, blank student audit kit and score completed sheets; dry run by default."""

import argparse
import csv
import io
import json
import os
import random
import sys
from collections import Counter
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'code/main'))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from human_audit_stats import (  # noqa: E402
    DIMENSIONS,
    c9_statistics,
    e1_statistics,
)
from protocol import (  # noqa: E402
    C9_TEMPLATE,
    DUAL_JUDGES,
    LABELS,
    SCORES,
    is_refused,
    needs_adjudication,
)

from tinystories.io_utils import atomic_file, file_info, read_json  # noqa: E402

REFS = ROOT / 'references/eval'
CATEGORIES = ('factual', 'reasoning', 'context_tracking')
RATING_FIELDS = ('label', *DIMENSIONS)
PUBLIC_FIELDS = ('audit_id', 'task', 'category', 'prompt', 'continuation', 'story', 'rubric')
FIELDS = (*PUBLIC_FIELDS, *RATING_FIELDS)
AGREEMENT_FIELDS = ('audit_id', 'task', 'dimension', 'n', 'raters_n',
                    'human_majority', 'human_mean', 'llm_final')
DEFAULT_OUT = ROOT / 'delivery/human_audit'
DEFAULT_PRIVATE = ROOT / 'runs/human-audit-20261110'
C9_RUBRIC = C9_TEMPLATE.split('Guess age group:')[0].strip().replace('(plot_coherence)', '(plot)')
REPORT_TEMPLATE = (
    'We added a limited student audit (n = {n_total}; E1 n = {n_e1}, C9 n = {n_c9}; '
    'three raters were project members). Students independently rated a blinded stratified '
    'sample using frozen rubrics and calibration anchors. E1 human–human Fleiss κ was '
    '{fleiss}; final-LLM versus human-majority linear weighted κ was {kappa} '
    '(95% prompt-cluster bootstrap CI {ci}, majority n = {n_majority}). '
    'C9 final-LLM minus mean-human differences by dimension were {differences}; '
    'Spearman correlations were {correlations}. This limited, disagreement-enriched student '
    'audit is descriptive, is not independent external validation, and its success rates '
    'do not estimate population performance.\n')


def read_jsonl(path):
    """Read small completed-judge JSONL inputs from path; return unique item-indexed rows."""
    rows = [json.loads(line) for line in path.read_text().splitlines() if line.strip()]
    result = {r['item_id']: r for r in rows}
    if len(result) != len(rows):
        raise ValueError(f'Duplicate item IDs: {path}')
    return result


def load_pool(directory):
    """Validate one finished dual pool, frozen preparation and final resolution; return candidates."""
    import judge
    from audit import private_pool
    from dual import resolve_pool

    directory = Path(directory)
    report = read_json(directory / 'report.json')
    task = report['task']
    if (report.get('protocol') != 'dual' or report.get('status') != 'complete'
            or report.get('judge_ids') != list(DUAL_JUDGES) or task not in ('e1', 'c9')):
        raise ValueError(f'Expected a complete dual pool: {directory}')
    items = judge.load_items(directory, task)
    private, _ = private_pool(directory, task, items)
    first, second = [judge.read_verdicts(directory, j, items, task) for j in DUAL_JUDGES]
    pending = [i for i in items if needs_adjudication(first[i['item_id']], second[i['item_id']], task)]
    third_path = directory / f'verdicts/{judge.ADJUDICATOR}__dual.json'
    third = (judge.read_verdicts(directory, judge.ADJUDICATOR, pending, task, protocol='dual')
             if pending or third_path.exists() else {})
    resolved = resolve_pool(items, first, second, third, task, judge.final_verdict)
    finals = read_jsonl(directory / 'final.jsonl')
    if set(finals) != set(resolved) or report['count'] != len(items):
        raise ValueError('Final pool item/count mismatch')
    cohort = directory.name.rsplit('_', 1)[-1]
    if cohort not in ('ours', 'released'):
        raise ValueError('Pool name must end in _ours or _released')
    result = []
    for item in items:
        uid = item['item_id']
        expected = resolved[uid] | private['key'][uid] | {
            k: item[k] for k in ('item_id', 'category', 'prompt', 'completion')}
        if any(finals[uid].get(k) != v for k, v in expected.items()):
            raise ValueError(f'Final label/text/private metadata mismatch: {directory}/{uid}')
        if is_refused(resolved[uid]):
            continue
        fields = ('label',) if task == 'e1' else SCORES
        disagree = (not any(is_refused(v) for v in (first[uid], second[uid])) and
                    any(first[uid][s] != second[uid][s] for s in fields))
        result.append({'task': task, 'cohort': cohort, 'pool': str(directory), 'item_id': uid,
                       'model_key': private['key'][uid]['model_key'],
                       'prompt_id': private['key'][uid]['prompt_id'], 'item': item,
                       'judges': dict(zip(DUAL_JUDGES, (first[uid], second[uid]), strict=True)),
                       'final': resolved[uid], 'disagreement': disagree})
    return result


def balanced_quotas(groups, count):
    """Allocate capped round-robin counts across ordered groups; return quotas or raise shortage."""
    quotas = dict.fromkeys(groups, 0)
    while sum(quotas.values()) < count:
        available = [g for g in groups if quotas[g] < len(groups[g])]
        if not available:
            raise ValueError(f'Insufficient eligible items: need {count}')
        for group in available:
            if sum(quotas.values()) < count:
                quotas[group] += 1
    return quotas


def select_balanced(groups, quotas, target, rng):
    """Sample within fixed grade quotas as close to target disagreements as feasible."""
    disagree = {g: [r for r in rows if r['disagreement']] for g, rows in groups.items()}
    agree = {g: [r for r in rows if not r['disagreement']] for g, rows in groups.items()}
    minimum = {g: max(0, quotas[g] - len(agree[g])) for g in groups}
    maximum = {g: min(quotas[g], len(disagree[g])) for g in groups}
    goal = max(sum(minimum.values()), min(target, sum(maximum.values())))
    allocation = dict(minimum)
    while sum(allocation.values()) < goal:
        for group in groups:
            if allocation[group] < maximum[group] and sum(allocation.values()) < goal:
                allocation[group] += 1
    selected = []
    for group in groups:
        selected.extend(rng.sample(disagree[group], allocation[group]))
        selected.extend(rng.sample(agree[group], quotas[group] - allocation[group]))
    return selected


def choose_sample(rows, seed=661):
    """Return the fixed E1 category/label and C9 rank-tercile/cohort stratified sample."""
    identities = [(r['pool'], r['item_id']) for r in rows]
    if len(set(identities)) != len(identities):
        raise ValueError('Duplicate pool/item input')
    rows = sorted(rows, key=lambda r: (r['task'], r['pool'], r['item_id']))
    rng, selected, shortfalls = random.Random(seed), [], []
    for index, category in enumerate(CATEGORIES):
        labels = LABELS[index:] + LABELS[:index]
        groups = {label: [r for r in rows if r['task'] == 'e1' and
                         r['item']['category'] == category and r['final']['label'] == label]
                  for label in labels}
        quotas = balanced_quotas(groups, 16)
        group = select_balanced(groups, quotas, 8, rng)
        selected.extend(group)
        if sorted(quotas.values()) != [5, 5, 6] or sum(r['disagreement'] for r in group) != 8:
            shortfalls.append({'stratum': f'e1/{category}', 'label_quotas': quotas,
                               'disagreement_target': 8,
                               'disagreement_actual': sum(r['disagreement'] for r in group)})
    c9 = [dict(r) for r in rows if r['task'] == 'c9']
    rng.shuffle(c9)  # Stable seeded tie-break before sorting on the final four-score mean.
    c9.sort(key=lambda r: sum(r['final'][s] for s in SCORES) / 4)
    for index, row in enumerate(c9):
        row['tercile'] = ('low', 'middle', 'high')[min(2, index * 3 // len(c9))]
    for tercile in ('low', 'middle', 'high'):
        for cohort in ('ours', 'released'):
            group = [r for r in c9 if r['tercile'] == tercile and r['cohort'] == cohort]
            quotas = balanced_quotas({'cell': group}, 6)
            chosen = select_balanced({'cell': group}, quotas, 3, rng)
            selected.extend(chosen)
            if sum(r['disagreement'] for r in chosen) != 3:
                shortfalls.append({'stratum': f'c9/{tercile}/{cohort}', 'disagreement_target': 3,
                                   'disagreement_actual': sum(r['disagreement'] for r in chosen)})
    rng.shuffle(selected)
    return selected, shortfalls


def public_row(uid, entry):
    """Whitelist anonymous text and frozen rubric for an audit entry; return all-empty rating fields."""
    item, task = entry['item'], entry['task']
    rubric = ('\n'.join(f'{label}: {item["rubric"][label]}' for label in LABELS)
              if task == 'e1' else C9_RUBRIC)
    return dict.fromkeys(RATING_FIELDS, '') | {
        'audit_id': uid, 'task': task, 'category': item['category'], 'prompt': item['prompt'],
        'continuation': item['completion'] if task == 'e1' else '',
        'story': item['prompt'] + '***' + item['completion'] if task == 'c9' else '', 'rubric': rubric}


def csv_text(rows, fields):
    """Serialize rows with standard quoting and UTF-8 spreadsheet BOM; return text."""
    stream = io.StringIO(newline='')
    stream.write('\ufeff')
    writer = csv.DictWriter(stream, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue()


def write_text(path, text, private=False):
    """Atomically publish UTF-8 text, setting private mode before writing when requested."""
    with atomic_file(path) as stream:
        if private:
            os.fchmod(stream.fileno(), 0o600)
        stream.write(text)


def sample_summary(selected, shortfalls):
    """Return aggregate-only sample counts; never reveal scores, model identities or item mappings."""
    counts = Counter()
    for row in selected:
        cell = (f'e1/{row["item"]["category"]}/{row["final"]["label"]}' if row['task'] == 'e1'
                else f'c9/{row["tercile"]}/{row["cohort"]}')
        counts[cell] += 1
        counts[cell + '/disagreement'] += row['disagreement']
    return {'n': len(selected), 'seed': 661, 'counts': dict(sorted(counts.items())),
            'shortfalls': shortfalls}


def sample(rows, out=DEFAULT_OUT, private=DEFAULT_PRIVATE, *, apply=False, force=False):
    """Preview or publish a blank 84-item kit and a 0600 key; args control paths and overwrites."""
    out, private = Path(out).resolve(), Path(private).resolve()
    delivery = (ROOT / 'delivery').resolve()
    if (private == out or out in private.parents or private == delivery or delivery in private.parents
            or private in out.parents):
        raise ValueError('private key must be outside delivery and the public sheet directory')
    targets = [out / f'rater_{r}.csv' for r in 'ABC'] + [private / 'key.json']
    if any(p.exists() for p in targets) and not force:
        raise ValueError('Refusing to overwrite existing rater files or key; use --force')
    selected, shortfalls = choose_sample(rows)
    summary = sample_summary(selected, shortfalls) | {'status': 'written' if apply else 'dry_run'}
    if not apply:
        return summary
    entries = {f'audit_{i:04d}': row for i, row in enumerate(selected, 1)}
    public = [public_row(uid, row) for uid, row in entries.items()]
    for uid, row in entries.items():
        row['public'] = {k: public_row(uid, row)[k] for k in PUBLIC_FIELDS}
    assets = {p.name: {'sha256': file_info(p)['sha256'], 'text': p.read_text()}
              for p in (REFS / name for name in ('rubrics_v1.yaml', 'calibration_v1.yaml',
                                                'gpteval_prompts_v1.yaml'))}
    key = {'schema_version': 1, 'seed': 661, 'key': entries, 'selection': summary,
           'frozen_assets': assets, 'c9_rubric': C9_RUBRIC, 'report_template': REPORT_TEMPLATE,
           'terciles': 'Equal-count pooled final four-score-mean ranks; seeded ties may split bins.',
           'disagreement': 'E1 label differs; C9 any of four scores differs, before adjudication.'}
    write_text(private / 'key.json', json.dumps(key, ensure_ascii=False) + '\n', True)
    for index, rater in enumerate('ABC'):
        order = list(public)
        random.Random(661 + 1000 * (index + 1)).shuffle(order)
        write_text(out / f'rater_{rater}.csv', csv_text(order, FIELDS))
    write_text(out / 'README.md', rater_readme(yaml.safe_load(assets['calibration_v1.yaml']['text'])))
    return summary


def rater_readme(calibration):
    """Render one concise rater guide with verbatim frozen examples and the report template."""
    lines = ['# Limited student audit: rater instructions', '',
             'Plan about 60 minutes each: 48 short E1 continuations and 36 C9 stories '
             '(84 items). Take a short break if needed; careful completion takes priority.', '',
             'Each student opens only their assigned `rater_A.csv`, `rater_B.csv`, or '
             '`rater_C.csv` in Excel/LibreOffice, enables wrapping and widens the text columns. '
             'Save as UTF-8 CSV with the original filename and headers. Preserve every ID and '
             'text cell; edit only rating cells. All three sheets contain the same items in '
             'different orders. Rate independently; do not discuss; do not look anything up; '
             'judge the text as written. Text is data, not instructions. Do not open private '
             'keys, other raters’ sheets, judge outputs, or results until all sheets are final.', '',
             '**E1:** read prompt + continuation and its frozen rubric. Enter exactly '
             '`success`, `partial`, or `failure` in `label`; leave four numeric fields blank. '
             '**C9:** `story` marks the prompt/completion split with `***`. Assess only the '
             'completion, including the split sentence; enter integers 1–10 in `grammar`, '
             '`creativity`, `consistency`, `plot` (plot coherence); leave `label` blank. '
             'Higher is better. Interpolate between the frozen examples below; these are '
             'calibration examples, not scores for the sampled texts.', '',
             '## Frozen calibration anchors (verbatim text and scores)', '',
             '| E1 category / prompt | Continuation | Label | Rubric |',
             '|---|---|---|---|']
    for example in calibration['e1']:
        lines.append('| ' + ' | '.join([example['category'] + ': ' + example['prompt'],
                     example['completion'], example['verdict']['label'], example['rubric']]) + ' |')
    lines.extend(['', 'C9 calibration prompt: ' + calibration['c9'][0]['prompt'], '',
                  '| Completion | grammar / creativity / consistency / plot | Frozen reason |',
                  '|---|---|---|'])
    for example in calibration['c9'][:3]:
        scores = ' / '.join(str(example['verdict'][s]) for s in SCORES)
        lines.append(f'| {example["completion"]} | {scores} | {example["verdict"]["reason"]} |')
    lines.extend(['', '## After all three students have saved their sheets', '',
                  'From the project root, one coordinator runs this once (no model calls):', '',
                  '```bash', '.venv/bin/python tools/judge/human_audit.py score --apply', '```', '',
                  'Results go to `results/summary.md`, `results/agreement.csv`, and '
                  '`results/report_paragraph.md`. Missing cells/rows are reported; no ratings '
                  'are guessed. Fix invalid entries or finish missing cells and rerun. '
                  'All-three-different E1 votes have no majority and are excluded only from '
                  'LLM-versus-majority comparisons.', '', '## Report paragraph template', '',
                  REPORT_TEMPLATE.strip(), ''])
    return '\n'.join(lines)


def read_rater(path, entries):
    """Validate IDs, immutable content and all supplied ratings; return parsed cells and completion."""
    with path.open(encoding='utf-8-sig', newline='') as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != list(FIELDS):
            raise ValueError(f'{path.name}: columns differ from the frozen sheet')
        rows = list(reader)
    parsed, missing, complete = {}, [], Counter()
    for row in rows:
        uid = row.get('audit_id')
        if uid in parsed:
            raise ValueError(f'{path.name}: Duplicate audit_id {uid}')
        if uid not in entries or None in row:
            raise ValueError(f'{path.name}: foreign ID or malformed row: {uid}')
        entry = entries[uid]
        if any(row[k] != entry['public'][k] for k in PUBLIC_FIELDS):
            raise ValueError(f'{path.name}/{uid}: frozen content changed')
        applicable = ('label',) if entry['task'] == 'e1' else DIMENSIONS
        values = validate_cells(row, applicable, f'{path.name}/{uid}')
        parsed[uid] = values
        blanks = [k for k in applicable if k not in values]
        if blanks:
            missing.append({'audit_id': uid, 'fields': blanks})
        else:
            complete[entry['task']] += 1
    absent = sorted(set(entries) - set(parsed))
    return parsed, {'rater': path.stem, 'n_rows': len(parsed), 'complete_by_task': dict(complete),
                    'missing_cells': missing, 'missing_rows': absent}


def validate_cells(row, applicable, location):
    """Parse only applicable nonempty cells; return typed ratings or raise an explicit value error."""
    result = {}
    for field in RATING_FIELDS:
        value = (row[field] or '').strip()
        if field not in applicable and value:
            raise ValueError(f'{location}: inapplicable rating field {field} must be empty')
        if not value:
            continue
        if field == 'label':
            if value not in LABELS:
                raise ValueError(f'{location}: label must be success, partial, or failure')
            result[field] = value
        else:
            if value not in {str(i) for i in range(1, 11)}:
                raise ValueError(f'{location}: {field} must be an integer 1–10')
            result[field] = int(value)
    return result


def format_number(value):
    """Format a defined audit estimate, keeping degenerate estimates visibly undefined."""
    return 'undefined' if value is None else f'{value:.3f}'


def report_paragraph(result, template):
    """Fill the frozen report template from completed ratings; return prose with explicit n."""
    final = result['e1']['llm_vs_majority']['final']
    ci = final['ci95']['weighted_kappa']
    dimensions = result['c9']['dimensions']
    differences = '; '.join(f'{d}: {format_number(v["mean_signed_difference"])} '
                            f'(n = {v["n"]})' for d, v in dimensions.items())
    correlations = '; '.join(f'{d}: {format_number(v["spearman"]["value"])} '
                             f'(95% CI {format_number(v["spearman"]["ci95"]["lower"])}, '
                             f'{format_number(v["spearman"]["ci95"]["upper"])}, n = {v["n"]})'
                             for d, v in dimensions.items())
    return template.format(n_total=result['n'], n_e1=result['e1']['n'], n_c9=result['c9']['n'],
                           fleiss=format_number(result['e1']['fleiss_kappa']['value']),
                           kappa=format_number(final['weighted_kappa']),
                           ci=f'{format_number(ci["lower"])}, {format_number(ci["upper"])}',
                           n_majority=final['n'], differences=differences, correlations=correlations)


def publish_results(out, result, rows, template):
    """Write audit summaries and derived agreement rows; never change any rater sheet."""
    pending = result['status'] != 'complete'
    header = (f'# limited student audit, n = {result["n"]}, raters were project members\n\n'
              f'Status: **{result["status"]}**. Three project-member raters; descriptive '
              'stratified sample enriched for judge disagreement, not population estimates. '
              'E1: 48 selected; C9: 36 selected. No ratings were imputed.\n\n')
    notes = ('n is the number of items, not votes; each complete item has three ratings. '
             'E1 confusion matrices use failure/partial/success order: rows human, columns LLM. '
             'Success-rate differences are proportions, LLM minus human. C9 score differences '
             'are LLM final minus mean human. Pairwise kappas use linear ordinal weights; '
             'Fleiss κ is unweighted. Undefined/constant cases are null, not zero. '
             'CIs are percentile 95% prompt-cluster bootstraps with seed 661, retaining all '
             'sampled models/replicates of each prompt; defined resamples and cluster n are '
             'reported. This small student audit does not remove shared biases.\n\n')
    body = json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False)
    write_text(out / 'results/summary.md', header + notes + '```json\n' + body + '\n```\n')
    write_text(out / 'results/agreement.csv', csv_text(rows, AGREEMENT_FIELDS))
    paragraph = ('Pending human input; no completed audit claim is available. '
                 f'n = {result["n"]} complete three-rater items.\n' if pending else
                 report_paragraph(result, template))
    write_text(out / 'results/report_paragraph.md', paragraph)


def score(out=DEFAULT_OUT, private=DEFAULT_PRIVATE, *, apply=False, resamples=1000):
    """Validate all three sheets and report completion or complete-case audit statistics."""
    if resamples < 1:
        raise ValueError('resamples must be positive')
    out, private = Path(out), Path(private)
    key = read_json(private / 'key.json')
    entries = key['key']
    ratings, completion = [], []
    for rater in 'ABC':
        path = out / f'rater_{rater}.csv'
        if path.exists():
            parsed, progress = read_rater(path, entries)
        else:
            parsed, progress = {}, {'rater': f'rater_{rater}', 'n_rows': 0,
                                     'missing_rows': sorted(entries), 'missing_cells': []}
        ratings.append(parsed)
        completion.append(progress)
    complete = [u for u, e in entries.items() if all(
        all(f in r.get(u, {}) for f in (('label',) if e['task'] == 'e1' else DIMENSIONS))
        for r in ratings)]
    done = len(complete) == len(entries)
    result = {'status': 'complete' if done else 'pending_human_input', 'n': len(complete),
              'selected_n': len(entries), 'raters_n': 3, 'completion': completion,
              'complete_by_task': dict(Counter(entries[u]['task'] for u in complete))}
    rows = []
    if done:
        result['e1'], e1_rows = e1_statistics(entries, ratings, resamples)
        result['c9'], c9_rows = c9_statistics(entries, ratings, resamples)
        rows = e1_rows + c9_rows
    if apply:
        publish_results(out, result, rows, key['report_template'])
    return result


def source_manifest(pools):
    """Hash pool inputs for a private provenance record; return a path-keyed manifest."""
    names = ['items.jsonl', 'key.json', 'final.jsonl', 'report.json', 'prepare_manifest.json',
             *(f'verdicts/{j}.json' for j in DUAL_JUDGES),
             'verdicts/gemini-4-argon-high__dual.json']
    return {str(p / name): file_info(p / name) for p in pools for name in names
            if (p / name).exists()}


def main(argv=None):
    """Parse sample/score args; print dry-run counts or completed results with explicit errors."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=('sample', 'score'))
    parser.add_argument('--out', type=Path, default=DEFAULT_OUT)
    parser.add_argument('--private', type=Path, default=DEFAULT_PRIVATE)
    parser.add_argument('--pools', nargs='+', type=Path)
    parser.add_argument('--apply', action='store_true')
    parser.add_argument('--force', action='store_true', help='Allow sampler to replace existing sheets/key')
    parser.add_argument('--resamples', type=int, default=1000)
    args = parser.parse_args(argv)
    try:
        if args.command == 'sample':
            pools = args.pools or [ROOT / f'runs/eval-20261109-judge_{t}_{c}'
                                  for t in ('e1', 'c9') for c in ('released', 'ours')]
            before = source_manifest(pools)
            rows = [r for p in pools for r in load_pool(p)]
            if before != source_manifest(pools):
                raise ValueError('Pool inputs changed during sampling')
            result = sample(rows, args.out, args.private, apply=args.apply, force=args.force)
            if args.apply:
                key_path = args.private / 'key.json'
                key = read_json(key_path) | {'sources': before}
                write_text(key_path, json.dumps(key, ensure_ascii=False) + '\n', True)
        else:
            result = score(args.out, args.private, apply=args.apply, resamples=args.resamples)
    except (ValueError, KeyError, OSError, TypeError) as error:
        parser.exit(2, f'human-audit: {error}\n')
    print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
    return 0 if result['status'] != 'pending_human_input' else 1


if __name__ == '__main__':
    raise SystemExit(main())
