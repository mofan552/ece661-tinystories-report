"""Source-attributed filtering exposure metadata; absent raw reports remain explicit."""

from .io import read_json


def filtering_exposure(path):
    """Return raw per-subset token/duplicate statistics, or attributed facts with pending precision."""
    splits = [('train', None), ('train_topk', None)] + [
        (f'train_random_s{s}', s) for s in range(661, 666)]
    if path:
        report = read_json(path)
        return [{'split': name, 'seed': seed, 'status': 'complete' if name in report['splits'] else 'pending',
                 'source': str(path), **report['splits'].get(name, {})} for name, seed in splits]
    rows = []
    for name, seed in splits:
        rows.append({'split': name, 'seed': seed, 'status': 'pending: raw filter_report.json absent',
                     'tokens': 209767037 if name == 'train_topk' else None,
                     'duplicate_excess_fraction': .1444 if name != 'train' else None,
                     'source': 'notes/filtering/vocab_filtering_facts_v01.md F3-F4; attributed, rounded'})
    return rows
