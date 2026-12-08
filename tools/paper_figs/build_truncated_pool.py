"""Build a blind matched-whitespace-length pool without generating or judging text."""

import argparse
import json
import random
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from tools.paper_figs.build_pool import pool_pairs  # noqa: E402
from tools.paper_figs.common import REFS, ROOT, judge, private_pool  # noqa: E402
from tools.paper_figs.compare import column_mapping  # noqa: E402
from tools.paper_figs.cuts import word_cut as truncate_text  # noqa: E402

from tinystories.eval.decoding import decoding_parameters  # noqa: E402
from tinystories.eval.generate import frozen_prompts  # noqa: E402
from tinystories.io_utils import config_hash, file_info, read_json, write_json  # noqa: E402


def load_generations(root, mappings):
    """Validate frozen greedy generation files; return indexed rows and hashed provenance."""
    rows, provenance = {}, {}
    for model in sorted({m['model'] for m in mappings.values() if m.get('model')}):
        path = Path(root) / model / 'e1.jsonl'
        values, source = judge.generation_input(path, 'e1')
        if read_json(path.parent / 'manifest.json')['inputs']['decoding']['e1'] != decoding_parameters('e1'):
            raise ValueError('Matched-length pool requires frozen greedy 64-token E1')
        provenance[str(path)] = {'file': file_info(path), 'source': source}
        for row in values:
            identity = (model, row['prompt_id'])
            if identity in rows:
                raise ValueError('Duplicate generation model/prompt')
            rows[identity] = row
    return rows, provenance


def matched_pairs(pairs, mappings, generations, root):
    """Replace printed spans by literal own prefixes; retain private paper and source identities."""
    result = []
    for public, private in pairs:
        mapping = mappings.get(private['column_header'], {})
        model = mapping.get('model')
        own = generations.get((model, private['prompt_id']))
        if own is None or own.get('exclusion'):
            raise ValueError(f'Missing/unavailable mapped generation: {private["source_item_id"]}')
        if own['prompt'] != public['prompt']:
            raise ValueError('Own prompt differs from printed-pool prompt')
        printed_count, own_count = len(public['completion'].split()), len(own['completion'].split())
        text = truncate_text(own['completion'], printed_count)
        counts = {'printed_tokens': printed_count, 'own_tokens': own_count,
                  'truncated_tokens': len(text.split()), 'shorter_than_printed': own_count < printed_count}
        metadata = private | counts | {'model_key': model, 'paper_cell_id': private['source_item_id'],
                   'own_source_item_id': own['item_id'], 'own_source_file': str(Path(root) / model / 'e1.jsonl'),
                   'naming_mismatch': mapping.get('mismatch'), 'mapping_note': mapping.get('note'),
                   'truncated': own_count > printed_count, 'genuine_empty_generation': not text.strip()}
        result.append((public | {'completion': text}, metadata))
    return result


def pool_inputs(cells_path, mapping_path, root):
    """Return frozen public/private pairs and all input identities for a new preparation."""
    data = read_json(cells_path)
    freeze = frozen_prompts(REFS)
    if data.get('prompt_freeze') != freeze:
        raise ValueError('Extraction prompt freeze differs from current assets')
    prompts = {p['id']: p for p in yaml.safe_load((REFS / 'fig9_11_prompts.yaml').read_text())}
    rubrics = {p['id']: p for p in yaml.safe_load((REFS / 'rubrics_v1.yaml').read_text())}
    pairs, excluded = pool_pairs(data, cells_path, prompts, rubrics)
    if excluded:
        raise ValueError('Matched-length pool requires every printed prompt to be matched')
    mappings = column_mapping(mapping_path)
    generations, provenance = load_generations(root, mappings)
    pairs = matched_pairs(pairs, mappings, generations, root)
    identity = {'cells': file_info(cells_path), 'mapping': file_info(mapping_path),
                'prompts': freeze, 'generations': provenance, 'seed': 661,
                'algorithm': 'matched_whitespace_literal_prefix_v1'}
    return pairs, identity, provenance


def build_pool(cells_path, mapping_path, root, directory, seed=661):
    """Publish unchanged judge schema at directory; hash-check immutable inputs on resume."""
    if seed != 661:
        raise ValueError('P010 pool seed is fixed at 661')
    cells_path, mapping_path, directory = Path(cells_path), Path(mapping_path), Path(directory)
    pairs, identity, provenance = pool_inputs(cells_path, mapping_path, root)
    manifest_path = directory / 'prepare_manifest.json'
    if manifest_path.exists():
        if read_json(manifest_path).get('truncated_fingerprint') != config_hash(identity):
            raise ValueError('Matched-length preparation identity changed; choose a fresh directory')
        items = judge.load_items(directory, 'e1')
        private_pool(directory, 'e1', items)
        return items
    if directory.exists() and any(directory.iterdir()):
        raise ValueError('Nonempty unregistered pool; choose a fresh directory')
    random.Random(seed).shuffle(pairs)
    items = [dict(public, item_id=f'item_{i:06d}') for i, (public, _) in enumerate(pairs)]
    key = {item['item_id']: private for item, (_, private) in zip(items, pairs, strict=True)}
    inputs = [cells_path, mapping_path, *map(Path, provenance)]
    judge.publish_preparation(directory, 'e1', seed, inputs, provenance, items, key, [], pairs)
    manifest = read_json(manifest_path)
    manifest.update(truncated_inputs=identity, truncated_fingerprint=config_hash(identity),
                    required_runtime={'agy': '1.5.4', 'claude': '2.1.321'},
                    pool_scope='P010 own greedy literal prefixes matched to printed whitespace lengths')
    write_json(manifest_path, manifest)
    return items


def main(argv=None):
    """Parse CLI arguments; preview by default and only publish files with --apply."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cells', type=Path, default=REFS / 'paper_fig9_11_cells_v1.json')
    parser.add_argument('--mapping', type=Path, default=REFS / 'paper_fig_columns_v1.yaml')
    parser.add_argument('--generations-root', type=Path, default=ROOT / 'runs/eval-20261109-generate-v2/outputs')
    parser.add_argument('--directory', type=Path, required=True)
    parser.add_argument('--seed', type=int, default=661)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args(argv)
    if not args.apply:
        print(json.dumps({'status': 'dry_run', 'directory': str(args.directory)}))
        return
    items = build_pool(args.cells, args.mapping, args.generations_root, args.directory, args.seed)
    print(json.dumps({'count': len(items), 'directory': str(args.directory)}))


if __name__ == '__main__':
    main()
