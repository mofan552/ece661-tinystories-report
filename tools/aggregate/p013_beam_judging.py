"""Aggregate the registered five-beam comparison from a completed blinded panel."""

import argparse
import json
import math
import os
import random
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from tools.paper_figs.common import (  # noqa: E402
    LABELS,
    REFS,
    ROOT,
    judge,
    paired_statistics,
    write_csv,
)
from tools.paper_figs.p013_bindings import protocol_bindings  # noqa: E402
from tools.paper_figs.p013_inputs import load_panel, prompt_group  # noqa: E402
from tools.paper_figs.scored_pool import paired_label, scored_pool  # noqa: E402

# The shared pool module above sets up the judge harness import path.
# isort: split
from protocol import confusion_and_kappa  # noqa: E402
from reliability import interval  # noqa: E402

from tinystories.io_utils import file_info, read_json, write_json  # noqa: E402

SETS = ('pdf', 'ascii')
VARIANTS = ('full', 'word_cut')
GENERATED = tuple(product(('greedy', 'beam'), VARIANTS))
SLOTS = (*GENERATED, (None, 'printed'))
VIEWS = ('final', 'neon', 'sonnet', 'bound_lower', 'bound_upper')
CATEGORIES = ('all', 'factual', 'reasoning', 'context_tracking')
OUT = ROOT / 'key-results/p013_repro_fix/beam_judging'
TABLES = ('success_counts', 'paired_contrasts', 'agreement', 'reconciliation')
_PRIMARY_BINARIES = {
    'registered': dict(version='1.5.23', sha256='11b89f933b5657a42eb487f3ba20ede6520441989d89776a4a30a41ceb4b7744'),
    'used': dict(version='1.5.25', sha256='da2e790b0ee453a3ad5f2325afacc88d9fc1ff3136e377113ab2edaf15c3edb5'),
}
_SECONDARY_BINARY = dict(version='2.1.335', sha256='b76fab0438c7eecafb5461d11bec1fa038268f393795bed932f3b124bb12d27c')
CLIENT_BINARIES = {
    'primary': _PRIMARY_BINARIES,
    'secondary': dict(registered=_SECONDARY_BINARY, used=_SECONDARY_BINARY),
    'adjudicator': _PRIMARY_BINARIES,
}


def verify_manifest(manifest, preregistration, refs, registration):
    """Validate the panel, protocol and source hashes; return portable preparation metadata."""
    if manifest.get('panel', {}).get('name') != 'p013':
        raise ValueError('Unexpected pool panel')
    registration_hash = file_info(registration)['sha256']
    bindings = protocol_bindings(preregistration, refs)
    if manifest.get('protocol_sha256') != bindings | {'beam_judging/registration.md': registration_hash}:
        raise ValueError('Protocol hash mismatch')
    if not manifest.get('source_files'):
        raise ValueError('Missing source files')
    for name, info in manifest['source_files'].items():
        path = ROOT / name
        if not path.is_file() or file_info(path)['sha256'] != info.get('sha256'):
            raise ValueError(f'Source hash mismatch: {path.name}')
    return dict(registration_sha256=registration_hash, stage_files_count=len(manifest['stage_files']),
                commit_sha=manifest['commit_sha'], working_tree_dirty=manifest['beam_session']['working_tree_dirty'])


def expand_grid(key, columns, prompts):
    """Map every frozen cell, prompt set and presentation to exactly one non-repeat ID."""
    expected = {(c, p, s, d, v) for c, p, s in product(columns, prompts, SETS) for d, v in SLOTS}
    grid = {}
    for uid, item in key.items():
        if item['variant'] == 'repeat':
            continue
        pid = item['prompt_id']
        shared = pid in prompts and prompt_group(prompts[pid]['text']) == 'ascii'
        sets = SETS if shared else (item['prompt_set'],)
        if (shared != item['shared_ascii'] or shared and item['prompt_set'] != 'pdf'
                or not item['slots'] or pid not in prompts or item['category'] != prompts[pid]['category']):
            raise ValueError('Invalid prompt or presentation metadata')
        slots = [tuple(slot) for slot in item['slots']]
        if ((item['decoder'], item['variant']) not in slots
                or (None, 'printed') in slots and len(slots) != 1):
            raise ValueError('Invalid presentation alias')
        for s, (d, v) in product(sets, slots):
            position = (item['column'], pid, s, d, v)
            if position in grid or position not in expected:
                raise ValueError('Duplicate or foreign grid position')
            grid[position] = uid
    if grid.keys() != expected:
        raise ValueError('Incomplete presentation grid')
    return grid


def label_views(raters, panel, ids):
    """Extract five item-label maps, preserving terminal refusals and bounding adjudications."""
    roles = ('final', panel['primary'], panel['secondary'])
    if any(raters[role].keys() != set(ids) for role in roles):
        raise ValueError('Missing or foreign verdict IDs')
    views = {v: {u: paired_label(row) for u, row in raters[r].items()}
             for v, r in zip(VIEWS[:3], roles, strict=True)}
    for name, select in [('bound_lower', min), ('bound_upper', max)]:
        bounded = views['final'].copy()
        for uid, row in raters['final'].items():
            if row['resolution'] == 'adjudicated':
                bounded[uid] = select(views['neon'][uid], views['sonnet'][uid], key=LABELS.index)
        views[name] = bounded
    return views


def success_counts(grid, views, columns, prompts):
    """Count each logical presentation by view, column and category including all margins."""
    rows = []
    for view, labels in views.items():
        counts = defaultdict(Counter)
        for (column, pid, s, d, v), uid in grid.items():
            for c, cat in product((column, 'all'), (prompts[pid]['category'], 'all')):
                counts[s, d, v, c, cat][labels[uid]] += 1
        for s, (d, v), c, cat in product(SETS, SLOTS, (*columns, 'all'), CATEGORIES):
            n = counts[s, d, v, c, cat]
            rows.append(dict(view=view, prompt_set=s, decoder=d or 'printed', variant=v, column=c,
                             category=cat, successes=n['success'], partials=n['partial'],
                             failures=n['failure'], refused=n[None], defined=n.total()-n[None],
                             denominator=n.total()))
    return rows


def prompt_draws(prompts, seed=661, resamples=1000):
    """Return bootstrap prompt samples in stable ID order using the registered RNG."""
    population = sorted(prompts)
    rng = random.Random(seed)
    return [rng.choices(population, k=len(population)) for _ in range(resamples)]


def paired_contrast(pairs, prompts, draws):
    """Summarize (prompt, greedy, beam) pairs using the supplied full-panel bootstrap draws."""
    delta = dict.fromkeys(prompts, 0)
    greedy = beam = joint = gained = lost = 0
    for pid, left, right in pairs:
        if left is None or right is None:
            continue
        a, b = left == 'success', right == 'success'
        joint += 1
        greedy += a
        beam += b
        gained += b and not a
        lost += a and not b
        delta[pid] += b - a
    ci = interval([sum(delta[p] for p in sample) for sample in draws])
    plus = sum(d > 0 for d in delta.values())
    minus = sum(d < 0 for d in delta.values())
    n = plus + minus
    tail = sum(math.comb(n, k) for k in range(min(plus, minus) + 1))
    return dict(beam_successes=beam, greedy_successes=greedy, difference=beam-greedy,
                jointly_defined=joint, gained=gained, lost=lost, ci95_low=ci['lower'],
                ci95_high=ci['upper'], sign_test_p=min(1., 2*tail/2**n), nonzero_prompts=n)


def reading(rows):
    """Return the registered overall call and sign agreement across five view rows."""
    final = rows['final']
    call = 'not separated'
    if final['difference'] > 0 and final['ci95_low'] > 0:
        call = 'beam accepted more often'
    if final['difference'] < 0 and final['ci95_high'] < 0:
        call = 'greedy accepted more often'
    differences = [rows[v]['difference'] for v in VIEWS]
    return dict(call=call, sign_robust=len({(d > 0) - (d < 0) for d in differences}) == 1)


def contrast_table(grid, views, columns, prompts):
    """Compute contrasts per column and overall with common prompt draws across views."""
    draws = prompt_draws(prompts)
    rows = []
    for s, v, c in product(SETS, VARIANTS, (*columns, 'all')):
        subset = columns if c == 'all' else (c,)
        group = {}
        for view, labels in views.items():
            pairs = ((p, labels[grid[col, p, s, 'greedy', v]], labels[grid[col, p, s, 'beam', v]])
                     for p, col in product(prompts, subset))
            stats = paired_contrast(pairs, prompts, draws)
            group[view] = dict(view=view, prompt_set=s, variant=v, column=c, **stats,
                               call=None, sign_robust=None)
        if c == 'all':
            group['final'].update(reading(group))
        rows.extend(group.values())
    return rows


def agreement_stats(pairs, bootstrap=False):
    """Compute jointly defined ordinal agreement, optionally bootstrapping all scheduled prompts."""
    pairs = list(pairs)
    defined = [(p, a, b) for p, a, b in pairs if a is not None and b is not None]
    first, second = [a for _, a, _ in defined], [b for _, _, b in defined]
    stats = confusion_and_kappa(first, second, LABELS)
    n = len(defined)
    result = dict(denominator=len(pairs), n=n, refused=len(pairs)-n,
                  exact_agreement=sum(a == b for _, a, b in defined)/n if n else None,
                  weighted_kappa=stats['weighted_kappa'], ci95_low=None, ci95_high=None)
    if bootstrap:
        prompts = [p for p, _, _ in defined]
        scheduled = {p for p, _, _ in pairs}
        if set(prompts) == scheduled:
            ci = paired_statistics(first, second, prompts, LABELS)['ci95']['weighted_kappa']
        else:
            # Include fully refused prompt clusters in the sampling frame as empty clusters.
            by_prompt = defaultdict(list)
            for p, a, b in defined:
                by_prompt[p].append((a, b))
            kappas = []
            for draw in prompt_draws(scheduled):
                ratings = [pair for pid in draw for pair in by_prompt[pid]]
                a, b = zip(*ratings) if ratings else ([], [])
                kappas.append(confusion_and_kappa(a, b, LABELS)['weighted_kappa'])
            ci = interval(kappas)
        result.update(ci95_low=ci['lower'], ci95_high=ci['upper'])
    return result


def repeat_pairs(key, grid):
    """Return repeat/original pairs after checking each link against the shared greedy PDF slot."""
    pairs = []
    for uid, item in key.items():
        if item['variant'] != 'repeat':
            continue
        column, pid = item['column'], item['prompt_id']
        original = grid[column, pid, 'pdf', 'greedy', 'full']
        if (item['prompt_set'] != 'pdf' or item['repeat_of'] != original
                or original != grid[column, pid, 'ascii', 'greedy', 'full']):
            raise ValueError('Invalid repeat link')
        pairs.append((pid, uid, original))
    if len({original for _, _, original in pairs}) != len(pairs):
        raise ValueError('Duplicate repeat link')
    return pairs


def agreements(key, grid, views, cells, repeats, disputed):
    """Return printed-author, repeatability and independent-judge agreement records."""
    rows = []
    for view, labels in views.items():
        for s in SETS:
            pairs = [(c['row_prompt_id'], c['paper_label'],
                      labels[grid[c['column_header'], c['row_prompt_id'], s, None, 'printed']])
                     for c in cells]
            rows.append(dict(measure='author', view=view, prompt_set=s, **agreement_stats(pairs, True)))
        if view in VIEWS[:3]:
            pairs = [(p, labels[original], labels[u]) for p, u, original in repeats]
            rows.append(dict(measure='repeatability', view=view, prompt_set='pdf', **agreement_stats(pairs)))
    originals = {u for u, item in key.items() if item['variant'] != 'repeat'}
    pairs = [(key[u]['prompt_id'], views['neon'][u], views['sonnet'][u]) for u in originals]
    rows.append(dict(measure='pre_adjudication', view='neon_vs_sonnet', prompt_set='pooled',
                     adjudications=len(originals & disputed), **agreement_stats(pairs)))
    return rows


def reconciliation(key, repeats, pool, disputed):
    """Reconcile physical slots and unique ratings, and count recorded verdicts by judge."""
    generated = sum(len(k['slots']) for k in key.values() if k['variant'] in VARIANTS)
    printed = sum(k['variant'] == 'printed' for k in key.values())
    if (generated, printed, len(repeats), len(key)) != (1216, 304, 80, 1506):
        raise ValueError('Pool counts differ from the registered design')
    logical = generated + printed + len(repeats)
    counts = dict(generated_slots=generated, generated_unique=len(key)-printed-len(repeats),
                  printed_slots=printed, repeat_slots=len(repeats),
                  logical_slots=logical, judged_items=len(key), reused_ratings=logical-len(key),
                  adjudications=len(disputed), missing_verdicts=0)
    rows = [dict(metric=k, judge=None, value=v) for k, v in counts.items()]
    panel = pool['panel']
    for role in ('primary', 'secondary', 'adjudicator'):
        name = panel[role]
        if role == 'adjudicator':
            ratings = [pool['raters']['final'][u] for u in disputed]
        else:
            ratings = pool['raters'][name].values()
        rows.extend([dict(metric='verdicts', judge=name, value=len(ratings)),
                     dict(metric='refusals', judge=name, value=sum(paired_label(r) is None for r in ratings)),
                     dict(metric='missing_verdicts', judge=name, value=0)])
    return rows


def public_runtime(runtime):
    """Extract stored version strings and SHA-256 digests without exporting filesystem paths."""
    versions = {k: v for k, v in runtime.items() if k.endswith('_version') and isinstance(v, str)}
    if not versions:
        raise ValueError('Missing judge runtime version')
    for k, value in runtime.items():
        if k.endswith('sha256') and isinstance(value, str) and re.fullmatch('[0-9a-fA-F]{64}', value):
            versions[k] = value
    configs = runtime.get('configuration_files', {})
    if configs:
        versions['configuration_sha256'] = {Path(k).name: info['sha256'] for k, info in configs.items()
                                            if info is not None}
    return versions


def session_manifest(directory, pool, prepared, disputed):
    """Read checkpoint runtime metadata and return the portable manifest of the validated session."""
    runtimes = {}
    for role in ('primary', 'secondary', 'adjudicator'):
        name = pool['panel'][role]
        path = judge.verdict_path(directory, name, protocol='dual' if role == 'adjudicator' else None)
        if role == 'adjudicator' and not disputed and not path.exists():
            runtimes[name] = None
            continue
        checkpoint = read_json(path)
        if checkpoint.get('runtime_history'):
            raise ValueError(f'{role}: non-empty runtime_history')
        identity = checkpoint.get('identity')
        runtime = identity.get('runtime') if isinstance(identity, dict) else None
        field = 'claude_version' if role == 'secondary' else 'agy_version'
        version = runtime.get(field) if isinstance(runtime, dict) else None
        expected = CLIENT_BINARIES[role]['used']['version']
        if not isinstance(version, str) or not (version.startswith(expected) if role == 'secondary'
                                                else version == expected):
            raise ValueError(f'{role}: unexpected {field} {version!r}, expected {expected}')
        runtimes[name] = public_runtime(runtime)
    return dict(**prepared, pool=os.path.relpath(directory.resolve(), ROOT),
                prepare_manifest_sha256=file_info(directory / 'prepare_manifest.json')['sha256'],
                report_sha256=file_info(directory / 'report.json')['sha256'], items=len(pool['key']),
                panel=pool['panel'], judge_runtimes=runtimes,
                client_binaries=CLIENT_BINARIES,
                deviations=['key-results/p013_repro_fix/beam_judging/deviation_1_agy_binary_overwritten.md'],
                created_utc=datetime.now(timezone.utc).isoformat(),
                status='post hoc follow-up, registered before judging')


def aggregate(args):
    """Load a verified dual pool and frozen panel; return only aggregate statistics and provenance."""
    manifest = read_json(args.pool / 'prepare_manifest.json')
    prepared = verify_manifest(manifest, args.preregistration, args.refs, args.registration)
    pool = scored_pool(args.pool)
    prompts, columns, cells, _, _ = load_panel(args.refs)
    key = pool['key']
    grid = expand_grid(key, columns, prompts)
    views = label_views(pool['raters'], pool['panel'], key)
    repeats = repeat_pairs(key, grid)
    disputed = {u for u, r in pool['raters']['final'].items()
                if r['resolution'] in ('adjudicated', 'adjudicator_refused')}
    accounting = reconciliation(key, repeats, pool, disputed)
    contrasts = contrast_table(grid, views, columns, prompts)
    headline = [r for r in contrasts if r['view'] == 'final' and r['column'] in ('all', '33M 4 layers')]
    return dict(manifest=session_manifest(args.pool, pool, prepared, disputed), headline=headline,
                success_counts=success_counts(grid, views, columns, prompts), paired_contrasts=contrasts,
                agreement=agreements(key, grid, views, cells, repeats, disputed), reconciliation=accounting)


def main(argv=None):
    """Parse optional CLI arguments, print the headline, and atomically write files on apply."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--pool', type=Path, default=ROOT / 'runs/eval-20261206-judge_e1_p013_beam')
    parser.add_argument('--out', type=Path, default=OUT)
    parser.add_argument('--refs', type=Path, default=REFS)
    parser.add_argument('--registration', type=Path, default=OUT / 'registration.md')
    parser.add_argument('--preregistration', type=Path, default=OUT.parent / 'preregistration.md')
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args(argv)
    summary = aggregate(args)
    if args.apply:
        for table in TABLES:
            rows = summary[table]
            fields = dict.fromkeys(k for row in rows for k in row)
            write_csv(args.out / f'{table}.csv', rows, fields)
        write_json(args.out / 'summary.json', summary)
    print(json.dumps(summary['headline'], indent=2, allow_nan=False))


if __name__ == '__main__':
    main()
