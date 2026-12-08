"""Archive comparisons for the five-beam extension."""

import csv
from collections import defaultdict

from tools.paper_figs.matching import RULES
from tools.paper_figs.p013_sweep_worker import MASK_SEMANTICS, extension_settings


def check_manifest(task, ids, plan, path):
    """Check every claimed setting against the frozen prompt lengths and extension axes."""
    vocabulary = plan['vocabulary']
    if task.get('vocabulary') != {k: vocabulary[k] for k in ('sha256', 'count')}:
        raise ValueError(f'Worker vocabulary mismatch: {path}')
    settings = {s.setting_id: s for s in extension_settings([task['stack']])}
    kwargs_by_id = task.get('generate_kwargs')
    if not isinstance(kwargs_by_id, dict) or ids != kwargs_by_id.keys() or ids - settings.keys():
        raise ValueError(f'Invalid generate_kwargs setting coverage: {path}')
    for sid in ids:
        setting, kwargs = settings[sid], kwargs_by_id[sid]
        budget = 64
        if setting.horizon == 'long':
            prompts = plan['prompts'][setting.prompt_set]['bos_off']
            budget = {pid: 512 - len(prefix) for pid, prefix in prompts.items()}
        if (not isinstance(kwargs, dict) or kwargs.get('early_stopping') is not setting.early_stopping
                or kwargs.get('num_beams') != 5 or kwargs.get('max_new_tokens') != budget):
            raise ValueError(f'Invalid generate_kwargs for {sid}: {path}')
        if setting.mask == 'top10k' and task.get('vocab_mask_semantics') != MASK_SEMANTICS:
            raise ValueError(f'Invalid vocab_mask_semantics for {sid}: {path}')


def compare_long(rows, cells, tokens, archived, tokenizer):
    """Compare one long-horizon column's token IDs and registered boundary flags."""
    if archived.keys() != tokens.keys():
        raise ValueError('Incomplete archived beam5_long prompt coverage')
    result = dict(compared=0, identical=0, boundary_differences=0)
    for row, cell in zip(rows, cells, strict=True):
        pid = row['prompt_id']
        ids = archived[pid]
        if not ids or not isinstance(ids, list) or any(type(t) is not int for t in ids):
            raise ValueError(f'Invalid archived beam5_long token IDs for {pid}')
        text = tokenizer.decode(ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)
        result['compared'] += 1
        result['identical'] += int(tokens[pid] == ids)
        result['boundary_differences'] += int(RULES['boundary'](cell['continuation'], text) != row['boundary'])
    return result


def archive_reference(path, setting_id):
    """Index boundary decisions in the named main-sweep reference setting."""
    rows = {}
    with path.open(encoding='utf-8', newline='') as stream:
        for row in csv.DictReader(stream):
            if row['setting_id'] != setting_id:
                continue
            cid = row['cell_id']
            if cid in rows or row['boundary'] not in ('0', '1'):
                raise ValueError(f'Invalid archived reference row: {cid}')
            rows[cid] = (row['column'], row['model'], row['prompt_id'], int(row['boundary']))
    return rows


def extension_summary(records, totals, summary, reference_path, long_counts):
    """Verify controls and pair each setting's outcomes with the archived ASCII reference."""
    control = summary['controls']['beam5_h64']
    expected = {s: dict(identical=192, compared=192) for s in ('ascii', 'pdf')}
    if control['by_prompt_set'] != expected or control['input_issues']:
        raise ValueError(f"beam5_h64 control: {control['identical']}/{control['compared']} identical; expected 384/384")
    reference = archive_reference(reference_path, summary['reference_setting'])
    if len(reference) != 192 or {s: r['compared'] for s, r in long_counts.items()} != dict(ascii=192, pdf=192):
        raise ValueError('Incomplete archived reference or long-horizon comparison')
    comparisons = defaultdict(lambda: dict(boundary_by_column={}, gained=[], lost=[]))
    for row in totals:
        if row['column'] in summary['columns']:
            comparisons[row['setting_id']]['boundary_by_column'][row['column']] = row['boundary']
    for row in records:
        cid = row['cell_id']
        identity = row['column'], row['model'], row['prompt_id']
        if cid not in reference or reference[cid][:3] != identity:
            raise ValueError(f'Archived reference identity mismatch: {cid}')
        if row['boundary'] != reference[cid][3]:
            comparisons[row['setting_id']]['gained' if row['boundary'] else 'lost'].append(cid)
    long_totals = {k: sum(counts[k] for counts in long_counts.values()) for k in long_counts['ascii']}
    summary.update(long_horizon_comparison=dict(**long_totals, by_prompt_set=long_counts),
                   comparisons_to_main_reference=comparisons)
