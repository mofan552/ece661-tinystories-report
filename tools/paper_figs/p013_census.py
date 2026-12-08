"""Count registered prefix matches and unchanged-prompt byte comparisons on Duke."""

import argparse
import csv
import hashlib
import json
import math
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from tools.paper_figs.common import ROOT, write_csv  # noqa: E402
from tools.paper_figs.matching import QUOTES, RULES  # noqa: E402
from tools.paper_figs.p013_inputs import (  # noqa: E402
    OWN,
    SETS,
    add_inputs,
    census_input_hashes,
    generations,
    load_panel,
    prompt_group,
    text_hash,
)

from tinystories.io_utils import config_hash, file_info, read_json, write_json  # noqa: E402

BASELINE = {'strict': 21, 'quote_unified': 25}
HISTORICAL_INVENTORY = 'references/eval/census_61c2043_inventory.json'
HISTORICAL_COMMIT = '61c20434c2f6a13267eb866506b7b3a14ed4f7c4'
PREREGISTRATION = ROOT / 'key-results/p013_repro_fix/preregistration.md'
CENSUS_OUTPUTS = ('consistency_check.json', 'census_cells.csv', 'census_summary.csv',
                  'byte_identity.csv', 'pdf_regeneration.csv', 'sign_test.json', 'own_ascii.csv', 'typography_only.csv')


def check_monotone(record, arm):
    """Reject a cell whose more permissive rule loses a previously matched prefix."""
    if not record[f'strict_{arm}'] <= record[f'quote_unified_{arm}'] <= record[f'boundary_{arm}']:
        raise ValueError(f"Non-monotone prefix flags: {record['cell_id']}/{arm}")


def match_cells(cells, columns, prompts, rows):
    """Return one row per printed cell with its twelve registered prefix flags."""
    result = []
    for cell in cells:
        column, pid = cell['column_header'], cell['row_prompt_id']
        prompt = prompts[pid]['text']
        record = {'cell_id': cell['cell_id'], 'column': column, 'prompt_id': pid,
                  'prompt': prompt, 'prompt_group': prompt_group(prompt),
                  'printed_sha256': text_hash(cell['continuation']),
                  'printed_ascii_sha256': text_hash(cell['continuation'].translate(QUOTES))}
        for arm in ('pdf', *SETS):
            generated = rows[columns[column], arm][pid]['completion']
            record[f'{arm}_sha256'] = text_hash(generated)
            for name, rule in RULES.items():
                record[f'{name}_{arm}'] = int(rule(cell['continuation'], generated))
            check_monotone(record, arm)
        result.append(record)
    return result


def census_summary(cells):
    """Report totals, each group and each prompt with paired cell IDs and denominators."""
    panels = [('all', 'all', cells)]
    for field in ('prompt_group', 'prompt_id'):
        for value in sorted({r[field] for r in cells}):
            panels.append((field, value, [r for r in cells if r[field] == value]))
    output = []
    for level, value, panel in panels:
        for rule in RULES:
            for arm in ('pdf', *SETS):
                for base in (('pdf', 'ascii') if arm in ('bos', 'top10k') else ('pdf',)):
                    prior, current = (f'{rule}_{a}' for a in (base, arm))
                    gained = [r['cell_id'] for r in panel if r[current] > r[prior]]
                    lost = [r['cell_id'] for r in panel if r[current] < r[prior]]
                    changed = [r['cell_id'] for r in panel if r[f'{arm}_sha256'] != r[f'{base}_sha256']]
                    output.append({'level': level, 'panel': value, 'rule': rule, 'arm': arm,
                                   'baseline_arm': base, 'total': len(panel),
                                   'matched': sum(r[current] for r in panel),
                                   'gained': len(gained), 'lost': len(lost),
                                   'gained_ids': json.dumps(gained), 'lost_ids': json.dumps(lost),
                                   'changed_completions': len(changed), 'changed_completion_ids': json.dumps(changed)})
    return output


def sign_test(cells):
    """Compute the exact two-sided sign test for primary ASCII minus PDF, dropping ties."""
    changes = {}
    for r in cells:
        if r['prompt_group'] == 'opening_quote':
            pid = r['prompt_id']
            changes[pid] = changes.get(pid, 0) + r['boundary_ascii'] - r['boundary_pdf']
    plus = sum(v > 0 for v in changes.values())
    minus = sum(v < 0 for v in changes.values())
    n = plus + minus
    tail = sum(math.comb(n, i) for i in range(min(plus, minus) + 1))
    p = min(1.0, 2 * tail / 2**n)
    reading = 'underpowered' if n < 6 else 'not consistent'
    if n >= 6 and plus > minus and p < .05:
        reading = 'consistent'
    return {'unit': 'prompt', 'group': 'opening_quote', 'rule': 'boundary', 'delta': changes,
            'positive': plus, 'negative': minus, 'ties': len(changes) - n, 'non_tied': n,
            'bos': False, 'vocab_mask': 'full', 'two_sided_p': p, 'reading': reading}


def byte_identity(prompts, rows, arm='ascii'):
    """Compare stored UTF-8 bytes with plain PDF (all) or ASCII (unchanged) regeneration."""
    result = []
    for model, source in rows:
        if source != 'pdf':
            continue
        for pid, prompt in prompts.items():
            if arm == 'pdf_regenerated' or prompt_group(prompt['text']) == 'ascii':
                pdf, other = (rows[model, a][pid]['completion'] for a in ('pdf', arm))
                result.append({'model': model, 'prompt_id': pid, 'identical': int(pdf.encode() == other.encode()),
                               'pdf_sha256': text_hash(pdf), f'{arm}_sha256': text_hash(other)})
    return result


def typography_only(cells):
    """List every printed cell/arm where unifying the quote characters changes the match."""
    return [dict(cell_id=r['cell_id'], arm=arm) for r in cells for arm in ('pdf', *SETS)
            if r[f'strict_{arm}'] != r[f'quote_unified_{arm}']]


def own_ascii(prompts, generations):
    """Bind every own-model ASCII completion and enforce unchanged-prompt byte equality."""
    result = []
    for model in OWN:
        for pid, prompt in prompts.items():
            value = generations[model, 'ascii'][pid]['completion']
            if prompt_group(prompt['text']) == 'ascii' and value != generations[model, 'pdf'][pid]['completion']:
                raise ValueError(f'Own ASCII completion differs on unchanged prompt: {model}/{pid}')
            result.append(dict(model=model, prompt_id=pid, sha256=text_hash(value)))
    return result


def compare_census(out, previous, tables):
    """Compare every registered cell flag and completion hash, including missing or extra rows."""
    if out.resolve() == previous.resolve():
        raise ValueError('Census comparison requires a separate output directory')
    diff = []
    skipped = []
    for name, rows in tables.items():
        keys = ('cell_id',) if name == 'census_cells' else ('model', 'prompt_id')
        if name == 'own_ascii' and not (previous / 'own_ascii.csv').exists():
            skipped.append('own_ascii.csv')
            print('Census comparison: previous own_ascii.csv absent; no historical hashes to compare')
            continue
        with (previous / (name + '.csv')).open(newline='') as stream:
            old = list(csv.DictReader(stream))
        def index(records):
            """Index a table by its design identity and reject duplicate observations."""
            indexed = {tuple(r[k] for k in keys): {k: str(v) for k, v in r.items()} for r in records}
            if len(indexed) != len(records):
                raise ValueError(f'Duplicate census identities in {name}')
            return indexed
        left, right = index(old), index(rows)
        for key in sorted(left.keys() | right.keys()):
            before, after = left.get(key, {}), right.get(key, {})
            for field in sorted(before.keys() | after.keys()):
                if before.get(field) != after.get(field):
                    diff.append(dict(table=name, identity='/'.join(key), field=field,
                                     old=before.get(field), new=after.get(field)))
    write_csv(out / 'census_v1_v2_diff.csv', diff, ['table', 'identity', 'field', 'old', 'new'])
    if diff:
        raise ValueError(f'{len(diff)} differences from previous census; see census_v1_v2_diff.csv')
    return skipped


def comparison_source(previous):
    """Identify the previous census before writing any new publication."""
    path = previous / 'census_manifest.json'
    if not path.is_file():
        inventory_path = ROOT / HISTORICAL_INVENTORY
        if not previous.is_dir() or not inventory_path.is_file():
            raise ValueError(f'Previous census lacks census_manifest.json or a matching inventory: {previous}')
        raw = inventory_path.read_bytes()
        inventory = json.loads(raw)
        if inventory['commit_sha'] != HISTORICAL_COMMIT:
            raise ValueError('Invalid historical census inventory commit')
        files = inventory['files']
        if {entry.name for entry in previous.iterdir()} != set(files):
            raise ValueError(f'Historical census inventory file set mismatch: {previous}')
        for name, expected in files.items():
            entry = previous / name
            if not entry.is_file() or file_info(entry) != expected:
                raise ValueError(f'Historical census inventory content mismatch: {name}')
        return dict(kind='historical_inventory', inventory=HISTORICAL_INVENTORY,
                    inventory_sha256=hashlib.sha256(raw).hexdigest(),
                    commit_sha=inventory['commit_sha'], directory=str(previous))
    commit = read_json(path).get('commit_sha')
    if not re.fullmatch('[0-9a-f]{40}', commit or ''):
        raise ValueError('Invalid previous census commit')
    return dict(directory=str(previous.resolve()), commit_sha=commit, manifest_sha256=file_info(path)['sha256'])


def publish(out, cells, identity, regenerated, expected=BASELINE, *, metadata=None, own=None, previous=None):
    """Persist the baseline check and publish the census with a provenance manifest."""
    tables = dict(census_cells=cells, byte_identity=identity, pdf_regeneration=regenerated)
    if previous is not None:
        source = comparison_source(previous) if metadata is not None else None
        if own is not None:
            tables['own_ascii'] = own
        skipped = compare_census(out, previous, tables)
    observed = {rule: sum(r[f'{rule}_pdf'] for r in cells) for rule in RULES}
    check = {'expected': expected, 'observed': observed,
             'passed': all(observed[rule] == count for rule, count in expected.items())}
    write_json(out / 'consistency_check.json', check)
    if not check['passed']:
        raise ValueError(f'Stored prefix counts differ: {observed}')
    for name, rows in [('census_cells', cells), ('census_summary', census_summary(cells)),
                       ('byte_identity', identity), ('pdf_regeneration', regenerated)]:
        write_csv(out / f'{name}.csv', rows, list(rows[0]))
    write_json(out / 'sign_test.json', sign_test(cells))
    if metadata is not None:
        if own is None:
            raise ValueError('Own ASCII evidence is required')
        write_csv(out / 'own_ascii.csv', own, ['model', 'prompt_id', 'sha256'])
        write_csv(out / 'typography_only.csv', typography_only(cells), ['cell_id', 'arm'])
        outputs = (*CENSUS_OUTPUTS, 'census_v1_v2_diff.csv') if previous is not None else CENSUS_OUTPUTS
        if (not re.fullmatch('[0-9a-f]{40}', metadata.get('commit_sha') or '')
                or not re.fullmatch('[0-9a-f]{64}', metadata.get('preregistration_sha256') or '')
                or not isinstance(metadata.get('inputs'), dict) or not metadata['inputs']):
            raise ValueError('Census manifest requires commit_sha, preregistration_sha256 and inputs')
        identity_block = {'commit_sha': metadata['commit_sha'],
                          'preregistration_sha256': metadata['preregistration_sha256'],
                          'inputs': metadata['inputs']}
        if previous is not None:
            identity_block['comparison_source'] = source | {'skipped': skipped}
        manifest = {'schema_version': 1, 'status': 'done', **identity_block,
                    'fingerprint': config_hash(identity_block),
                    'outputs': {name: file_info(out / name) for name in outputs}}
        write_json(out / 'census_manifest.json', manifest)


def build(args):
    """Load complete inputs and write the census after verifying its original-arm gate."""
    commit_sha = getattr(args, 'commit_sha', None)
    if not re.fullmatch('[0-9a-f]{40}', commit_sha or ''):
        raise ValueError('Census build requires a 40-character commit SHA')
    preregistration = getattr(args, 'preregistration', PREREGISTRATION)
    prompts, columns, cells, _, panel_paths = load_panel(args.refs)
    rows, _ = generations(args, columns, prompts, variants=True)
    metadata = {'commit_sha': commit_sha,
                'preregistration_sha256': file_info(preregistration)['sha256'],
                'inputs': census_input_hashes(args.refs, panel_paths, rows)}
    publish(args.out, match_cells(cells, columns, prompts, rows), byte_identity(prompts, rows),
            byte_identity(prompts, rows, 'pdf_regenerated'), metadata=metadata, own=own_ascii(prompts, rows),
            previous=getattr(args, 'compare_to', None))


def main(argv=None):
    """Preview without loading inputs; apply the census inside a compute allocation."""
    parser = argparse.ArgumentParser(description=__doc__)
    add_inputs(parser)
    parser.add_argument('--compare-to', type=Path)
    parser.add_argument('--preregistration', type=Path, default=PREREGISTRATION)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args(argv)
    if args.apply:
        if args.compare_to is None:
            parser.error('--apply requires --compare-to')
        from tinystories.eval.overlap_io import require_duke

        args.commit_sha = os.environ.get('TS_GIT_SHA', '')
        require_duke(args.commit_sha)
        build(args)
    print(json.dumps({'out': str(args.out), 'status': 'complete' if args.apply else 'dry_run'}))


if __name__ == '__main__':
    main()
