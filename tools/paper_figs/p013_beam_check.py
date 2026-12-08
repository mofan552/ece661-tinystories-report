"""Post hoc deterministic beam-search comparison for TinyStories Figures 9–11."""

import argparse
import csv
import json
import os
from pathlib import Path

import torch
from tools.paper_figs.common import REFS, ROOT, write_csv
from tools.paper_figs.matching import RULES
from tools.paper_figs.p013_census import check_monotone
from tools.paper_figs.p013_inputs import load_panel, load_rows, text_hash

from tinystories.eval.decoding import prepare_item
from tinystories.eval.generate import (
    DATA_CONFIG,
    REGISTRY,
    frozen_prompts,
    load_model,
    load_yaml,
    model_identity,
)
from tinystories.eval.overlap_io import require_duke
from tinystories.eval.paper_variants import ASCII_PROMPTS
from tinystories.eval.weights import checked_weights
from tinystories.io_utils import atomic_file, file_info, read_json, write_json
from tinystories.paths import get_paths

ARMS = ('beam5_h64', 'beam5_long', 'greedy_h64_check')
PROMPT_SETS = ('pdf', 'ascii')
CENSUS = ROOT / 'key-results/p013_repro_fix/census/census_cells.csv'
STATUS = "post hoc, not registered; prompted by the authors' public statement"
SOURCE = 'https://huggingface.co/roneneldan/TinyStories-33M/discussions/9'


def generate_kwargs(arm, prefix_length, eos):
    """Return HF scalar kwargs for the given arm, unpadded prefix length and EOS ID.

    Args: arm, prefix_length, eos describe one decoding arm, prompt token count and EOS ID.
    Returns: Scalar keyword arguments passed to Hugging Face generate.
    """
    if arm not in ARMS:
        raise ValueError(f'Unknown decoding arm: {arm}')
    budget = 512 - prefix_length if arm == 'beam5_long' else 64
    if prefix_length < 1 or budget < 1 or prefix_length + budget > 512:
        raise ValueError(f'Invalid prefix length for {arm}: {prefix_length}')
    return dict(do_sample=False, num_beams=1 if arm == 'greedy_h64_check' else 5,
                num_return_sequences=1, max_new_tokens=budget, eos_token_id=eos,
                pad_token_id=eos, length_penalty=1.0, early_stopping=False,
                repetition_penalty=1.0, no_repeat_ngram_size=0)


@torch.inference_mode()
def generate_one(model, tokenizer, prefix, kwargs):
    """Run model on one token prefix with kwargs and return decoded continuation fields.

    Args: model and tokenizer are loaded. prefix holds token IDs and kwargs sets decoding.
    Returns: Continuation text, generated IDs, length and EOS indicator.
    """
    input_ids = torch.tensor([prefix], dtype=torch.long, device=model.device)
    sequence = model.generate(input_ids=input_ids, attention_mask=torch.ones_like(input_ids), **kwargs)
    tokens = sequence[0, len(prefix):].tolist()
    return dict(token_ids=tokens, n_new_tokens=len(tokens), stopped_on_eos=tokens[-1] == kwargs['eos_token_id'],
                completion=tokenizer.decode(tokens, skip_special_tokens=True, clean_up_tokenization_spaces=False))


def read_baseline(path, cells):
    """Read census CSV at path and return unique baseline rows covering exactly cells.

    Args: path is the frozen CSV and cells is the validated printed grid.
    Returns: Frozen rows indexed by unique cell ID.
    """
    with path.open(encoding='utf-8', newline='') as stream:
        rows = list(csv.DictReader(stream))
    indexed = {row['cell_id']: row for row in rows}
    if len(rows) != len(indexed) or indexed.keys() != {cell['cell_id'] for cell in cells}:
        raise ValueError('Frozen census and printed panel have different cell IDs')
    return indexed


def frozen_controls(root, key, prompts):
    """Load one model key under the frozen root using PDF prompts; return rows and provenance.

    Args: root contains per-model directories, key selects one, and prompts holds the PDF freeze.
    Returns: Validated rows by prompt set and model, tokenizer, weights and file identities.
    """
    directory = root / key
    pdf = directory / 'e1.jsonl'
    sources = {'pdf': ('pdf', pdf) if pdf.exists() else
               ('pdf_regenerated', directory / 'e1_paper/e1.jsonl'),
               'ascii': ('ascii', directory / 'e1_paper_ascii/e1.jsonl')}
    rows, identities, files, weights = {}, {}, {}, {}
    for name, (variant, path) in sources.items():
        rows[name], identities[name] = load_rows(path, key, variant, prompts)
        manifest_path = path.with_name('manifest.json')
        manifest = read_json(manifest_path)
        if variant != 'pdf' or manifest.get('model_weights') is not None:
            weights[name] = checked_weights(manifest['model_weights'])
        files[name] = dict(file=str(path.relative_to(root)), manifest=file_info(manifest_path),
                           generation=file_info(path))
    if identities['pdf'] != identities['ascii']:
        raise ValueError(f'Greedy arms have different input identities: {key}')
    if 'pdf' in weights and weights['pdf'] != weights['ascii']:
        raise ValueError(f'Greedy arms have different weight files: {key}')
    return rows, dict(identity=identities['ascii'], model_weights=weights['ascii'], sources=files)


def match_flags(printed, completion, label, cell_id):
    """Return the three registered prefix flags for a labeled completion of one printed cell.

    Args: printed and completion are literal texts. label names the arm and cell_id identifies failures.
    Returns: Three integer flags keyed by rule and label.
    """
    flags = {f'{name}_{label}': int(rule(printed, completion)) for name, rule in RULES.items()}
    check_monotone({'cell_id': cell_id, **flags}, label)
    return flags


def baseline_record(cell, baseline, controls):
    """Bind one printed cell to its census baseline and frozen controls; return copied flags.

    Args: cell is a printed span, baseline its CSV row and controls its model’s stored rows.
    Returns: Cell identifiers and six copied greedy flags.
    """
    pid, column = cell['row_prompt_id'], cell['column_header']
    cid, printed = cell['cell_id'], cell['continuation']
    if (baseline['prompt_id'], baseline['column'], baseline['printed_sha256']) != (pid, column, text_hash(printed)):
        raise ValueError(f'Frozen census cell identity differs: {cid}')
    record = dict(cell_id=cid, prompt_id=pid, column=column)
    for name in PROMPT_SETS:
        completion = controls[name][pid]['completion']
        if baseline[f'{name}_sha256'] != text_hash(completion):
            raise ValueError(f'Frozen {name} completion differs from census: {cid}')
        for flag, computed in match_flags(printed, completion, name, cid).items():
            record[flag] = int(baseline[flag])
            if record[flag] != computed:
                raise ValueError(f'Frozen census flag differs: {cid}/{flag}')
    return record


def generate_panel(model, tokenizer, key, prompt_sets, out):
    """Generate both prompt sets for one loaded model key under out; return texts and exact call inputs.

    Args: model and tokenizer implement HF generation for key. prompt_sets maps sets to prompts.
        out is the output directory.
    Returns: Completion texts and JSON-serializable inputs for each generate call.
    """
    completions, calls = {}, {}
    for name, prompts in prompt_sets.items():
        calls[name] = {}
        for pid, prompt in prompts.items():
            item = prepare_item({'prompt': prompt}, tokenizer, 'e1', bos=False)
            if item.get('exclusion'):
                raise ValueError(f"Invalid {name}/{pid}: {item['exclusion']}")
            prefix = item['input_ids']
            calls[name][pid] = dict(input_ids=[prefix], attention_mask=[[1] * len(prefix)])
        for arm in ARMS:
            completions[arm, name] = {}
            path = out / 'generations' / arm / name / f'{key}.jsonl'
            with atomic_file(path) as stream:
                for pid, prompt in prompts.items():
                    call = calls[name][pid]
                    prefix = call['input_ids'][0]
                    kwargs = generate_kwargs(arm, len(prefix), tokenizer.eos_token_id)
                    call[arm] = kwargs
                    row = dict(prompt_id=pid, prompt=prompt, **generate_one(model, tokenizer, prefix, kwargs))
                    stream.write(json.dumps(row, ensure_ascii=False) + '\n')
                    completions[arm, name][pid] = row['completion']
    return completions, calls


def score_panel(cells, records, controls, completions):
    """Add arm flags to model cell records and return per-set byte mismatches against stored controls.

    Args: cells selects one column. records receives flags. controls and completions hold literal texts.
    Returns: One mismatch record per unequal prompt-set and cell pair.
    """
    mismatches = []
    for cell in cells:
        cid, pid = cell['cell_id'], cell['row_prompt_id']
        record = records[cid]
        for name in PROMPT_SETS:
            for arm in ARMS:
                text = completions[arm, name][pid]
                record.update(match_flags(cell['continuation'], text, f'{arm}_{name}', cid))
            stored = controls[name][pid]['completion']
            actual = completions['greedy_h64_check', name][pid]
            equal = actual.encode('utf-8') == stored.encode('utf-8')
            record[f'greedy_bytes_equal_{name}'] = int(equal)
            if not equal:
                mismatches.append(dict(cell_id=cid, prompt_set=name, stored_sha256=text_hash(stored),
                                       generated_sha256=text_hash(actual)))
    return mismatches


def summarize(records):
    """Return pooled and per-column paired counts and changed cell IDs from scored records.

    Args: records contains one scored record per printed cell.
    Returns: Counts and paired gains and losses for each arm, prompt set, rule and column scope.
    """
    panels = [('all', 'all', records)]
    for column in dict.fromkeys(row['column'] for row in records):
        panels.append(('column', column, [row for row in records if row['column'] == column]))
    result = []
    for level, panel, rows in panels:
        for arm in ARMS:
            for name in PROMPT_SETS:
                for rule in RULES:
                    old, new = f'{rule}_{name}', f'{rule}_{arm}_{name}'
                    gained = [r['cell_id'] for r in rows if r[new] > r[old]]
                    lost = [r['cell_id'] for r in rows if r[new] < r[old]]
                    result.append(dict(level=level, panel=panel, arm=arm, prompt_set=name, rule=rule,
                                       total=len(rows), matched=sum(r[new] for r in rows),
                                       greedy_matched=sum(r[old] for r in rows), gained=len(gained),
                                       lost=len(lost), gained_ids=gained, lost_ids=lost))
    return result


def publish(out, records, mismatches, manifest):
    """Write cell records, paired summaries and mismatch evidence under out; finish with manifest.

    Args: out is the destination. records, mismatches and manifest contain completed results.
    Returns: None. The manifest is written after all report files.
    """
    summary = summarize(records)
    write_csv(out / 'beam_cells.csv', records, list(records[0]))
    csv_rows = [row | {key: json.dumps(row[key]) for key in ('gained_ids', 'lost_ids')} for row in summary]
    write_csv(out / 'beam_summary.csv', csv_rows, list(summary[0]))
    comparisons = len(records) * len(PROMPT_SETS)
    control = dict(all_equal=not mismatches, compared=comparisons, identical=comparisons - len(mismatches),
                   mismatch_count=len(mismatches), mismatches=mismatches)
    write_json(out / 'beam_summary.json', dict(status=STATUS, source_url=SOURCE, totals=summary,
               greedy_control=control, editorial_cell='f10_r05_c03 contains the printed editorial omission '
               'marker ⟨. . .⟩ and is included verbatim in all applicable denominators.'))
    write_json(out / 'manifest.json', manifest)


def run_model(spec, frozen, prompts, out):
    """Check model spec against frozen identities, generate prompts under out, and return texts and provenance.

    Args: spec is the registry entry, frozen binds its controls, prompts holds both sets and out is the destination.
    Returns: Completion texts and model-specific generation provenance.
    """
    paths, data = get_paths(), load_yaml(DATA_CONFIG)
    identity = model_identity(spec, paths)
    if identity != frozen['identity']['model'] or frozen['identity']['prompts'] != frozen_prompts():
        raise ValueError(f"Frozen generation uses different weights or prompt freeze: {spec['key']}")
    model, tokenizer = load_model(spec, paths, data)
    weights = checked_weights(model._p005_weights)
    stored_tokenizer = frozen['identity']['tokenizer']
    source = {field: stored_tokenizer[field] for field in ('name', 'revision')}
    if weights != frozen['model_weights'] or tokenizer._p005_identity['tokenizer_source'] != source:
        raise ValueError(f"Frozen generation uses different weight files or tokenizer: {spec['key']}")
    texts, calls = generate_panel(model, tokenizer, spec['key'], prompts, out)
    return texts, dict(model=identity, model_weights=weights, tokenizer=tokenizer._p005_identity,
                       generation_config=model.generation_config.to_dict(), frozen_sources=frozen['sources'],
                       generate_kwargs=calls)


def execute(greedy_root, out, sha):
    """Read frozen controls from greedy_root and publish the GPU comparison under fresh out for sha.

    Args: greedy_root contains frozen model directories, out must be new and sha identifies the snapshot.
    Returns: None. Publishes the completed comparison on disk.
    """
    import transformers

    prompts, columns, cells, _, panel_files = load_panel(REFS)
    prompt_sets = dict(pdf={pid: row['text'] for pid, row in prompts.items()},
                       ascii={row['id']: row['text'] for row in load_yaml(REFS / ASCII_PROMPTS)})
    registry = {spec['key']: spec for spec in load_yaml(REGISTRY)['models']}
    baseline = read_baseline(CENSUS, cells)
    controls, sources, records = {}, {}, {}
    for key in columns.values():
        controls[key], sources[key] = frozen_controls(greedy_root, key, prompts)
    for cell in cells:
        cid = cell['cell_id']
        records[cid] = baseline_record(cell, baseline[cid], controls[columns[cell['column_header']]])
    manifest = dict(commit_sha=sha, status=STATUS, torch_version=torch.__version__,
                    transformers_version=transformers.__version__, census=file_info(CENSUS),
                    panel_files={path.name: file_info(path) for path in panel_files},
                    dtype='fp32', models={})
    out.mkdir(parents=True, exist_ok=False)
    mismatches = []
    for column, key in columns.items():
        texts, manifest['models'][key] = run_model(registry[key], sources[key], prompt_sets, out)
        selected = [c for c in cells if c['column_header'] == column]
        mismatches.extend(score_panel(selected, records, controls[key], texts))
    publish(out, list(records.values()), mismatches, manifest)


def main(argv=None):
    """Parse optional argv and return after a write-free preview or an offline Duke GPU run.

    Args: argv contains CLI arguments, or None to use the process arguments.
    Returns: None on success.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--greedy-root', type=Path, required=True, help='Frozen outputs directory containing model keys')
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args(argv)
    if os.path.lexists(args.out):
        parser.error('--out already exists')
    if not args.apply:
        print(json.dumps(dict(status='dry_run', arms=ARMS, prompt_sets=PROMPT_SETS, out=str(args.out))))
        return
    sha = os.environ.get('TS_GIT_SHA', '')
    require_duke(sha)
    from huggingface_hub.constants import HF_HUB_OFFLINE

    if os.environ.get('HF_HUB_OFFLINE') != '1' or not HF_HUB_OFFLINE or not torch.cuda.is_available():
        parser.error('--apply requires HF_HUB_OFFLINE=1 at startup and an allocated CUDA GPU')
    execute(args.greedy_root, args.out, sha)


if __name__ == '__main__':
    main()
