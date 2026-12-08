"""Select frozen required-evaluation summaries for report rendering, without inference."""

def required_evaluation_rows(own, released_prompts, released_quality, overlap, released_overlap,
                             *, one, value, conditions, labels):
    """Select saved evaluation summaries; return display rows and per-row sources.

    Args: five lists of aggregate CSV rows, carrying source identities.
    Returns: paired display/source lists; no raw-data or uncertainty estimation.
    """
    displayed, evidence = [], []
    for model in ['ref', 'deep_narrow', 'shallow_wide', 'released_8m', 'released_33m']:
        is_own = model in conditions
        selected, counts = [], []
        for panel, sizes in [('paper', [9, 9, 6]), ('new', [10, 10, 10])]:
            total = 0.
            for category, size in zip(['factual', 'reasoning', 'context_tracking'], sizes, strict=True):
                if is_own:
                    row = one(own, condition=model, metric=f'e1/{panel}/{category}/success_rate')
                    total += value(row) * size
                else:
                    row = one(released_prompts, model=model, panel=panel, category=category)
                    if int(row['scored_count']) != size:
                        raise ValueError('Incomplete released prompt panel')
                    total += int(row['successes'])
                selected.append(row)
            counts.append(f'{total:.1f}' if is_own else f'{int(total)}')
        quality = [one(own, condition=model, metric='c9/all/all/' + d) if is_own
                   else one(released_quality, model=model, metric='c9/all/all/' + d)
                   for d in ['grammar', 'consistency']]
        overlaps = []
        for track in ['train_original_v1', 'val']:
            metric = f'E2/{track}/greedy/14/membership/2/own_original/generation'
            overlaps.append(one(overlap, condition=model, metric=metric) if is_own
                            else one(released_overlap, model=model, metric=metric))
        selected += quality + overlaps
        if is_own and any(r['status'] != 'complete' or int(r['n']) != 5
                          or int(r['expected_n']) != 5 for r in selected):
            raise ValueError('Required evaluations need five complete seeds')
        label = dict(ref=r'$8\times256$', deep_narrow=r'$14\times224$',
                     shallow_wide=r'$4\times304$').get(model, labels[model])
        if not is_own:
            label = 'Released ' + label
        displayed.append([label, *counts, *[f"{value(r, 'mean' if is_own else 'value'):.3f}"
                                           for r in quality + overlaps]])
        evidence.append(selected)
    return displayed, evidence



def required_overlap_rows(summary, releases, absent, *, one):
    """Select four saved overlap measures with exact train/validation provenance.

    Args: saved condition means, release summaries, and sentinel-bin rows by track.
        one is the caller's strict unique-row selector.
    Returns: four display rows and their source rows; no newly estimated statistics.
    """
    definitions = [
        ('Ending precision', 14, 'own_original'),
        ('Neighbor similarity', 15, 'same_run_neighbours'),
        ('Absent 4-grams', 16, 'original_v1_train'),
        ('Nearest-story precision', 17, 'original_v1_train'),
    ]
    displayed, evidence = [], []
    for label, figure, corpus in definitions:
        cells, sources = [label], []
        for model in ['ref', 'deep_narrow', 'shallow_wide', 'released_33m']:
            values = []
            for track in ['train_original_v1', 'val']:
                own = model != 'released_33m'
                if figure == 16:
                    row = one(absent[track], condition=model, role='generation', bin_left='-10.0')
                    field = 'mean'
                else:
                    metric = f'E2/{track}/greedy/{figure}/membership/2/{corpus}/generation'
                    row = one(summary, condition=model, metric=metric) if own else one(
                        releases, model=model, metric=metric)
                    field = 'mean' if own else 'value'
                if own and (row['status'] != 'complete' or row['n'] != row['expected_n']
                            or row['n'] != '5'):
                    raise ValueError('Overlap requires five complete seeds per architecture/track')
                if not own and figure == 16 and row['n'] != '1':
                    raise ValueError('Released absence requires one checkpoint')
                values.append(f"{float(row[field]):.3f}")
                sources.append(dict(row, _field=field))
            cells.append(' / '.join(values))
        displayed.append(cells)
        evidence.append(sources)
    return displayed, evidence
