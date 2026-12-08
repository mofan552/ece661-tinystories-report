"""Extract filled continuation cells from PDF pages 13–15, without OCR or label inference."""

import argparse
import json
import math
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

import pymupdf
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from tools.paper_figs.common import REFS, ROOT  # noqa: E402

from tinystories.eval.generate import frozen_prompts  # noqa: E402
from tinystories.io_utils import atomic_file, file_info, write_json  # noqa: E402

# Explicit observed PDF fill table, interpreted by the paper's red/yellow/green legend.
# Distances outside tolerance never receive a semantic label.
PALETTE = {'failure': (1., .5, .5), 'partial': (1., .9694972038269043, .6004883050918579),
           'success': (.5, 1., .5)}
COLOR_TOLERANCE = .04


def readable(text):
    """Join layout lines and repair only end-of-line letter hyphenation; return readable text."""
    text = unicodedata.normalize('NFKC', text)
    text = re.sub(r'(?<=[^\W\d_])-\s*\n\s*(?=[^\W\d_])', '', text)
    return ' '.join(text.split())


def normalized(text):
    """Normalize typographic quotes, punctuation and layout for frozen-prefix matching only."""
    return ''.join(c for c in readable(text).casefold() if c.isalnum())


def match_prompt(text, figure, prompts):
    """Return the unique frozen ID whose normalized text has the row prefix; else None."""
    value = normalized(text)
    candidates = [p['id'] for p in prompts if p['source_figure'] == figure
                  and min(len(value), len(normalized(p['text']))) >= 20
                  and (normalized(p['text']).startswith(value) or value.startswith(normalized(p['text'])))]
    return candidates[0] if len(candidates) == 1 else None


def fill_cells(page):
    """Return unique filled rectangular drawings, including unknown colours for explicit review."""
    result = {}
    for drawing in page.get_drawings():
        if drawing.get('fill') is None:
            continue
        if len(drawing['items']) != 1 or drawing['items'][0][0] != 're':
            raise ValueError('Non-rectangular filled drawing requires manual extraction review')
        rect = drawing['rect']
        if rect.width <= 0 or rect.height <= 0:
            continue
        key = tuple(round(x, 2) for x in rect)
        rgb = list(drawing['fill'])
        if len(rgb) != 3:
            raise ValueError('Expected RGB fills; refusing implicit colour conversion')
        if key in result and result[key]['rgb'] != rgb:
            raise ValueError('Conflicting fills for one cell')
        result[key] = {'rect': rect, 'rgb': rgb, 'opacity': drawing.get('fill_opacity', 1.)}
    return sorted(result.values(), key=lambda r: (round(r['rect'].y0, 1), r['rect'].x0))


def color_clusters(fills):
    """Cluster dominant raw RGB fills and map nearby centres via the explicit legend table."""
    counts = Counter(tuple(row['rgb']) for row in fills)
    clusters = []
    for rgb, count in counts.most_common():
        close = next((c for c in clusters if math.dist(rgb, c['rgb']) < .01), None)
        if close is not None:
            close['count'] += count
            continue
        label = min(PALETTE, key=lambda name: math.dist(rgb, PALETTE[name]))
        distance = math.dist(rgb, PALETTE[label])
        clusters.append({'rgb': list(rgb), 'count': count, 'legend_distance': distance,
                         'label': label if distance <= COLOR_TOLERANCE else 'unmapped'})
    return clusters


def label_fill(rgb, clusters, opacity=1.):
    """Return nearest dominant cluster's explicit label within tolerance, otherwise unmapped."""
    if not clusters or opacity != 1.:
        return 'unmapped'
    nearest = min(clusters, key=lambda c: math.dist(rgb, c['rgb']))
    return nearest['label'] if math.dist(rgb, nearest['rgb']) <= COLOR_TOLERANCE else 'unmapped'


def page_cells(page, page_number, fills, clusters, prompts):
    """Extract grid metadata/text using drawing bounds; keep raw text and layout coordinates."""
    figures = set(re.findall(r'Figure\s+(9|10|11)\s*:', page.get_text()))
    if len(figures) != 1 or not fills:
        raise ValueError(f'Page {page_number}: expected one caption and nonempty cell grid')
    figure = int(figures.pop())
    left, top = min(f['rect'].x0 for f in fills), min(f['rect'].y0 for f in fills)
    columns = sorted(set(round(f['rect'].x0, 1) for f in fills))
    rows = sorted(set(round(f['rect'].y0, 1) for f in fills))
    if len(fills) != len(columns) * len(rows):
        raise ValueError('Incomplete filled-cell grid; inspect unfilled or missing continuation cells')
    result = []
    for fill in fills:
        rect = fill['rect']
        header = page.get_text(clip=pymupdf.Rect(rect.x0, 0, rect.x1, top))
        row_text = page.get_text(clip=pymupdf.Rect(0, rect.y0, left, rect.y1))
        raw = page.get_text(clip=rect)
        prompt_id = match_prompt(row_text, figure, prompts)
        result.append({'cell_id': f'f{figure}_r{rows.index(round(rect.y0, 1)) + 1:02d}_'
                       f'c{columns.index(round(rect.x0, 1)) + 1:02d}',
                       'figure': figure, 'page': page_number, 'bbox': list(rect),
                       'column_header': readable(header), 'column_header_raw': header,
                       'column_index': columns.index(round(rect.x0, 1)) + 1,
                       'row_index': rows.index(round(rect.y0, 1)) + 1,
                       'row_prompt_id': prompt_id, 'row_prompt': readable(row_text),
                       'row_prompt_raw': row_text, 'continuation': readable(raw),
                       'continuation_raw': raw, 'fill_rgb': fill['rgb'],
                       'fill_opacity': fill['opacity'],
                       'paper_label': label_fill(fill['rgb'], clusters, fill['opacity'])})
    return result


def summary(cells):
    """Count every figure/column/label and preserve unmatched rows and unmapped cell IDs."""
    groups = defaultdict(Counter)
    unmatched = {}
    for cell in cells:
        groups[(cell['figure'], cell['column_header'])][cell['paper_label']] += 1
        if cell['row_prompt_id'] is None:
            unmatched[(cell['figure'], cell['row_index'])] = cell['row_prompt']
    labels = ('failure', 'partial', 'success', 'unmapped')
    return {'cells': len(cells), 'counts': [dict(figure=f, column=c, total=sum(counts.values()),
            **{label: counts[label] for label in labels}) for (f, c), counts in sorted(groups.items())],
            'unmatched_rows': [dict(figure=f, row=r, text=t) for (f, r), t in sorted(unmatched.items())],
            'unmapped_cells': [c['cell_id'] for c in cells if c['paper_label'] == 'unmapped']}


def summary_markdown(data):
    """Render counts and explicit extraction gaps as Markdown, without scoring conclusions."""
    lines = ['# Figures 9–11 extraction', '', '| Figure | Column | Failure | Partial | Success | '
             'Unmapped | Total |', '|---|---|---:|---:|---:|---:|---:|']
    for row in data['counts']:
        lines.append('| ' + ' | '.join(str(row[k]) for k in
                     ('figure', 'column', 'failure', 'partial', 'success', 'unmapped', 'total')) + ' |')
    lines += ['', f"Cells: {data['cells']}; unmatched rows: {len(data['unmatched_rows'])}; "
              f"unmapped cells: {len(data['unmapped_cells'])}."]
    lines.extend(f"- Unmatched Fig. {r['figure']} row {r['row']}: {r['text']}"
                 for r in data['unmatched_rows'])
    lines.extend(f'- Unmapped cell: {cell}' for cell in data['unmapped_cells'])
    return '\n'.join(lines) + '\n'


def extract(pdf, prompts, pages=(13, 14, 15), pages_dir=None):
    """Parse selected 1-based PDF pages and optionally render PNGs; return provenance and cells."""
    with pymupdf.open(pdf) as document:
        loaded = [(n, document[n - 1], fill_cells(document[n - 1])) for n in pages]
        clusters = color_clusters([f for _, _, fills in loaded for f in fills])
        cells, images = [], {}
        for number, page, fills in loaded:
            cells.extend(page_cells(page, number, fills, clusters, prompts))
            if pages_dir is not None:
                Path(pages_dir).mkdir(parents=True, exist_ok=True)
                path = Path(pages_dir) / f'page_{number}.png'
                page.get_pixmap(matrix=pymupdf.Matrix(2, 2), alpha=False).save(path)
                images[str(path)] = file_info(path)
    if len({c['cell_id'] for c in cells}) != len(cells):
        raise ValueError('Duplicate extracted cell IDs')
    return {'schema_version': 1, 'pdf': {'path': str(pdf), **file_info(pdf)},
            'pymupdf_version': pymupdf.VersionBind, 'pages': list(pages), 'page_pngs': images,
            'legend': PALETTE, 'color_tolerance': COLOR_TOLERANCE, 'fill_clusters': clusters,
            'text_policy': 'raw PDF strings retained; readable text joins whitespace, NFKC, '
            'and repairs end-of-line letter hyphenation; no OCR or completion inference',
            'cells': cells, 'summary': summary(cells)}


def main(argv=None):
    """Preview by default; --apply writes extracted JSON, summary and rendered page PNGs."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--pdf', type=Path, default=ROOT / 'references/papers/tinystories_2305.07759v2.pdf')
    parser.add_argument('--out', type=Path, default=REFS / 'paper_fig9_11_cells_v1.json')
    parser.add_argument('--summary', type=Path, default=ROOT / 'verify/P009/extraction_summary.md')
    parser.add_argument('--pages-dir', type=Path, default=ROOT / 'verify/P009/pages')
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args(argv)
    if not args.apply:
        print(json.dumps({'status': 'dry_run', 'pdf': str(args.pdf), 'out': str(args.out)}))
        return
    freeze = frozen_prompts(REFS)
    prompts = yaml.safe_load((REFS / 'fig9_11_prompts.yaml').read_text())
    data = extract(args.pdf, prompts, pages_dir=args.pages_dir)
    data['prompt_freeze'] = freeze
    write_json(args.out, data)
    with atomic_file(args.summary) as stream:
        stream.write(summary_markdown(data['summary']))
    print(json.dumps(data['summary'], ensure_ascii=False))


if __name__ == '__main__':
    main()
