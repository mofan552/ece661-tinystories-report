"""Read-only validation of dual judge reports against their frozen pools and verdicts."""

from pathlib import Path

from tools.paper_figs.common import is_refused, judge, private_pool

from tinystories.eval.samples import json_rows
from tinystories.io_utils import file_info, read_json


def scored_pool(directory):
    """Recompute final labels without launching any CLI; reject incomplete or stale reports."""
    directory = Path(directory)
    items = judge.load_items(directory, 'e1')
    data, _ = private_pool(directory, 'e1', items)
    report = read_json(directory / 'report.json')
    if (report.get('protocol') != 'dual' or report.get('status') != 'complete'
            or report.get('task') != 'e1' or report.get('count') != len(items)):
        raise ValueError('Comparison requires a complete dual E1 report')
    panel_name = judge.registered_panel(directory) or 'v1'
    judges = judge.primary_judges(panel_name)
    adjudicator = judge.panel(panel_name)['adjudicator']
    if panel_name != 'v1' and (report.get('judge_ids') != list(judges)
                               or report.get('adjudicator_id') != adjudicator):
        raise ValueError('Dual report judge IDs differ from the frozen panel')
    first, second = [judge.read_verdicts(directory, name, items, 'e1') for name in judges]
    pending = [i for i in items if judge.needs_adjudication(
        first[i['item_id']], second[i['item_id']], 'e1')]
    third = judge.read_verdicts(directory, adjudicator, pending, 'e1', protocol='dual') if pending else {}
    rows = list(json_rows(directory / 'final.jsonl'))
    if len(rows) != len(items) or [r['item_id'] for r in rows] != [i['item_id'] for i in items]:
        raise ValueError('Final report item IDs/order/count mismatch')
    for item, row in zip(items, rows, strict=True):
        uid = item['item_id']
        result = judge.final_verdict(first[uid], second[uid], 'e1', third.get(uid))
        expected = {**data['key'][uid], **item, **result}
        for field in ('item_id', 'prompt', 'completion', 'category', 'model_key', 'prompt_id',
                      'source_item_id', 'label', 'status', 'resolution'):
            if row.get(field) != expected.get(field):
                raise ValueError(f'Stale final report field: {uid}/{field}')
    files = ['items.jsonl', 'key.json', 'prepare_manifest.json', 'report.json', 'final.jsonl']
    paths = [directory / p for p in files] + [judge.verdict_path(directory, j) for j in judges]
    if pending:
        paths.append(judge.verdict_path(directory, adjudicator, protocol='dual'))
    return {'panel': {'name': panel_name, **judge.panel(panel_name)}, 'items': items, 'key': data['key'], 'rows': rows, 'report': report,
            'raters': {'final': {r['item_id']: r for r in rows},
                       **dict(zip(judges, (first, second), strict=True))},
            'provenance': {str(p): file_info(p) for p in paths}}


def paired_label(verdict):
    """Return a comparable label or None for terminal provider refusals."""
    return None if is_refused(verdict) else verdict['label']
