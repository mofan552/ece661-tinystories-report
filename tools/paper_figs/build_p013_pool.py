"""Prepare one blinded E1 sensitivity session from stored generation files."""

import argparse
import json
import os
import re
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from tools.paper_figs.common import ROOT, judge  # noqa: E402
from tools.paper_figs.cuts import sentence_cut, word_cut  # noqa: E402
from tools.paper_figs.matching import QUOTES  # noqa: E402
from tools.paper_figs.p013_bindings import protocol_bindings, stage_files  # noqa: E402
from tools.paper_figs.p013_inputs import (  # noqa: E402
    OWN,
    POOL,
    add_inputs,
    generations,
    load_panel,
    prompt_group,
)

from tinystories.io_utils import file_info, read_json, write_json  # noqa: E402

REPEATS = 8 * 10
CROSSED = 8 * 14 * 2
COUNT = 8 * 4 * (24 + 14) + 15 * (24 + 14) + REPEATS + CROSSED
PREREGISTRATION = ROOT / 'key-results/p013_repro_fix/preregistration.md'


def arm_pairs(model, prompt, rubric, cell, row, arm, common):
    """Yield this arm's presentations, with identical generated cuts mapped to one private key."""
    full = row['completion']
    variants = {'full': full}
    if cell is not None:
        printed = cell['continuation']
        count = len(printed.split())
        variants.update(word_cut=word_cut(full, count), sentence_cut=sentence_cut(full, count),
                        printed=printed if arm == 'pdf' else printed.translate(QUOTES))
    generated = {}
    pairs = []
    for variant, text in variants.items():
        if variant != 'printed' and text in generated:
            generated[text]['aliases'].append(variant)
            continue
        source = cell if variant == 'printed' else row
        public = {'prompt': row['prompt'], 'category': prompt['category'], 'completion': text,
                  'rubric': {k: rubric[k] for k in ('success', 'partial', 'failure')}}
        key = common | {'model_key': f'{model}-{arm}-{variant}', 'arm': arm, 'variant': variant,
                        'generation_arm': arm, 'display_arm': arm, 'crossed': False,
                        'aliases': [], 'repeat_of': None, 'source_file': source['source_file'],
                        'source_line': source['source_line'], 'seed': row['seed'],
                        'source_item_id': source.get('cell_id', source.get('item_id')),
                        'truncated': row.get('truncated', False) if variant == 'full' else (
                            variant.endswith('_cut') and text != full),
                        'genuine_empty_generation': not text.strip()}
        if variant != 'printed':
            generated[text] = key
        pairs.append((public, key))
    return pairs


def model_pairs(model, column, prompt, rubric, cell, rows):
    """Yield public items and private provenance for one model and one paper prompt."""
    pid = prompt['id']
    group = prompt_group(prompt['text'])
    original, ascii_row = (rows[model, arm][pid] for arm in ('pdf', 'ascii'))
    shared = group == 'ascii'
    if shared and original['completion'] != ascii_row['completion']:
        raise ValueError(f'Cannot share different unchanged-prompt completions: {model}/{pid}')
    config, seed = OWN.get(model, (None, None))
    common = {'base_model': model, 'column': column, 'configuration': config, 'training_seed': seed,
              'prompt_group': group, 'prompt_id': pid, 'cell_id': cell['cell_id'] if cell else None,
              'task': 'e1', 'shared_ascii': shared}
    for arm, row in [('pdf', original), ('ascii', ascii_row)]:
        if shared and arm == 'ascii':
            continue
        for public, key in arm_pairs(model, prompt, rubric, cell, row, arm, common):
            if shared and key['variant'] != 'printed':
                key.update(shared_source_file=ascii_row['source_file'], shared_source_line=ascii_row['source_line'])
            yield public, key
            if not shared and cell is not None and key['variant'] == 'full':
                display, other = ('ascii', ascii_row) if arm == 'pdf' else ('pdf', original)
                if public['prompt'] == other['prompt']:
                    raise ValueError('Crossed and uncrossed prompts must differ')
                yield public | {'prompt': other['prompt']}, key | {
                    'model_key': f'{model}-{arm}-display-{display}-full', 'display_arm': display,
                    'crossed': True, 'aliases': []}
            if shared and cell is not None and key['variant'] == 'full':
                yield public, key | {'model_key': f'{model}-pdf-repeat', 'variant': 'repeat',
                                     'aliases': [], 'shared_ascii': False}


def pool_pairs(prompts, columns, cells, rubrics, rows, own=OWN):
    """Build deduplicated public/private pairs, including one separate repeat per eligible cell."""
    pairs = []
    for cell in cells:
        column, pid = cell['column_header'], cell['row_prompt_id']
        pairs.extend(model_pairs(columns[column], column, prompts[pid], rubrics[pid], cell, rows))
    for model in own:
        for pid, prompt in prompts.items():
            pairs.extend(model_pairs(model, None, prompt, rubrics[pid], None, rows))
    return pairs


def publish(paths, directory, pairs, commit_sha, preregistration, panel_name='p013', *, refs=None):
    """Blind physical items, link repeats to their full item IDs and atomically publish the pool."""
    if panel_name != 'p013':
        raise ValueError('P013 pool must use the addendum-2 panel p013')
    if not re.fullmatch('[0-9a-f]{40}', commit_sha or ''):
        raise ValueError('Invalid pool commit SHA')
    public, key = judge.blind_pairs(pairs, 661)
    originals = {(k['base_model'], k['prompt_id']): uid for uid, k in key.items()
                 if k['variant'] == 'full' and k['arm'] == 'pdf' and not k['crossed']}
    for k in key.values():
        if k['variant'] == 'repeat':
            k['repeat_of'] = originals[k['base_model'], k['prompt_id']]
    directory.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=directory.parent) as tmp:
        staged = Path(tmp) / 'pool'
        judge.publish_preparation(staged, 'e1', 661, [*paths, preregistration], {},
                                  public, key, [], pairs, commit_sha=commit_sha,
                                  preregistration=preregistration, panel_name=panel_name)
        manifest_path = staged / 'prepare_manifest.json'
        manifest = read_json(manifest_path)
        manifest['protocol_sha256'] = protocol_bindings(preregistration, refs or judge.REFS)
        manifest['stage_files'] = stage_files(ROOT)
        write_json(manifest_path, manifest)
        staged.rename(directory)


def main(argv=None):
    """Preview the registered count or prepare and print exact before/after counts."""
    parser = argparse.ArgumentParser(description=__doc__)
    add_inputs(parser)
    parser.add_argument('--directory', type=Path, default=ROOT / POOL)
    parser.add_argument('--panel', choices=('p013',), default='p013')
    parser.add_argument('--commit-sha', default=os.environ.get('TS_GIT_SHA'))
    parser.add_argument('--preregistration', type=Path, default=PREREGISTRATION)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args(argv)
    result = {'directory': str(args.directory), 'count_before_dedup': COUNT,
              'count_after_dedup': None, 'count': COUNT, 'status': 'dry_run'}
    if args.apply:
        if not re.fullmatch('[0-9a-f]{40}', args.commit_sha or ''):
            parser.error('--apply requires the full deployed commit SHA (--commit-sha or TS_GIT_SHA)')
        if args.directory.exists() and any(args.directory.iterdir()):
            raise ValueError('Use a fresh pool directory')
        prompts, columns, cells, rubrics, paths = load_panel(args.refs)
        for name in ('rubrics_v1.yaml', 'calibration_v1.yaml'):
            if file_info(args.refs / name) != file_info(judge.REFS / name):
                raise ValueError(f'Judge and supplied reference assets differ: {name}')
        rows, files = generations(args, columns, prompts, variants=False)
        for model in (*columns.values(), *OWN):
            original, rerun = rows[model, 'pdf'], rows[model, 'pdf_regenerated']
            if any(original[pid]['completion'] != rerun[pid]['completion'] for pid in prompts):
                raise ValueError(f'PDF rerun differs from historical graded text: {model}')
            rows[model, 'pdf'] = rerun
        pairs = pool_pairs(prompts, columns, cells, rubrics, rows)
        total = sum(1 + len(k['aliases']) for _, k in pairs)
        repeats = sum(k['variant'] == 'repeat' for _, k in pairs)
        if total != COUNT or repeats != REPEATS or sum(k['crossed'] for _, k in pairs) != CROSSED:
            raise ValueError(f'Expected {COUNT} items including {REPEATS} repeats, got {total} and {repeats}')
        publish(paths + files, args.directory, pairs, args.commit_sha, args.preregistration, args.panel, refs=args.refs)
        result.update(status='prepared', count_before_dedup=total, count_after_dedup=len(pairs), count=len(pairs))
    print(json.dumps(result))


if __name__ == '__main__':
    main()
