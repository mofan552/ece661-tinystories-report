"""Compare plain and Story-wrapped prompts against the printed shallow-model columns."""

import argparse
import csv
import io
import json
import os
from itertools import product
from pathlib import Path

import torch
import transformers
from tools.paper_figs import p013_beam_check as beam
from tools.paper_figs.common import REFS, ROOT
from tools.paper_figs.matching import RULES
from tools.paper_figs.p013_inputs import load_panel
from tools.paper_figs.p013_instruct_signature import publish, publish_json

from tinystories.eval.generate import DATA_CONFIG, REGISTRY, load_model, load_yaml
from tinystories.eval.overlap_io import require_duke
from tinystories.eval.paper_variants import ASCII_PROMPTS
from tinystories.eval.weights import resolved_weight_files
from tinystories.io_utils import read_json
from tinystories.paths import get_paths

RESULTS = ROOT / 'key-results/p013_repro_fix'
COLUMNS = {'released_1layer_21m': '21M 1 layer', 'released_2layers_33m': '33M 2 layers'}
WRAPPERS = {'none': '', 'story': 'Story: \n'}
DECODINGS = {'greedy_h64': 'greedy_h64_check', 'beam5_h64': 'beam5_h64'}


def panel(key):
    """Read the frozen panel. Args: model key. Returns: its 24 printed cells and both prompt sets."""
    prompts, columns, cells, _, _ = load_panel(REFS)
    column = COLUMNS[key]
    if columns[column] != key:
        raise ValueError(f'Printed column mapping changed for {key}')
    sets = dict(pdf={pid: row['text'] for pid, row in prompts.items()},
                ascii={row['id']: row['text'] for row in load_yaml(REFS / ASCII_PROMPTS)})
    return [cell for cell in cells if cell['column_header'] == column], sets


def verified_model(key):
    """Verify the binary before E1 loading. Args: model key. Returns: fp32 model and tokenizer."""
    spec = next(s for s in load_yaml(REGISTRY)['models'] if s['key'] == key)
    with (RESULTS / 'provenance/release_provenance.csv').open(newline='') as stream:
        pin, = [row for row in csv.DictReader(stream) if row['model'] == key]
    paths = get_paths()
    weights = resolved_weight_files(spec, paths)
    if (pin['repository'] != spec['name'] or pin['registry_revision'] != spec['revision']
            or len(weights) != 1 or weights[0]['file'] != 'pytorch_model.bin'
            or weights[0]['sha256'] != pin['pinned_sha256']):
        raise ValueError(f'Binary differs from pinned release provenance: {key}')
    model, tokenizer = load_model(spec, paths, load_yaml(DATA_CONFIG))
    if model._p005_weights != weights or model.dtype != torch.float32 or tokenizer.eos_token_id != 50256:
        raise ValueError(f'Loaded model, precision or EOS differs from the pinned setup: {key}')
    return model, tokenizer


def stored_ids(key, decoding, prompt_set, prompts):
    """Validate archived prompts. Args: model, decoding, set name and prompt texts. Returns: IDs by prompt."""
    path = RESULTS / 'beam_check/generations' / DECODINGS[decoding] / prompt_set / f'{key}.jsonl'
    with path.open() as stream:
        rows = [json.loads(line) for line in stream]
    if len(rows) != len(prompts) or {r['prompt_id']: r['prompt'] for r in rows} != prompts:
        raise ValueError(f'Archived prompt panel differs: {path}')
    return {r['prompt_id']: r['token_ids'] for r in rows}


def generate_cell(model, tokenizer, cell, prompt, wrapper, decoding):
    """Generate and score a continuation. Args: loaded model, tokenizer, cell, prompt and arms. Returns: row."""
    item = beam.prepare_item({'prompt': WRAPPERS[wrapper] + prompt}, tokenizer, 'e1', bos=False)
    if item.get('exclusion'):
        raise ValueError(f"{cell['cell_id']}: {item['exclusion']}")
    prefix = item['input_ids']
    kwargs = beam.generate_kwargs(DECODINGS[decoding], len(prefix), tokenizer.eos_token_id)
    generated = beam.generate_one(model, tokenizer, prefix, kwargs)
    flags = beam.match_flags(cell['continuation'], generated['completion'], wrapper, cell['cell_id'])
    return dict(cell_id=cell['cell_id'], prompt_id=cell['row_prompt_id'], column=cell['column_header'],
                wrapper=wrapper, decoding=decoding, **generated,
                **{name: flags[f'{name}_{wrapper}'] for name in RULES})


def score(key, out, sha):
    """Run one array element. Args: model key, fresh run root, code SHA. Returns: None."""
    cells, sets = panel(key)
    model, tokenizer = verified_model(key)
    rows, control = [], []
    for decoding, (name, prompts) in product(DECODINGS, sets.items()):
        stored = stored_ids(key, decoding, name, prompts)
        identical = 0
        for wrapper, cell in product(WRAPPERS, cells):
            pid = cell['row_prompt_id']
            row = generate_cell(model, tokenizer, cell, prompts[pid], wrapper, decoding)
            if wrapper == 'none':
                row['control_identical'] = row['token_ids'] == stored[pid]
                identical += row['control_identical']
            rows.append(dict(model=key, prompt_set=name, **row))
        control.append(dict(decoding=decoding, prompt_set=name, identical=identical, compared=len(cells)))
    publish_json(out / 'scores' / f'{key}.json', dict(
        model=key, commit_sha=sha, model_weights=model._p005_weights, torch=torch.__version__,
        transformers=transformers.__version__, gpu=torch.cuda.get_device_name(), cells=rows, control=control))


def paired_rows(key, records, expected_ids):
    """Pair each cell to its none control. Args: model key, scored rows and expected IDs. Returns: summaries."""
    groups = {(w, d, p): {} for w, d, p in product(WRAPPERS, DECODINGS, beam.PROMPT_SETS)}
    for row in records:
        arm = row['wrapper'], row['decoding'], row['prompt_set']
        cid = row['cell_id']
        if row['model'] != key or row['column'] != COLUMNS[key] or cid in groups[arm]:
            raise ValueError(f'Unexpected or repeated cell: {key}/{arm}/{cid}')
        groups[arm][cid] = row
    if any(group.keys() != expected_ids for group in groups.values()):
        raise ValueError(f'Incomplete cell panel for {key}')
    summaries = []
    for (wrapper, decoding, name), group in groups.items():
        base = groups['none', decoding, name]
        summary = dict(model=key, wrapper=wrapper, decoding=decoding, prompt_set=name, total=len(group))
        if wrapper == 'none':
            summary.update(identical=sum(r['control_identical'] for r in base.values()), compared=len(base))
        else:
            summary.update(identical=None, compared=None)
        for rule in RULES:
            summary[rule] = sum(row[rule] for row in group.values())
            gained, lost = [], []
            for cid, row in group.items():
                delta = row[rule] - base[cid][rule]
                row[f'{rule}_delta'] = delta
                if delta > 0:
                    gained.append(cid)
                elif delta < 0:
                    lost.append(cid)
            summary[f'{rule}_gained_ids'] = gained
            summary[f'{rule}_lost_ids'] = lost
        summaries.append(summary)
    return summaries


def publish_csv(path, rows):
    """Publish immutable CSV. Args: path and nonempty rows. Returns: None; list cells contain JSON."""
    stream = io.StringIO()
    fields = dict.fromkeys(k for row in rows for k in row)
    writer = csv.DictWriter(stream, fieldnames=fields)
    writer.writeheader()
    for row in rows:
        writer.writerow({k: json.dumps(v) if isinstance(v, list) else v for k, v in row.items()})
    publish(path, stream.getvalue().encode())


def aggregate(out, sha):
    """Validate both arrays and publish paired results. Args: run root and expected SHA. Returns: None."""
    summaries, records = [], []
    for key in COLUMNS:
        data = read_json(out / 'scores' / f'{key}.json')
        if (data['model'], data['commit_sha']) != (key, sha):
            raise ValueError(f'Model or code SHA mismatch: {key}')
        cells, _ = panel(key)
        summaries.extend(paired_rows(key, data['cells'], {c['cell_id'] for c in cells}))
        records.extend(data['cells'])
    publish_csv(out / 'cells.csv', records)
    publish_csv(out / 'summary.csv', summaries)
    publish_json(out / 'summary.json', dict(commit_sha=sha, wrappers=WRAPPERS, rows=summaries))


def main():
    """Dispatch allocated jobs. Args: CLI score or aggregate options. Returns: None."""
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    for name in ('score', 'aggregate'):
        cmd = commands.add_parser(name)
        cmd.add_argument('--out', required=True, type=Path)
        if name == 'score':
            cmd.add_argument('--index', required=True, type=int, choices=(1, 2))
    args = parser.parse_args()
    sha = os.environ['TS_GIT_SHA']
    require_duke(sha)
    if args.command == 'aggregate':
        aggregate(args.out, sha)
    else:
        if os.environ.get('HF_HUB_OFFLINE') != '1' or not torch.cuda.is_available():
            parser.error('score requires offline mode and an allocated GPU')
        score(list(COLUMNS)[args.index - 1], args.out, sha)


if __name__ == '__main__':
    main()
