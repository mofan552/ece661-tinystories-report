"""Compute the conditional five-beam rank diagnostic across BOS-off likelihood arms."""

import csv
import json
import math
from collections import defaultdict

from tools.paper_figs.common import ROOT, write_csv

from tinystories.io_utils import file_info, write_json

ARMS = tuple(f'ascii_B{i}_bos_off_full' for i in (1, 2, 3))
ALL_ARMS = tuple(f'{quotes}_B{i}_bos_off_{mask}' for quotes in ('as_printed', 'ascii')
                 for i in (1, 2, 3) for mask in ('full', 'top10k'))
MAIN_SWEEP_CELLS = ROOT / 'key-results/p013_repro_fix/decode_sweep/score/sweep_cells.csv'
STATUS = 'post hoc, exploratory, not registered'
JUSTIFICATION = (
    'With one EOS ID, ordinary five-beam search considers the top 2B = 10 candidates '
    'over all parent beams. Ten strictly better siblings in one parent already exclude '
    'its target token. The diagnostic flags max registered token rank >10 in each of '
    'the three ASCII separator arms. It assumes the scored prefix, tokenization and '
    'per-parent score ordering apply, including tie handling. Passing is necessary '
    'under those assumptions and does not establish that the sequence survives.'
)


def parse_arms(value):
    """Return an ordered tuple of distinct registered arm names from a CSV string or sequence."""
    if value is None:
        return ARMS
    names = value.split(',') if isinstance(value, str) else value
    arms = tuple(name.strip() for name in names)
    if not arms or len(set(arms)) != len(arms) or any(arm not in ALL_ARMS for arm in arms):
        raise ValueError('Expected a nonempty list of distinct registered BOS-off likelihood arms')
    return arms


def read_csv(path):
    """Yield header-keyed UTF-8 CSV rows from path."""
    with path.open(encoding='utf-8', newline='') as stream:
        yield from csv.DictReader(stream)


def flag(value):
    """Return the integer value of a CSV boolean or raise on an unknown encoding."""
    if value in ('True', '1'):
        return 1
    if value in ('False', '0'):
        return 0
    raise ValueError(f'Invalid boolean flag: {value!r}')


def printed_rank(row, masked):
    """Return the positive printed-token rank, or infinity for a documented mask exclusion."""
    in_mask = flag(row['in_mask']) if 'in_mask' in row else 1
    if masked and not in_mask and row['rank'] == '':
        return math.inf
    if not in_mask or not row['rank'] or int(row['rank']) < 1:
        raise ValueError(f"Invalid printed rank for {row['item_id']} at {row['position']}")
    return int(row['rank'])


def read_arm(path, baseline):
    """Read one likelihood arm and return first/max ranks and ordered offenders by beam cell."""
    groups = defaultdict(list)
    masked = path.parent.name.endswith('_top10k')
    for row in read_csv(path):
        if row['source'] != 'printed':
            continue
        cid = row['item_id']
        cell = baseline.get(cid)
        if not cell or (row['column'], row['prompt_id']) != (cell['column'], cell['prompt_id']):
            raise ValueError(f'Likelihood cell identity mismatch: {path}/{cid}')
        groups[cid].append(dict(position=int(row['position']), rank=printed_rank(row, masked),
                                token_id=int(row['token_id']), token_text=row['token_text']))
    if groups.keys() != baseline.keys():
        raise ValueError(f'Incomplete likelihood cell coverage: {path}')
    stats = {}
    for cid, tokens in groups.items():
        tokens.sort(key=lambda token: token['position'])
        if any(token['position'] != i for i, token in enumerate(tokens)):
            raise ValueError(f'Invalid registered token positions: {path}/{cid}')
        stats[cid] = dict(first_rank=tokens[0]['rank'], max_rank=max(t['rank'] for t in tokens),
                          above_10=[t for t in tokens if t['rank'] > 10])
    return stats


def ever_matched(path, baseline):
    """Return cells matched in any main-sweep setting, checking each setting's panel coverage."""
    coverage, matched = defaultdict(set), set()
    for row in read_csv(path):
        setting, cid = row['setting_id'], row['cell_id']
        cell = baseline.get(cid)
        if not cell or (row['column'], row['prompt_id']) != (cell['column'], cell['prompt_id']):
            raise ValueError(f'Main sweep cell identity mismatch: {setting}/{cid}')
        if cid in coverage[setting]:
            raise ValueError(f'Duplicate main sweep cell: {setting}/{cid}')
        coverage[setting].add(cid)
        if flag(row['boundary']):
            matched.add(cid)
    if not coverage or any(cells != baseline.keys() for cells in coverage.values()):
        raise ValueError('Incomplete main sweep cell coverage')
    return matched


def encode_offenders(tokens):
    """Serialize ordered offending token records using the string 'inf' for unreachable ranks."""
    values = [dict(t, rank='inf') if t['rank'] == math.inf else t for t in tokens]
    return json.dumps(values, ensure_ascii=False, allow_nan=False)


def cell_record(cell, stats, extended):
    """Return the CSV record and best maximum rank for one cell across the selected arms."""
    cid = cell['cell_id']
    best_arm = min(stats, key=lambda arm: stats[arm][cid]['max_rank'])
    best = stats[best_arm][cid]
    row = dict(cell_id=cid, column=cell['column'], prompt_id=cell['prompt_id'],
               boundary_beam5_h64_ascii=flag(cell['boundary_beam5_h64_ascii']),
               outside_five_beam_bound=best['max_rank'] > 10)
    for arm, indexed in stats.items():
        values = indexed[cid]
        row.update({f'{arm}_{k}': values[k] for k in ('first_rank', 'max_rank')})
        row[f'{arm}_above_10'] = encode_offenders(values['above_10'])
    if extended:
        row.update(best_arm=best_arm, best_arm_max_rank=best['max_rank'],
                   best_arm_above_10=row[f'{best_arm}_above_10'])
    return row, best['max_rank']


def column_counts(row, maximum, ever):
    """Return this cell's contributions to the legacy and (when requested) extended counters."""
    matched, flagged = row['boundary_beam5_h64_ascii'], row['outside_five_beam_bound']
    counts = dict(matched=matched, unmatched=1 - matched, unmatched_inside=int(not matched and not flagged),
                  unmatched_outside=int(not matched and flagged), unmatched_above_50=int(not matched and maximum > 50))
    if ever is not None:
        counts.update(flagged=int(flagged), flagged_above_50=int(maximum > 50),
                      matched_and_flagged=int(matched and flagged),
                      flagged_and_ever_matched=int(flagged and row['cell_id'] in ever))
    return counts


def rank_bound(args, out):
    """Write rank-bound diagnostics to staging dir out for args.beam_cells/likelihood_root/arms/sweep_cells."""
    arms = parse_arms(getattr(args, 'arms', None))
    extended = arms != ARMS
    cells = list(read_csv(args.beam_cells))
    baseline = {row['cell_id']: row for row in cells}
    if not cells or len(cells) != len(baseline):
        raise ValueError('Empty or duplicate beam cell IDs')
    paths = {arm: args.likelihood_root / arm / 'per_token.csv' for arm in arms}
    stats = {arm: read_arm(path, baseline) for arm, path in paths.items()}
    sweep_path = getattr(args, 'sweep_cells', None) or MAIN_SWEEP_CELLS
    ever = ever_matched(sweep_path, baseline) if extended else None
    records, columns = [], {}
    for cell in cells:
        row, maximum = cell_record(cell, stats, extended)
        records.append(row)
        counts = column_counts(row, maximum, ever)
        column = columns.setdefault(cell['column'], dict.fromkeys(counts, 0))
        for name, value in counts.items():
            column[name] += value
    summary = dict(status=STATUS, arms=arms, columns=columns, justification=JUSTIFICATION,
                   above_50_definition='max rank >50 in all three arms')
    if extended:
        summary.update(
            justification=('A cell is flagged when every selected arm has a printed-token rank above 10. '
                           'Exclusion from a vocabulary mask counts as infinite rank. The diagnostic '
                           'assumes the scored prefix, tokenization, ordering and tie handling apply.'),
            best_arm_tie_break='first arm in selected order', unreachable_rank='inf',
            above_50_definition='max rank >50 in every selected arm',
            per_token_sha256={arm: file_info(path)['sha256'] for arm, path in paths.items()},
            sweep_cells_sha256=file_info(sweep_path)['sha256'],
            totals={name: sum(col[name] for col in columns.values()) for name in counts})
    write_csv(out / 'rank_bound_cells.csv', records, list(records[0]))
    write_json(out / 'rank_bound_summary.json', summary)
