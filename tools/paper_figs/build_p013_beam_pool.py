"""Build the registered blinded five-beam E1 pool from frozen completions."""

import argparse
import csv
import errno
import json
import re
import subprocess
import sys
from datetime import UTC, datetime
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from tools.paper_figs.common import REFS, ROOT, judge  # noqa: E402
from tools.paper_figs.cuts import word_cut  # noqa: E402
from tools.paper_figs.matching import QUOTES, boundary  # noqa: E402
from tools.paper_figs.p013_bindings import protocol_bindings, stage_files  # noqa: E402
from tools.paper_figs.p013_inputs import load_panel, prompt_group  # noqa: E402

from tinystories.io_utils import file_info, read_json, write_json  # noqa: E402

RESULTS = ROOT / 'key-results/p013_repro_fix'
CHECK = RESULTS / 'beam_check'
DIRECTORY = ROOT / 'runs/eval-20261206-judge_e1_p013_beam'
DECODERS = {'greedy': 'greedy_h64_check', 'beam': 'beam5_h64'}
SETS = ('pdf', 'ascii')
EXPECTED_BOUNDARY = {'greedy_pdf': 41, 'greedy_ascii': 51, 'beam_pdf': 67, 'beam_ascii': 113}
EXPECTED_COUNTS = dict(logical_slots=1600, judged_items=1506, generated_slots=1216,
                       generated_unique=1122, printed=304, repeats=80)


def source_path(path, root):
    """Return the POSIX source name of an input under the supplied repository root."""
    return (root / path).resolve().relative_to(root.resolve()).as_posix()


def prompt_text(prompt, prompt_set):
    """Return the registered presentation of the supplied PDF prompt."""
    return prompt['text'] if prompt_set == 'pdf' else prompt['text'].translate(QUOTES)


def load_generation(path, prompts, prompt_set, root):
    """Read one JSONL file and return validated rows by prompt with physical source lines."""
    rows = {}
    source = source_path(path, root)
    with path.open(encoding='utf-8') as stream:
        for line, raw in enumerate(stream, 1):
            row = json.loads(raw)
            pid = row.get('prompt_id') if isinstance(row, dict) else None
            if not isinstance(pid, str) or pid not in prompts or pid in rows:
                raise ValueError(f'Duplicate or unknown prompt ID at {source}:{line}')
            if row.get('prompt') != prompt_text(prompts[pid], prompt_set):
                raise ValueError(f'Wrong {prompt_set} prompt text at {source}:{line}')
            if not isinstance(row.get('completion'), str):
                raise ValueError(f'Expected string completion at {source}:{line}')
            rows[pid] = dict(completion=row['completion'], source_file=source, source_line=line)
    if rows.keys() != prompts.keys():
        raise ValueError(f'Missing prompt IDs in {source}: {sorted(prompts.keys() - rows.keys())}')
    return rows


def check_controls(path, cells):
    """Verify both greedy byte controls exactly once for every supplied cell."""
    expected = {cell['cell_id'] for cell in cells}
    seen = set()
    with path.open(encoding='utf-8', newline='') as stream:
        for row in csv.DictReader(stream):
            cid = row.get('cell_id')
            if cid not in expected or cid in seen:
                raise ValueError(f'Duplicate or unknown control cell: {cid}')
            for arm in SETS:
                field = f'greedy_bytes_equal_{arm}'
                if row.get(field) != '1':
                    raise ValueError(f'{field} must equal 1 for {cid}')
            seen.add(cid)
    if seen != expected:
        raise ValueError(f'Missing control cells: {sorted(expected - seen)}')


def check_generations(cells, columns, prompts, rows):
    """Validate shared completions and return the four recomputed boundary counts."""
    checks = dict.fromkeys(EXPECTED_BOUNDARY, 0)
    for cell in cells:
        pid = cell['row_prompt_id']
        model = columns[cell['column_header']]
        for decoder in DECODERS:
            pdf, ascii_row = (rows[model, decoder, arm][pid] for arm in SETS)
            if prompt_group(prompts[pid]['text']) == 'ascii' and pdf['completion'] != ascii_row['completion']:
                raise ValueError(f'Completions differ on unchanged prompt: {model}/{decoder}/{pid}')
            for arm, row in zip(SETS, (pdf, ascii_row), strict=True):
                checks[f'{decoder}_{arm}'] += boundary(cell['continuation'], row['completion'])
    if checks != EXPECTED_BOUNDARY:
        raise ValueError(f'Boundary mismatch: got {checks}, expected {EXPECTED_BOUNDARY}')
    return checks


def item_pair(public, common, decoder, variant, text, source):
    """Combine public text and source provenance for one separately graded presentation."""
    model_key = f"{common['base_model']}-{common['prompt_set']}-{decoder or 'printed'}-{variant}"
    key = common | dict(model_key=model_key, decoder=decoder, variant=variant,
                        slots=[[decoder, variant]], aliases=[], repeat_of=None, seed=None,
                        source_file=source['source_file'], source_line=source['source_line'],
                        truncated=variant == 'word_cut' and text != source['completion'],
                        genuine_empty_generation=not text.strip())
    return public | {'completion': text}, key


def arm_pairs(cell, model, prompt, rubric, rows, arm, group, root):
    """Return generated owners, a separate printed anchor and any repeat for one cell and set."""
    pid = cell['row_prompt_id']
    common = dict(task='e1', base_model=model, column=cell['column_header'], prompt_id=pid,
                  cell_id=cell['cell_id'], source_item_id=cell['cell_id'], prompt_group=group,
                  category=prompt['category'], prompt_set=arm, shared_ascii=group == 'ascii')
    public = dict(prompt=prompt_text(prompt, arm), category=prompt['category'],
                  rubric={k: rubric[k] for k in ('success', 'partial', 'failure')})
    printed = cell['continuation']
    n = len(printed.split())
    owners = {}
    for decoder in DECODERS:
        row = rows[model, decoder, arm][pid]
        full = row['completion']
        for variant, text in (('full', full), ('word_cut', word_cut(full, n))):
            if text in owners:
                owners[text][1]['slots'].append([decoder, variant])
            else:
                owners[text] = item_pair(public, common, decoder, variant, text, row)
    pairs = list(owners.values())
    source = cell | {'source_file': source_path(cell['source_file'], root)}
    anchor = printed if arm == 'pdf' else printed.translate(QUOTES)
    pairs.append(item_pair(public, common, None, 'printed', anchor, source))
    if common['shared_ascii']:
        original, key = pairs[0]
        pairs.append((original.copy(), key | dict(variant='repeat', slots=[['greedy', 'full']],
                                                  model_key=f'{model}-pdf-greedy-repeat')))
    return pairs


def pool_counts(pairs):
    """Count physical items and the logical slots represented by their private keys."""
    keys = [key for _, key in pairs]
    generated = [k for k in keys if k['variant'] in ('full', 'word_cut')]
    printed = sum(k['variant'] == 'printed' for k in keys)
    repeats = sum(k['variant'] == 'repeat' for k in keys)
    slots = sum(len(k['slots']) for k in generated)
    return dict(logical_slots=slots + printed + repeats, judged_items=len(keys),
                generated_slots=slots, generated_unique=len(generated), printed=printed, repeats=repeats)


def build_pool(refs, generation_root, beam_cells, *, root=ROOT):
    """Read the supplied frozen inputs and return validated pairs, paths, counts and checks."""
    prompts, columns, cells, rubrics, panel_paths = load_panel(refs)
    check_controls(beam_cells, cells)
    paths = [*panel_paths, beam_cells]
    rows = {}
    for model in columns.values():
        for decoder, folder in DECODERS.items():
            for arm in SETS:
                path = generation_root / folder / arm / f'{model}.jsonl'
                rows[model, decoder, arm] = load_generation(path, prompts, arm, root)
                paths.append(path)
    checks = check_generations(cells, columns, prompts, rows)
    pairs = []
    for cell in cells:
        pid = cell['row_prompt_id']
        group = prompt_group(prompts[pid]['text'])
        for arm in (('pdf',) if group == 'ascii' else SETS):
            pairs.extend(arm_pairs(cell, columns[cell['column_header']], prompts[pid],
                                   rubrics[pid], rows, arm, group, root))
    counts = pool_counts(pairs)
    if counts != EXPECTED_COUNTS:
        raise ValueError(f'Pool count mismatch: got {counts}, expected {EXPECTED_COUNTS}')
    return pairs, paths, counts, checks


def publish(directory, pairs, paths, checks, commit_sha, preregistration, registration, refs, *, root=ROOT):
    """Blind and atomically install a validated pool, binding its inputs and measurement snapshot."""
    if not re.fullmatch(r'[a-fA-F0-9]{40}', commit_sha or ''):
        raise ValueError('--apply requires a 40-hex --commit-sha')
    counts = pool_counts(pairs)
    if counts != EXPECTED_COUNTS or checks != EXPECTED_BOUNDARY:
        raise ValueError(f'Unregistered pool: {counts}, {checks}')
    if directory.resolve().is_relative_to(ROOT / 'runs') and directory.resolve() != DIRECTORY:
        raise ValueError('Use the registered beam pool directory')
    for name in ('rubrics_v1.yaml', 'calibration_v1.yaml'):
        if file_info(refs / name) != file_info(judge.REFS / name):
            raise ValueError(f'Judge and supplied reference assets differ: {name}')
    public, key = judge.blind_pairs(pairs, 661)
    originals = {(k['column'], k['prompt_id']): uid for uid, k in key.items()
                 if (k['prompt_set'], k['decoder'], k['variant']) == ('pdf', 'greedy', 'full')}
    for k in key.values():
        if k['variant'] == 'repeat':
            k['repeat_of'] = originals[k['column'], k['prompt_id']]
    digest = file_info(registration)['sha256']
    bindings = protocol_bindings(preregistration, refs) | {'beam_judging/registration.md': digest}
    dirty = subprocess.check_output(['git', '--no-optional-locks', 'status', '--porcelain'], cwd=root)
    session = dict(registration=source_path(registration, root), registration_sha256=digest,
                   counts=counts, boundary_checks=checks, working_tree_dirty=bool(dirty),
                   created_utc=datetime.now(UTC).isoformat())
    directory.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=directory.parent) as tmp:
        staged = Path(tmp) / 'pool'
        judge.publish_preparation(staged, 'e1', 661, [*paths, registration, preregistration], {},
                                  public, key, [], pairs, commit_sha=commit_sha,
                                  preregistration=preregistration, panel_name='p013')
        manifest = staged / 'prepare_manifest.json'
        write_json(manifest, read_json(manifest) | dict(protocol_sha256=bindings,
                   stage_files=stage_files(ROOT), beam_session=session))
        try:
            staged.rename(directory)
        except OSError as error:
            if error.errno in (errno.ENOTEMPTY, errno.EEXIST, errno.ENOTDIR):
                raise ValueError('Use a fresh or empty pool directory') from error
            raise


def main(argv=None):
    """Validate frozen inputs, optionally publish, and print one JSON summary for the supplied CLI args."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--refs', type=Path, default=REFS)
    parser.add_argument('--generation-root', type=Path, default=CHECK / 'generations')
    parser.add_argument('--beam-cells', type=Path, default=CHECK / 'beam_cells.csv')
    parser.add_argument('--registration', type=Path, default=RESULTS / 'beam_judging/registration.md')
    parser.add_argument('--preregistration', type=Path, default=RESULTS / 'preregistration.md')
    parser.add_argument('--directory', type=Path, default=DIRECTORY)
    parser.add_argument('--commit-sha')
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args(argv)
    pairs, paths, counts, checks = build_pool(args.refs, args.generation_root, args.beam_cells)
    if args.apply:
        publish(args.directory, pairs, paths, checks, args.commit_sha, args.preregistration,
                args.registration, args.refs)
    print(json.dumps(counts | dict(boundary_checks=checks, status='prepared' if args.apply else 'dry_run')))


if __name__ == '__main__':
    main()
