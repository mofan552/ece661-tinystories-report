"""Frozen paper design and file-backed E1 inputs shared by the census and pool."""

import hashlib
import json
import re
from collections import Counter
from pathlib import Path

import yaml
from tools.paper_figs.common import REFS, ROOT
from tools.paper_figs.compare import column_mapping
from tools.paper_figs.matching import QUOTES

from tinystories.eval.decoding import decoding_parameters
from tinystories.eval.generate import frozen_prompts
from tinystories.eval.weights import checked_weights
from tinystories.io_utils import config_hash, file_info, read_json

SEEDS = range(661, 666)
CONFIGS = ('ref', 'deep_narrow', 'shallow_wide')
OWN = {f'exp-20261109-{config}-s{seed}': (config, seed) for config in CONFIGS for seed in SEEDS}
SETS = {'ascii': 'e1_paper_ascii', 'bos': 'e1_paper_ascii__bos', 'top10k': 'e1_paper_ascii__top10k'}
POOL = 'runs/eval-20261203-judge_e1_p013'


def text_hash(text):
    """Return the SHA-256 of literal UTF-8 completion bytes for cross-stage joins."""
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def prompt_group(text):
    """Classify the frozen input by the PDF quote characters it contains."""
    if any(c in text for c in '“”'):
        return 'opening_quote'
    return 'apostrophe_only' if text != text.translate(QUOTES) else 'ascii'


def add_inputs(parser):
    """Register paths to the deployed freeze, staged original rows and new rows."""
    parser.add_argument('--refs', type=Path, default=REFS)
    parser.add_argument('--released-root', type=Path, default=ROOT / 'runs/eval-20261109-generate-v2/outputs')
    parser.add_argument('--own-root', type=Path, default=ROOT / 'runs/eval-20261109-generate-ours/outputs')
    parser.add_argument('--new-root', type=Path, default=ROOT / 'runs/eval-20261203-p013-generate/outputs')


def load_panel(refs):
    """Return validated PDF prompts, mapped printed cells and frozen rubric fields."""
    paths = [refs / n for n in ('fig9_11_prompts.yaml', 'fig9_11_prompts_ascii_v1.yaml',
             'rubrics_v1.yaml', 'paper_fig_columns_v1.yaml', 'paper_fig9_11_cells_v1.json')]
    pdf, ascii_rows, rubrics = [yaml.safe_load(p.read_text()) for p in paths[:3]]
    ascii_freeze = refs / 'freeze_p013.json'
    if read_json(ascii_freeze)['files'].get(paths[1].name) != file_info(paths[1])['sha256']:
        raise ValueError('ASCII prompt asset checksum mismatch')
    if ascii_rows != [r | {'text': r['text'].translate(QUOTES)} for r in pdf]:
        raise ValueError('ASCII prompt freeze differs from registered translation')
    prompts = {r['id']: r for r in pdf}
    groups = Counter(prompt_group(r['text']) for r in prompts.values())
    if groups != {'ascii': 10, 'opening_quote': 12, 'apostrophe_only': 2} or len(pdf) != 24:
        raise ValueError('Expected registered 10/12/2 prompt partition')
    columns = {c: r['model'] for c, r in column_mapping(paths[3]).items()}
    if len(columns) != 8 or len(set(columns.values())) != 8 or None in columns.values():
        raise ValueError('Expected eight distinct mapped columns')
    data = read_json(paths[4])
    if data['prompt_freeze'] != frozen_prompts(refs):
        raise ValueError('Printed extraction uses a different freeze')
    cells = data['cells']
    coverage = {(c['column_header'], c['row_prompt_id']) for c in cells}
    if coverage != {(c, p) for c in columns for p in prompts} or len(cells) != len(coverage):
        raise ValueError('Incomplete or duplicate printed grid')
    lines = {}
    for line, text in enumerate(paths[4].read_text().split('\n'), 1):
        for key in re.findall(r'"cell_id"\s*:\s*"([^"]+)"', text):
            if key in lines:
                raise ValueError(f'Duplicate cell ID {key}')
            lines[key] = line
    if len(lines) != len(cells):
        raise ValueError('Printed cell IDs are incomplete or duplicated')
    for cell in cells:
        cell.update(source_file=str(paths[4]), source_line=lines[cell['cell_id']])
    return prompts, columns, cells, {r['id']: r for r in rubrics}, paths + [ascii_freeze]


def load_rows(path, model, arm, prompts, expected_commit=None, *, generation_variant=None):
    """Check manifest and row identities; retain literal text and physical JSONL line numbers."""
    manifest = read_json(path.parent / 'manifest.json')
    spec = manifest['inputs']
    if arm != 'pdf' and expected_commit is not None and spec.get('commit_sha') != expected_commit:
        raise ValueError(f'Generation commit differs from the deployed snapshot: {path}')
    if arm != 'pdf':
        checked_weights(manifest.get('model_weights'))
    entry = manifest['outputs'].get('e1')
    variant = spec.get('variant', {})
    wanted = generation_variant or dict(prompt_set='e1_paper' if arm == 'pdf_regenerated' else 'e1_paper_ascii',
                                        bos=arm == 'bos', vocab_mask='top10k' if arm == 'top10k' else 'full')
    if ((arm == 'pdf' and variant) or (arm != 'pdf' and any(variant.get(k) != v for k, v in wanted.items()))):
        raise ValueError(f'Decoding arm mismatch: {path}')
    if spec['decoding']['e1'] != decoding_parameters('e1'):
        raise ValueError(f'Expected frozen greedy E1 decoding: {path}')
    if (manifest['fingerprint'] != config_hash(spec) or spec['spec']['key'] != model
            or not entry or entry['status'] != 'done' or entry['file'] != file_info(path)):
        raise ValueError(f'Generation identity or checksum mismatch: {path}')
    rows = {}
    ids = []
    with path.open() as stream:
        for line, text in enumerate(stream, 1):
            row = json.loads(text)
            ids.append(row['item_id'])
            pid = row['prompt_id']
            if pid not in prompts and arm == 'pdf':
                continue
            if pid not in prompts or pid in rows:
                raise ValueError(f'Duplicate or foreign prompt at {path}:{line}')
            prompt = prompts[pid]
            expected = prompt['text'] if arm == 'pdf' or wanted['prompt_set'] == 'e1_paper' else prompt['text'].translate(QUOTES)
            if (row['prompt'] != expected or row['category'] != prompt['category']
                    or row['task'] != 'e1' or row['item_id'] != pid or row.get('exclusion')
                    or not isinstance(row.get('completion'), str)):
                raise ValueError(f'Invalid generation at {path}:{line}')
            rows[pid] = row | {'source_file': str(path), 'source_line': line}
    if (set(rows) != set(prompts) or ids != entry['expected_item_ids']
            or len(ids) != entry['count'] or len(set(ids)) != len(ids)):
        raise ValueError(f'Incomplete generation file: {path}')
    return rows, {k: spec[k] for k in ('model', 'prompts', 'tokenizer')}


def census_input_hashes(refs, panel_paths, rows):
    """Return logical-keyed file checksums for panel assets and verified generation files."""
    hashes = {f'refs/{Path(p).name}': file_info(p)
              for p in [*panel_paths, Path(refs) / 'freeze_v1.json']}
    for (model, arm), by_prompt in sorted(rows.items()):
        path = Path(next(iter(by_prompt.values()))['source_file'])
        hashes[f'generation/{model}/{arm}/e1.jsonl'] = file_info(path)
        hashes[f'generation/{model}/{arm}/manifest.json'] = file_info(path.with_name('manifest.json'))
    return hashes


def generations(args, columns, prompts, *, variants):
    """Index the original and registered ASCII generation files by model, arm and prompt."""
    result, paths = {}, []
    for model in (*columns.values(), *OWN):
        stored = args.own_root if model in OWN else args.released_root
        files = {'pdf': stored / model / 'e1.jsonl'}
        files['pdf_regenerated'] = args.new_root / model / 'e1_paper' / 'e1.jsonl'
        for arm, directory in SETS.items():
            if arm == 'ascii' or (variants and model not in OWN):
                files[arm] = args.new_root / model / directory / 'e1.jsonl'
        original = None
        for arm, path in files.items():
            result[model, arm], identity = load_rows(path, model, arm, prompts, getattr(args, 'commit_sha', None))
            if original is not None and identity != original:
                raise ValueError(f'Weights, tokenizer or prompt freeze changed for {model}/{arm}')
            original = identity
            paths.extend([path, path.parent / 'manifest.json'])
    return result, paths
