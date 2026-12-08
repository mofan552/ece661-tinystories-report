"""Copy the selected first-session greedy completions and their source locations."""

import argparse
import csv
import hashlib
import io
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = 'key-results/p010_report_support/prompt_completions.json'
PRINTED = 'runs/eval-20261110-paper_fig9_11/final.jsonl'
CUT = 'runs/eval-20261110-paper_fig9_11_truncated/final.jsonl'
RELEASED = 'runs/eval-20261109-judge_e1_released/final.jsonl'
TRAINED = 'runs/eval-20261109-judge_e1_ours/final.jsonl'
MATCHES = 'verify/P009/scoring_alignment/output_matches.csv'
CATEGORIES = ('factual', 'reasoning', 'context_tracking')
FIGURES = (9, 10, 11)
PAPER_IDS = [f'f{fig}_{i:02}' for fig, n in zip(FIGURES, (9, 9, 6), strict=True)
             for i in range(1, n + 1)]
NEW_IDS = [f'new_{category}_{i:02}' for category in CATEGORIES for i in range(1, 11)]
FULL = ('released_33m', 'released_8m', 'trained_8x256')
RULE = 'Paper prompts where released 33M/4L succeeds at printed length and does not succeed in full.'


def read_source(root, path):
    """Read path under root once and return decoded content and its byte digest."""
    if not (root / path).is_file():
        raise ValueError(f'Missing required saved source: {path}')
    raw = (root / path).read_bytes()
    return raw.decode('utf-8'), hashlib.sha256(raw).hexdigest()


def read_cells(root, path, field, choices, prompts):
    """Join selected JSONL records from path into prompts and return the file digest."""
    content, sha = read_source(root, path)
    for line, raw in enumerate(content.splitlines(), 1):
        row = json.loads(raw)
        role = choices.get(row[field])
        if role is None:
            continue
        pid = row['prompt_id']
        entry = prompts[pid]
        if row['prompt'] != entry.setdefault('prompt', row['prompt']):
            raise ValueError(f'{pid}: prompt differs at {path}:{line}')
        if row['category'] != entry['category'] or row.get('figure') not in (None, entry.get('figure')):
            raise ValueError(f'{pid}: category or figure differs at {path}:{line}')
        cells = entry['texts']
        if role in cells:
            raise ValueError(f'{pid}: duplicate {role} at {path}:{line}')
        cell = {key: row[key] for key in ('completion', 'label', 'resolution')}
        if cell['label'] not in ('success', 'partial', 'failure'):
            raise ValueError(f'{pid}: invalid resolved label at {path}:{line}')
        if role == 'printed':
            cell['author_label'] = row['paper_label']
        cells[role] = dict(cell, source_path=path, source_line=line, source_sha256=sha)
    return sha


def read_matches(root, prompts):
    """Attach the saved prefix flag and its starting physical CSV line; return SHA-256."""
    content, sha = read_source(root, MATCHES)
    reader = csv.DictReader(io.StringIO(content, newline=''))
    _ = reader.fieldnames  # Consume the header before recording physical row starts.
    while True:
        line = reader.line_num + 1
        row = next(reader, None)
        if row is None:
            break
        if row['column'] == '33M 4 layers':
            entry = prompts[row['prompt_id']]
            if 'prefix_match' in entry or row['printed_matches_prefix'] not in ('True', 'False'):
                raise ValueError(f'Invalid or duplicate prefix record at {MATCHES}:{line}')
            entry['prefix_match'] = dict(printed_matches_prefix=row['printed_matches_prefix'] == 'True',
                                         source_path=MATCHES, source_line=line, source_sha256=sha)
    return sha


def check_counts(paper, new):
    """Check published counts for the two ordered panels and return the selected IDs."""
    def count(rows, role, field='label'):
        """Return the number of saved successes in field for this role and row set."""
        return sum(row['texts'][role][field] == 'success' for row in rows)

    assert [count(paper, 'printed', 'author_label'), count(paper, 'printed'),
            count(paper, 'cut'), count(paper, 'released_33m')] == [24, 22, 14, 6]
    assert [count(paper, 'released_8m'), count(new, 'released_8m')] == [5, 5]
    for rows, role, expected in [(paper, 'released_33m', [4, 2, 0]),
                                 (new, 'released_33m', [4, 3, 1]),
                                 (new, 'released_8m', [3, 0, 2])]:
        assert [count([p for p in rows if p['category'] == c], role) for c in CATEGORIES] == expected
    selected = [p['prompt_id'] for p in paper if p['texts']['cut']['label'] == 'success'
                and p['texts']['released_33m']['label'] != 'success']
    assert len(selected) == 8 and selected[0] == 'f9_03'
    return selected


def build(root):
    """Read the five saved sources under root and return the validated portable fixture."""
    prompts = {}
    for pid in PAPER_IDS + NEW_IDS:
        if pid in PAPER_IDS:
            fig = int(pid[1:pid.index('_')])
            metadata = dict(figure=fig, category=CATEGORIES[FIGURES.index(fig)])
        else:
            metadata = dict(category=pid[4:-3])
        prompts[pid] = dict(prompt_id=pid, **metadata, texts={})
    sources = {}
    for path, field, choices in [
            (PRINTED, 'column_header', {'33M 4 layers': 'printed'}),
            (CUT, 'column_header', {'33M 4 layers': 'cut'}),
            (RELEASED, 'model_key', {name: name for name in FULL[:2]}),
            (TRAINED, 'model_key', {'exp-20261109-ref-s661': FULL[2]})]:
        sources[path] = read_cells(root, path, field, choices, prompts)
    sources[MATCHES] = read_matches(root, prompts)
    paper = [prompts[pid] for pid in PAPER_IDS]
    new = [prompts[pid] for pid in NEW_IDS]
    for p in paper + new:
        expected = set(FULL)
        if 'figure' in p:
            expected.update(['printed', 'cut'])
            assert 'prefix_match' in p, p['prompt_id']
        assert set(p['texts']) == expected, p['prompt_id']
    return dict(schema_version=1, selection='All paper prompts in figure and row order, then all '
                'new prompts in category and ID order. Full-data reference training seed 661.',
                selection_rule=RULE, rule_selected=check_counts(paper, new),
                sources=sources, prompts=paper + new)


def completion_text(value, tex):
    """Escape saved text, preserving edge/repeated spaces and marking every original newline."""
    value = tex(value).replace('"', r'\textquotedbl{}').replace("'", r'\textquotesingle{}')
    value = re.sub(r'^ +| +$| {2,}', lambda m: r'\hspace*{.333em}' * len(m[0]), value, flags=re.M)
    return value.replace('\n', r'\ensuremath{\hookleftarrow}\allowbreak{}')


def render_tables(fixture, tex):
    """Return the two TeX longtables and per-prompt evidence from a validated fixture."""
    labels = {'success': 'S', 'partial': 'P', 'failure': 'F'}
    output, evidence = [], []
    for paper in (True, False):
        full = ['released_33m', 'released_8m', 'trained_8x256']
        roles = ['printed', 'cut', *full] if paper else full
        headers = ['Released 33M/4L full', 'Released 8M full', r'Trained $8\times256$ full']
        if paper:
            headers[:0] = ['Paper 33M/4L', 'Released 33M/4L cut']
        width = len(roles)
        spec = r'>{\raggedright\arraybackslash}p{\dimexpr\linewidth/' + str(width) + r'-2\tabcolsep\relax}'
        output += [r'\begin{longtable}{*{' + str(width) + '}{' + spec + '}}',
                   r'\caption{' + ('Paper prompts in figure order' if paper else
                                   'New prompts by category') + r'.}\\',
                   r'\toprule', ' & '.join(headers) + r'\\\midrule\endfirsthead',
                   r'\toprule', ' & '.join(headers) + r'\\\midrule\endhead', r'\bottomrule\endfoot']
        for index, p in enumerate(fixture['prompts']):
            if ('figure' in p) != paper:
                continue
            pid = p['prompt_id']
            group = f"Figure {p['figure']}" if paper else p['category'].replace('_', ' ').capitalize()
            star = r'$^{*}$' if pid in fixture['rule_selected'] else ''
            output.append(r'\multicolumn{' + str(width) + r'}{p{\dimexpr\linewidth-2\tabcolsep\relax}}{'
                          + r'\textbf{' + group + ' / ' + tex(pid) + '}' + star + r'\quad '
                          + completion_text(p['prompt'], tex) + r'}\\*')
            cells = []
            for role in roles:
                row = p['texts'][role]
                badge = labels[row['label']]
                if role == 'printed':
                    badge = labels[row['author_label']] + '/' + badge
                    if p['prefix_match']['printed_matches_prefix']:
                        badge += r'$^{\dagger}$'
                cells.append(r'\textbf{' + badge + r'}\enspace ' + completion_text(row['completion'], tex))
            output.append(' & '.join(cells) + r'\\\midrule')
            evidence.append(dict(_source=OUTPUT, _field=f'prompts[{index}]', **p))
        output.append(r'\end{longtable}')
    return '\n'.join(output) + '\n', evidence


def main(argv=None, root=ROOT):
    """Parse argv, validate saved inputs under root, and write only on explicit apply."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args(argv)
    try:
        fixture = build(root)
    except ValueError as exc:
        parser.exit(1, f'{exc}\n')
    if args.apply:
        (root / OUTPUT).write_text(json.dumps(fixture, ensure_ascii=False, indent=2) + '\n')
    print(f'{"Wrote" if args.apply else "Would write"} {OUTPUT} (54 prompts)')
    print('Rule-selected:', ', '.join(fixture['rule_selected']))


if __name__ == '__main__':
    main()
