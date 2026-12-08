"""Prepare a deterministic blinded paper pool for the unchanged dual judge harness."""

import argparse
import json
import random
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from tools.paper_figs.common import REFS, judge, private_pool  # noqa: E402
from tools.paper_figs.extract_fig9_11 import match_prompt  # noqa: E402

from tinystories.eval.generate import frozen_prompts  # noqa: E402
from tinystories.io_utils import config_hash, file_info, read_json, write_json  # noqa: E402


def pool_pairs(data, source, prompts, rubrics):
    """Whitelist public fields and retain cell/column/colour provenance only in the private key."""
    pairs, excluded, seen, headers = [], [], set(), {}
    for cell in data['cells']:
        prompt_id = cell['row_prompt_id']
        common = {'model_key': f"paper_column_{cell['column_index']:02d}",
                  'source_item_id': cell['cell_id'], 'prompt_id': prompt_id,
                  'source_file': str(source), 'column_header': cell['column_header'],
                  'column_index': cell['column_index'], 'figure': cell['figure'],
                  'page': cell['page'], 'bbox': cell['bbox'], 'fill_rgb': cell['fill_rgb'],
                  'paper_label': cell['paper_label'], 'seed': 661, 'task': 'e1',
                  'truncated': False, 'genuine_empty_generation': not cell['continuation'].strip()}
        previous = headers.setdefault(cell['column_index'], cell['column_header'])
        if previous != cell['column_header']:
            raise ValueError('Column headers differ between figures')
        if prompt_id is None:
            excluded.append(common | {'reason': 'unmatched_prompt', 'category': 'unmatched'})
            continue
        if (prompt_id not in prompts or match_prompt(cell['row_prompt'], cell['figure'],
                list(prompts.values())) != prompt_id):
            raise ValueError('Extracted prompt mapping differs from frozen normalized prefix')
        identity = (cell['column_header'], prompt_id)
        if identity in seen:
            raise ValueError('Duplicate paper column/prompt')
        seen.add(identity)
        prompt = prompts[prompt_id]
        public = {'prompt': prompt['text'], 'completion': cell['continuation'],
                  'category': prompt['category'], 'rubric': {k: rubrics[prompt_id][k]
                                                          for k in ('success', 'partial', 'failure')}}
        pairs.append((public, common))
    if not pairs:
        raise ValueError('No matched paper cells to judge')
    return pairs, excluded


def build_pool(cells_path, directory, seed=661):
    """Publish harness-compatible items/key via its publisher; immutable, hash-checked resume."""
    cells_path, directory = Path(cells_path), Path(directory)
    data = read_json(cells_path)
    freeze = frozen_prompts(REFS)
    if data.get('prompt_freeze') != freeze:
        raise ValueError('Extraction prompt freeze differs from current frozen assets')
    identity = {'cells': file_info(cells_path), 'prompts': freeze, 'seed': seed,
                'algorithm': 'paper_pool_v1'}
    manifest_path = directory / 'prepare_manifest.json'
    if manifest_path.exists():
        manifest = read_json(manifest_path)
        if manifest.get('paper_fingerprint') != config_hash(identity):
            raise ValueError('Paper preparation identity changed; choose a fresh directory')
        items = judge.load_items(directory, 'e1')
        private_pool(directory, 'e1', items)
        return items
    if directory.exists() and any(directory.iterdir()):
        raise ValueError('Nonempty unregistered pool; choose a fresh directory')
    prompts = {p['id']: p for p in yaml.safe_load((REFS / 'fig9_11_prompts.yaml').read_text())}
    rubrics = {p['id']: p for p in yaml.safe_load((REFS / 'rubrics_v1.yaml').read_text())}
    pairs, excluded = pool_pairs(data, cells_path, prompts, rubrics)
    random.Random(seed).shuffle(pairs)
    items = [dict(public, item_id=f'item_{i:06d}') for i, (public, _) in enumerate(pairs)]
    key = {item['item_id']: private for item, (_, private) in zip(items, pairs, strict=True)}
    # prepare() cannot ingest a paper subset: generation_input() requires all 54 E1 prompts
    # and a real generation manifest. Reuse only its unmodified publication contract.
    judge.publish_preparation(directory, 'e1', seed, [cells_path],
                              {str(cells_path): identity}, items, key, excluded, pairs)
    manifest = read_json(manifest_path)
    manifest.update(paper_inputs=identity, paper_fingerprint=config_hash(identity),
                    required_runtime={'agy': '1.5.4', 'claude': '2.1.321'},
                    pool_scope='new printed-text pool; no historical P005 judge requests')
    write_json(manifest_path, manifest)
    return items


def main(argv=None):
    """Preview by default; --apply prepares files only and never launches judges."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cells', type=Path, default=REFS / 'paper_fig9_11_cells_v1.json')
    parser.add_argument('--directory', type=Path, required=True)
    parser.add_argument('--seed', type=int, default=661)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args(argv)
    if not args.apply:
        print(json.dumps({'status': 'dry_run', 'directory': str(args.directory)}))
        return
    items = build_pool(args.cells, args.directory, args.seed)
    print(json.dumps({'count': len(items), 'directory': str(args.directory)}))


if __name__ == '__main__':
    main()
