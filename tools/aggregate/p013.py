"""Duke aggregation of one registered paper-prompt sensitivity session."""

import argparse
import csv
import json
import math
import os
import re
import sys
from collections import defaultdict
from itertools import product
from pathlib import Path
from statistics import mean, median
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'code/main'))
from tools.aggregate import p013_reporting as reporting  # noqa: E402
from tools.aggregate.inference import describe, paired  # noqa: E402
from tools.aggregate.p013_markdown import public_cut_names, render  # noqa: E402
from tools.aggregate.p013_panel import control_reader, mask_archive, panel_contract, verify_span  # noqa: E402
from tools.aggregate.p013_session import (  # noqa: E402
    ARMS,
    FIRST_RUNS,
    VARIANTS,
    comparison_tables,
    historical_files,
    historical_index,
    join_first_session,
    judge_versions,
    presentations,
    transition_grid,
    verify_printed_and_cuts,
)
from tools.paper_figs.common import REFS, ROOT, judge, write_csv  # noqa: E402
from tools.paper_figs.matching import RULES  # noqa: E402
from tools.paper_figs.p013_bindings import protocol_bindings, stage_files  # noqa: E402
from tools.paper_figs.p013_census import (  # noqa: E402
    BASELINE,
    CENSUS_OUTPUTS,
    HISTORICAL_COMMIT,
    HISTORICAL_INVENTORY,
    byte_identity,
    census_summary,
    check_monotone,
    match_cells,
    own_ascii,
    sign_test,
    typography_only,
)
from tools.paper_figs.p013_inputs import (  # noqa: E402
    CONFIGS,
    OWN,
    SEEDS,
    census_input_hashes,
    generations,
    load_panel,
    prompt_group,
    text_hash,
)
from tools.paper_figs.release_provenance import (  # noqa: E402
    provenance as compute_provenance,
)
from tools.paper_figs.scored_pool import scored_pool  # noqa: E402

from tinystories.eval.weights import likelihood_model_weights  # noqa: E402
from tinystories.io_utils import atomic_file, config_hash, file_info, read_json, write_json  # noqa: E402

PREREGISTRATION = ROOT / 'key-results/p013_repro_fix/preregistration.md'
ARCH = {'ref': '8x256', 'deep_narrow': '14x224', 'shallow_wide': '4x304'}
REQUIRED_PROVENANCE_FIELDS = (
    'model', 'repository', 'commits', 'registry_revision', 'used_file', 'used_sha256',
    'pinned_matching_files', 'matches_pinned', 'first_revision', 'first_date', 'first_file',
    'first_sha256', 'matches_first', 'registry_sha256', 'history_sha256',
    'original_e1_manifest_sha256', 'followup_e1_manifest_sha256s',
)


def panels(rows):
    """Yield each model's complete paper panel followed by its category panels."""
    groups = defaultdict(list)
    for row in rows:
        for category in ('all', row['category']):
            groups[row['model'], category].append(row)
    return sorted(groups.items())


def counts(rows, field):
    """Count observed successes, defined labels and refusals against the design denominator."""
    scores = [r[field] for r in rows]
    refused = scores.count(None)
    return {'successes': scores.count('success'), 'denominator': len(scores),
            'defined': len(scores) - refused, 'refused': refused}


def released_table(rows):
    """Summarize printed and generated scores, explicitly identifying the printed comparator."""
    result = []
    for (model, category), panel in panels([r for r in rows if r['column']]):
        for arm, variant in product(ARMS, VARIANTS):
            joint = [r for r in panel if r[f'{variant}_{arm}'] is not None and r[f'full_{arm}'] is not None]
            delta = sum((r[f'{variant}_{arm}'] == 'success') - (r[f'full_{arm}'] == 'success') for r in joint)
            result.append({'model': model, 'column': panel[0]['column'], 'arm': arm,
                           'variant': variant, 'category': category,
                           'jointly_defined_with_full': len(joint), 'successes_minus_full_paired': delta,
                           'printed_reference_arm': arm if variant == 'printed' else '',
                           **counts(panel, f'{variant}_{arm}')})
    return result


def seed_contrast(config, reference, arm, panel, category, kind, left, right, denominator):
    """Return the matched seed differences and the registered five-pair confidence interval."""
    result = paired(left, right)
    fields = ('n', 'df', 'status', 'ci95_low', 'ci95_high', *(f'seed_{s}' for s in SEEDS))
    return {'configuration': ARCH[config], 'reference': reference, 'arm': arm, 'panel': panel,
            'category': category, 'contrast': kind, 'metric': 'success count', 'method': 'paired t',
            'denominator_per_seed': denominator, 'difference': result['mean'] if result['n'] == 5 else None,
            **{k: result[k] for k in fields}}


def own_tables(rows):
    """Summarize five paired seeds for the entire panel, changed prompts and their categories."""
    runs, summaries, contrasts = [], [], []
    groups = defaultdict(dict)
    own = [r for r in rows if not r['column']]
    for panel, subset in [('all', own), ('changed', [r for r in own if not r['shared_unchanged']])]:
        for (model, category), items in panels(subset):
            config, seed = OWN[model]
            for arm in ARMS:
                run = {'level': 'model', 'model': model, 'configuration': ARCH[config], 'seed': seed,
                       'arm': arm, 'category': category, 'panel': panel, **counts(items, f'full_{arm}')}
                runs.append(run)
                groups[config, arm, panel, category][seed] = run
    values = {}
    for (config, arm, panel, category), seeds in groups.items():
        if set(seeds) != set(SEEDS) or len({r['denominator'] for r in seeds.values()}) != 1:
            raise ValueError('Incomplete or unbalanced training-seed panel')
        complete = {s: r['successes'] for s, r in seeds.items() if not r['refused']}
        values[config, arm, panel, category] = complete
        summary = describe(complete)
        if len(complete) != 5:
            summary.update(mean=None, sd=None)
        summaries.append({'level': 'configuration_mean', 'configuration': ARCH[config],
                          'arm': arm, 'category': category, 'panel': panel, **summary,
                          'successes': summary['mean'],
                          **{k: mean(r[k] for r in seeds.values()) for k in ('denominator', 'defined', 'refused')}})
    for (config, arm, panel, category), seeds in values.items():
        denom = groups[config, arm, panel, category][SEEDS[0]]['denominator']
        if config != CONFIGS[0]:
            contrasts.append(seed_contrast(config, ARCH['ref'], arm, panel, category,
                             'configuration_minus_reference', seeds, values['ref', arm, panel, category], denom))
        if arm == 'ascii':
            contrasts.append(seed_contrast(config, 'pdf', 'ascii_minus_pdf', panel, category,
                             'ascii_minus_pdf', seeds, values[config, 'pdf', panel, category], denom))
    return runs + summaries, contrasts


def reliability_rows(pool):
    """Compute primary reliability on distinct items and label the full-session sensitivity."""
    from tools.judge.reliability import reliability_report

    items, key = pool['items'], pool['key']
    unique = [item for item in items if key[item['item_id']]['repeat_of'] is None]
    if len(unique) != len(items) - 80:
        raise ValueError('Expected exactly 80 repeat items')
    first, second = (pool['raters'][j] for j in (pool['panel']['primary'], pool['panel']['secondary']))
    stats = reliability_report(unique, key, first, second, 'e1')
    stats['selected_count'] = len(unique)
    main = reliability_groups(stats, len(items) - 80)
    full = reliability_groups(pool['report']['reliability'], len(items))[0]
    return [r | {'panel': 'excluding repeats'} for r in main] + [full | {'panel': 'including repeats'}]


def reliability_groups(stats, count):
    """Export the existing full-pool, pre-adjudication reliability by cohort and category."""
    if (not stats['computed_before_adjudication'] or stats['selected_count'] != count
            or stats['count'] + stats['refused_count'] != count):
        raise ValueError('Reliability coverage differs from the blinded pool')
    groups = [('all', 'all', stats['overall'])]
    groups.extend(('all', cat, v) for cat, v in stats['by_category'].items())
    groups.extend((cohort, 'all', v) for cohort, v in stats['by_cohort'].items())
    groups.extend((cohort, cat, v) for cohort, by_cat in stats['by_cohort_category'].items()
                  for cat, v in by_cat.items())
    return [{'cohort': cohort, 'category': cat, **v} for cohort, cat, v in groups]


def csv_rows(path):
    """Read a required nonempty UTF-8 CSV."""
    with path.open(newline='') as stream:
        rows = list(csv.DictReader(stream))
    if not rows:
        raise ValueError(f'Empty table {path}')
    return rows


def read_byte_grid(path, models, prompts, comparison):
    """Check that all scheduled comparisons appear once and agree with the saved hashes."""
    rows = csv_rows(path)
    expected = set(product(models, prompts))
    if len(rows) != len(expected) or {(r['model'], r['prompt_id']) for r in rows} != expected:
        raise ValueError(f'Byte identity coverage mismatch: {path}')
    for row in rows:
        equal = row['pdf_sha256'] == row[f'{comparison}_sha256']
        if row['identical'] != str(int(equal)):
            raise ValueError(f'Byte identity flag disagrees with hashes: {path}')
    return rows


def verify_census_manifest(root, expected_inputs, commit_sha, preregistration_sha256):
    """Verify census commit, preregistration hash, input manifest and published output hashes."""
    manifest = read_json(root / 'census_manifest.json')
    source = manifest.get('comparison_source') or {}
    if not source.get('directory') or source.get('skipped') not in ([], ['own_ascii.csv']):
        raise ValueError('Census manifest lacks valid comparison source provenance')
    if source.get('kind') == 'historical_inventory':
        if (source.get('inventory') != HISTORICAL_INVENTORY or source.get('commit_sha') != HISTORICAL_COMMIT
                or source['skipped'] != ['own_ascii.csv']
                or source.get('inventory_sha256') != file_info(ROOT / HISTORICAL_INVENTORY)['sha256']):
            raise ValueError('Historical census inventory provenance mismatch')
    elif ('kind' in source or not re.fullmatch('[0-9a-f]{40}', source.get('commit_sha', ''))
            or not re.fullmatch('[0-9a-f]{64}', source.get('manifest_sha256', ''))):
        raise ValueError('Census manifest lacks valid comparison source provenance')
    identity = {'commit_sha': commit_sha, 'preregistration_sha256': preregistration_sha256,
                'inputs': expected_inputs, 'comparison_source': source}
    if (manifest.get('status') != 'done' or manifest.get('commit_sha') != commit_sha
            or manifest.get('preregistration_sha256') != preregistration_sha256
            or manifest.get('inputs') != expected_inputs
            or manifest.get('fingerprint') != config_hash(identity)):
        raise ValueError('Census manifest provenance mismatch')
    outputs = manifest.get('outputs', {})
    if set(outputs) != {*CENSUS_OUTPUTS, 'census_v1_v2_diff.csv'}:
        raise ValueError('Census manifest outputs incomplete')
    diff = root / 'census_v1_v2_diff.csv'
    with diff.open(newline='') as stream:
        if list(csv.reader(stream)) != [['table', 'identity', 'field', 'old', 'new']]:
            raise ValueError('Census v1/v2 comparison is unbound or contains differences')
    for name, expected in outputs.items():
        if file_info(root / name) != expected:
            raise ValueError(f'Census output hash mismatch: {name}')
    return manifest


def census_byte_tables(root, columns, prompts, rows):
    """Recompute the original-to-rerun and unchanged-prompt hash grids."""
    models = (*OWN, *columns.values())
    unchanged = [p for p, r in prompts.items() if prompt_group(r['text']) == 'ascii']
    byte_rows = read_byte_grid(root / 'byte_identity.csv', models, unchanged, 'ascii')
    expected_bytes = [{k: str(v) for k, v in r.items()} for r in byte_identity(prompts, rows)]
    if sorted(byte_rows, key=lambda r: (r['model'], r['prompt_id'])) != sorted(
            expected_bytes, key=lambda r: (r['model'], r['prompt_id'])):
        raise ValueError('Saved byte identity disagrees with verified generation rows')
    regenerated = read_byte_grid(root / 'pdf_regeneration.csv', models, prompts, 'pdf_regenerated')
    expected_regen = [{k: str(v) for k, v in r.items()}
                      for r in byte_identity(prompts, rows, 'pdf_regenerated')]
    if sorted(regenerated, key=lambda r: (r['model'], r['prompt_id'])) != sorted(
            expected_regen, key=lambda r: (r['model'], r['prompt_id'])):
        raise ValueError('Saved PDF regeneration table disagrees with verified generation rows')
    return byte_rows, regenerated


def read_census(root, cells, columns, prompts, *, rows, expected_inputs, commit_sha,
                preregistration_sha256):
    """Verify census provenance, recompute all flags from verified generations, and validate tests."""
    manifest = verify_census_manifest(root, expected_inputs, commit_sha, preregistration_sha256)
    check = read_json(root / 'consistency_check.json')
    table = csv_rows(root / 'census_cells.csv')
    cell_ids = {r['cell_id']: (r['column_header'], r['row_prompt_id']) for r in cells}
    if len(table) != len(cell_ids) or {r['cell_id'] for r in table} != set(cell_ids):
        raise ValueError('Census cell coverage mismatch')
    for r in table:
        col, pid = cell_ids[r['cell_id']]
        if ((r['column'], r['prompt_id']) != (col, pid) or r['prompt'] != prompts[pid]['text']
                or r['prompt_group'] != prompt_group(r['prompt'])):
            raise ValueError('Census cell mapping mismatch')
        for arm in ('pdf', 'ascii', 'bos', 'top10k'):
            for rule in RULES:
                key = f'{rule}_{arm}'
                if r[key] not in ('0', '1'):
                    raise ValueError(f'Invalid match flag {key}')
                r[key] = int(r[key])
            check_monotone(r, arm)
    recomputed = match_cells(cells, columns, prompts, rows)
    if table != recomputed:
        raise ValueError('Saved census flags disagree with verified generation rows')
    observed = {k: sum(r[f'{k}_pdf'] for r in table) for k in RULES}
    if (any(observed[k] != v for k, v in BASELINE.items())
            or check != {'expected': BASELINE, 'observed': observed, 'passed': True}):
        raise ValueError('Stored match totals failed')
    sign = read_json(root / 'sign_test.json')
    summary = csv_rows(root / 'census_summary.csv')
    if (sign != sign_test(table) or summary != [{k: str(v) for k, v in r.items()}
                                                for r in census_summary(table)]):
        raise ValueError('Census summary disagrees with cells')
    byte_rows, regenerated = census_byte_tables(root, columns, prompts, rows)
    with (root / 'typography_only.csv').open(newline='') as stream:
        typography = list(csv.DictReader(stream))
    own = csv_rows(root / 'own_ascii.csv')
    if typography != typography_only(table) or own != own_ascii(prompts, rows):
        raise ValueError('Typography or own ASCII rows disagree with verified generations')
    return {'own_ascii': own, 'typography_only': typography, 'cells': table, 'summary': summary, 'sign_test': sign, 'byte_identity': byte_rows,
            'pdf_regeneration': regenerated, 'manifest': manifest,
            'pdf_regeneration_identical_count': sum(int(r['identical']) for r in regenerated),
            'identical_count': sum(int(r['identical']) for r in byte_rows), 'consistency_check': check}


def check_census_text(pool, census, columns):
    """Bind printed and full grades to the exact completions counted by the generation census."""
    expected = {}
    for r in census['cells']:
        if r['prompt_group'] == 'ascii' and r['pdf_sha256'] != r['ascii_sha256']:
            raise ValueError('Census has different bytes for shared released outputs')
        for arm in ARMS:
            source = 'pdf' if r['prompt_group'] == 'ascii' else arm
            expected[columns[r['column']], r['prompt_id'], source, 'full'] = r[f'{arm}_sha256']
        expected[columns[r['column']], r['prompt_id'], 'pdf', 'printed'] = r['printed_sha256']
        if r['prompt_group'] != 'ascii':
            expected[columns[r['column']], r['prompt_id'], 'ascii', 'printed'] = r['printed_ascii_sha256']
    for r in census.get('pdf_regeneration', []):
        identity = r['model'], r['prompt_id'], 'pdf', 'full'
        if expected.setdefault(identity, r['pdf_sha256']) != r['pdf_sha256']:
            raise ValueError('PDF regeneration and cell tables describe different original completions')
    for r in census['byte_identity']:
        if r['identical'] != '1' or r['pdf_sha256'] != r['ascii_sha256']:
            raise ValueError('Cannot use one shared score for different unchanged-prompt bytes')
        identity = r['model'], r['prompt_id'], 'pdf', 'full'
        if expected.setdefault(identity, r['pdf_sha256']) != r['pdf_sha256']:
            raise ValueError('Byte-identity and cell tables describe different completions')
    shared = {(r['model'], r['prompt_id']) for r in census['byte_identity']}
    for r in census.get('own_ascii', []):
        arm = 'pdf' if (r['model'], r['prompt_id']) in shared else 'ascii'
        identity = r['model'], r['prompt_id'], arm, 'full'
        if expected.setdefault(identity, r['sha256']) != r['sha256']:
            raise ValueError(f'Conflicting own ASCII completion for {identity}')
    for row in pool['rows']:
        key = pool['key'][row['item_id']]
        if key.get('crossed'):
            continue  # The crossed grid verifies completion bytes against this uncrossed source.
        identity = (key['base_model'], key['prompt_id'], key['arm'], key['variant'])
        if identity in expected and text_hash(row['completion']) != expected.pop(identity):
            raise ValueError(f'Census and graded text differ at {identity}')
    if expected:
        raise ValueError('Census text has no corresponding graded item')


COLUMN_METRICS = ('n_tokens', 'median_non_argmax_rank', 'share_argmax', 'share_top5', 'mean_logprob',
                  'eligible_all_argmax_cells', 'fully_argmax_cells', 'share_all_argmax',
                  'out_of_mask_tokens', 'out_of_mask_cells')
POST_METRICS = COLUMN_METRICS


def _parse_int(value, label):
    """Parse an exact base-10 integer string or raise ValueError."""
    if not isinstance(value, str) or not re.fullmatch(r'-?[0-9]+', value):
        raise ValueError(f'Invalid integer for {label}: {value!r}')
    return int(value)


def _parse_bool(value, label):
    """Parse an exact Python CSV boolean string or raise ValueError."""
    if value not in ('True', 'False'):
        raise ValueError(f'Invalid boolean for {label}: {value!r}')
    return value == 'True'


def _parse_finite(value, label):
    """Parse a finite float string or raise ValueError."""
    try:
        parsed = float(value)
    except (TypeError, ValueError) as error:
        raise ValueError(f'Invalid float for {label}: {value!r}') from error
    if not math.isfinite(parsed):
        raise ValueError(f'Nonfinite float for {label}: {value!r}')
    return parsed


def check_metric_block(fields, *, n_cells, masked, label, outer=None):
    """Validate one main or post-separator likelihood metric block and return its integer counts."""
    if set(fields) != set(COLUMN_METRICS):
        raise ValueError(f'Invalid {label} likelihood schema')
    n = _parse_int(fields['n_tokens'], f'{label}.n_tokens')
    excluded = _parse_int(fields['out_of_mask_tokens'], f'{label}.out_of_mask_tokens')
    out_cells = _parse_int(fields['out_of_mask_cells'], f'{label}.out_of_mask_cells')
    eligible = _parse_int(fields['eligible_all_argmax_cells'], f'{label}.eligible_all_argmax_cells')
    fully = _parse_int(fields['fully_argmax_cells'], f'{label}.fully_argmax_cells')
    if (not 0 <= excluded <= n or not 0 <= fully <= eligible <= min(n, n_cells)
            or not 0 <= out_cells <= min(excluded, eligible) or bool(out_cells) != bool(excluded)
            or (not masked and (excluded or out_cells))):
        raise ValueError(f'Invalid {label} likelihood counts')
    if outer is not None and (n > outer['n_tokens'] or excluded > outer['out_of_mask_tokens']
                              or out_cells > outer['out_of_mask_cells']
                              or eligible > outer['eligible_all_argmax_cells']):
        raise ValueError(f'Invalid {label} counts relative to outer span')
    values = {}
    for metric, defined in [('share_argmax', n), ('share_top5', n),
                            ('share_all_argmax', eligible), ('mean_logprob', n - excluded)]:
        raw = fields[metric]
        if bool(raw) != bool(defined):
            raise ValueError(f'Invalid {label} nullability for {metric}')
        values[metric] = _parse_finite(raw, f'{label}.{metric}') if raw else None
    if n > 0:
        argmax, top5 = values['share_argmax'], values['share_top5']
        if not 0.0 <= argmax <= top5 <= 1.0 or top5 > (n - excluded) / n + 1e-12:
            raise ValueError(f'Invalid {label} match proportions')
    if values['mean_logprob'] is not None and values['mean_logprob'] > 0.0:
        raise ValueError(f'Positive {label} mean_logprob')
    if eligible > 0 and not math.isclose(values['share_all_argmax'], fully / eligible,
                                         rel_tol=1e-9, abs_tol=1e-12):
        raise ValueError(f'Inconsistent {label} share_all_argmax')
    rank_raw = fields['median_non_argmax_rank']
    supported = n - excluded
    if supported == 0 or (n > 0 and values['share_argmax'] >= supported / n - 1e-12):
        if rank_raw:
            raise ValueError(f'Unexpected {label} median_non_argmax_rank')
    else:
        if not rank_raw or _parse_finite(rank_raw, f'{label}.median_non_argmax_rank') < 2.0:
            raise ValueError(f'Invalid {label} median_non_argmax_rank')
    return {'n_tokens': n, 'out_of_mask_tokens': excluded, 'out_of_mask_cells': out_cells,
            'eligible_all_argmax_cells': eligible, 'fully_argmax_cells': fully}


def check_post_separator(row, present, *, outer=None):
    """Validate the published post-separator fields using the shared metric validator."""
    fields = {k.removeprefix('post_sep_'): v for k, v in row.items() if k.startswith('post_sep_')}
    if set(fields) != set(POST_METRICS) or (not present and any(fields.values())):
        raise ValueError('Invalid post-separator schema or unexpected values')
    if not present:
        return
    check_metric_block(fields, n_cells=int(row['n_cells']),
                       masked=row.get('vocab_mask') == 'top10k', label='post_sep', outer=outer)


def check_likelihood_columns(block, columns, variant, editorial_column):
    """Check both source/scope grids, main metrics and post-separator metrics."""
    grid = set(product(columns, ('printed', 'greedy_control'), ('all', 'excluding_editorial')))
    if len(block) != len(grid) or {(r['column'], r['source'], r['cell_scope']) for r in block} != grid:
        raise ValueError('Incomplete repaired likelihood column grid')
    for row in block:
        column, scope = row['column'], row['cell_scope']
        denominator = 24 - (column == editorial_column and scope == 'excluding_editorial')
        if (row['model'] != columns[column] or _parse_int(row['n_cells'], 'n_cells') != denominator
                or any(row.get(k) != str(value) for k, value in variant.items())):
            raise ValueError('Likelihood column or variant identity mismatch')
        masked = variant['vocab_mask'] == 'top10k'
        if row.get('mask_out_of_domain') != str(masked and row['model'] == 'gpt2_xl'):
            raise ValueError('Likelihood mask_out_of_domain flag disagrees')
        main_fields = {k: row[k] for k in COLUMN_METRICS if k in row}
        outer = check_metric_block(main_fields, n_cells=denominator, masked=masked, label='main')
        if row['source'] == 'printed' and outer['eligible_all_argmax_cells'] != denominator:
            raise ValueError('Every printed cell must have positive token count')
        check_post_separator(row, variant['separator'] != 'B1' and row['source'] == 'printed',
                             outer=outer)


def _cell_stats(rows, allow_empty=True):
    """Independently reduce parsed token rows to per-cell likelihood metrics."""
    if not rows:
        if allow_empty:
            return {'first_non_argmax_index': None, 'n_tokens': 0, 'mean_logprob': None,
                    'all_argmax': None, 'share_top5': None}
        raise ValueError('Empty token span')
    finite = [r['logprob'] for r in rows if r['in_mask']]
    return {'first_non_argmax_index': next((r['position'] for r in rows if not r['is_argmax']), None),
            'n_tokens': len(rows), 'mean_logprob': math.fsum(finite) / len(finite) if finite else None,
            'all_argmax': all(r['is_argmax'] for r in rows),
            'share_top5': sum(r['in_top5'] for r in rows) / len(rows)}


def _span_stats(tokens, spans, prefix=''):
    """Independently pool parsed token and cell rows to column summary metrics."""
    n = len(tokens)
    finite = [r['logprob'] for r in tokens if r['in_mask']]
    ranks = [r['rank'] for r in tokens if r['in_mask'] and not r['is_argmax']]
    unsupported = [r for r in tokens if not r['in_mask']]
    eligible = [c for c in spans if c[prefix + 'n_tokens'] > 0]
    fully = sum(c[prefix + 'all_argmax'] is True for c in eligible)
    return {'n_tokens': n, 'median_non_argmax_rank': median(ranks) if ranks else None,
            'share_argmax': sum(r['is_argmax'] for r in tokens) / n if n else None,
            'share_top5': sum(r['in_top5'] for r in tokens) / n if n else None,
            'mean_logprob': math.fsum(finite) / len(finite) if finite else None,
            'eligible_all_argmax_cells': len(eligible), 'fully_argmax_cells': fully,
            'share_all_argmax': fully / len(eligible) if eligible else None,
            'out_of_mask_tokens': len(unsupported),
            'out_of_mask_cells': len({r['item_id'] for r in unsupported})}


def _equal_metric(raw, expected, label):
    """Compare a CSV string field to an expected int, bool, float or None."""
    if expected is None:
        if raw != '':
            raise ValueError(f'Expected blank for {label}, got {raw!r}')
        return
    if isinstance(expected, bool):
        if _parse_bool(raw, label) is not expected:
            raise ValueError(f'Boolean mismatch for {label}: {raw!r} vs {expected!r}')
        return
    if isinstance(expected, int):
        if _parse_int(raw, label) != expected:
            raise ValueError(f'Integer mismatch for {label}: {raw!r} vs {expected!r}')
        return
    if not math.isclose(_parse_finite(raw, label), expected, rel_tol=1e-9, abs_tol=1e-12):
        raise ValueError(f'Float mismatch for {label}: {raw!r} vs {expected!r}')


def parse_likelihood_tokens(path, variant, columns):
    """Read and validate per_token.csv rows for one repaired likelihood variant."""
    with path.open(newline='') as stream:
        raw_rows = list(csv.DictReader(stream))
    tokens = []
    for row in raw_rows:
        col, source = row['column'], row['source']
        if (col not in columns or row['model'] != columns[col]
                or source not in ('printed', 'greedy_control')
                or any(row.get(k) != str(v) for k, v in variant.items())):
            raise ValueError(f'Invalid token identity in {path}')
        in_mask = _parse_bool(row['in_mask'], 'in_mask')
        in_top5 = _parse_bool(row['in_top5'], 'in_top5')
        is_argmax = _parse_bool(row['is_argmax'], 'is_argmax')
        rank = None if row['rank'] == '' else _parse_int(row['rank'], 'rank')
        if (rank is not None) != in_mask or (rank is not None and rank < 1):
            raise ValueError(f'Inconsistent token mask/rank in {path}')
        if in_top5 != (in_mask and rank <= 5) or is_argmax != (in_mask and rank == 1):
            raise ValueError(f'Inconsistent token argmax/top5 in {path}')
        if not in_mask:
            if row['logprob'] != '-inf':
                raise ValueError(f'Out-of-mask token must have -inf logprob in {path}')
            logprob = None
        else:
            logprob = _parse_finite(row['logprob'], 'logprob')
            if logprob > 0.0:
                raise ValueError(f'Positive token logprob in {path}')
        post_applies = variant['separator'] != 'B1' and source == 'printed'
        if post_applies:
            post_sep = _parse_bool(row['post_sep'], 'post_sep')
        else:
            if row.get('post_sep', '') != '':
                raise ValueError(f'Unexpected post_sep flag in {path}')
            post_sep = None
        tokens.append({'item_id': row['item_id'], 'column': col, 'model': row['model'],
                       'source': source, 'prompt_id': row['prompt_id'], 'token_id': _parse_int(row['token_id'], 'token_id'),
                       'position': _parse_int(row['position'], 'position'),
                       'rank': rank, 'is_argmax': is_argmax, 'in_mask': in_mask,
                       'in_top5': in_top5, 'logprob': logprob, 'post_sep': post_sep,
                       'has_editorial_marker': _parse_bool(row['has_editorial_marker'], 'editorial'),
                       'prompt_tokens_changed': _parse_bool(row['prompt_tokens_changed'], 'changed')})
    return tokens


def parse_likelihood_cells(path, variant, columns, tokens, contract):
    """Read per_cell.csv and verify every cell matches its grouped per_token rows."""
    raw_cells = csv_rows(path)
    by_cell = defaultdict(list)
    for token in tokens:
        by_cell[token['column'], token['model'], token['source'], token['item_id']].append(token)
    cells, seen = [], set()
    for row in raw_cells:
        col, source = row['column'], row['source']
        key = (col, row['model'], source, row['item_id'])
        if (col not in columns or row['model'] != columns[col]
                or source not in ('printed', 'greedy_control') or key in seen
                or any(row.get(k) != str(v) for k, v in variant.items())):
            raise ValueError(f'Invalid or duplicate cell identity in {path}')
        seen.add(key)
        toks = by_cell.get(key, [])
        if key not in contract:
            raise ValueError(f'Unexpected frozen cell: {key}')
        verify_span(row, toks, variant, contract[key])
        expected = _cell_stats(toks, allow_empty=True)
        for metric, value in expected.items():
            _equal_metric(row[metric], value, f'cell.{metric}')
        post_applies = variant['separator'] != 'B1' and source == 'printed'
        post = {'post_sep_n_tokens': 0, 'post_sep_all_argmax': None}
        if post_applies:
            post_toks = [t for t in toks if t['post_sep']]
            post_start = next((t['position'] for t in post_toks), len(toks))
            post_exp = _cell_stats(post_toks, allow_empty=True)
            if post_exp['first_non_argmax_index'] is not None:
                post_exp['first_non_argmax_index'] -= post_start
            for metric, value in post_exp.items():
                _equal_metric(row['post_sep_' + metric], value, f'cell.post_sep_{metric}')
            post = {'post_sep_n_tokens': post_exp['n_tokens'],
                    'post_sep_all_argmax': post_exp['all_argmax']}
        else:
            for metric in ('first_non_argmax_index', 'n_tokens', 'mean_logprob', 'all_argmax', 'share_top5'):
                if row.get('post_sep_' + metric, '') != '':
                    raise ValueError(f'Unexpected cell post_sep_{metric} in {path}')
        cells.append({'item_id': row['item_id'], 'column': col, 'model': row['model'],
                      'source': source, 'n_tokens': expected['n_tokens'],
                      'all_argmax': expected['all_argmax'],
                      'printed_n_tokens': _parse_int(row['printed_n_tokens'], 'printed_n_tokens'),
                      'has_editorial_marker': _parse_bool(row['has_editorial_marker'], 'editorial'),
                      'prompt_tokens_changed': _parse_bool(row['prompt_tokens_changed'], 'changed'),
                      **post})
    if set(contract) != seen:
        raise ValueError('Missing frozen panel cells')
    if set(by_cell) - seen:
        raise ValueError(f'Orphan tokens without cell rows in {path}')
    return cells


def verify_recomputed_columns(block, tokens, cells, variant):
    """Recompute every column summary row from per_token/per_cell and compare to per_column.csv."""
    expected = {}
    groups = sorted({(c['column'], c['model'], c['source']) for c in cells})
    for col, model, source in groups:
        group = [c for c in cells if (c['column'], c['model'], c['source']) == (col, model, source)]
        for scope in ('all', 'excluding_editorial'):
            spans = [c for c in group if scope == 'all' or not c['has_editorial_marker']]
            ids = {c['item_id'] for c in spans}
            selected = [t for t in tokens if (t['column'], t['model'], t['source']) == (col, model, source)
                        and t['item_id'] in ids]
            row = {'n_cells': len(spans),
                   'short_control_cells': sum(c['n_tokens'] < c['printed_n_tokens'] for c in spans)
                   if source == 'greedy_control' else 0,
                   'changed_prompt_cells': sum(c['prompt_tokens_changed'] for c in spans),
                   'editorial_cells': sum(c['has_editorial_marker'] for c in spans),
                   'mask_out_of_domain': model == 'gpt2_xl' and variant['vocab_mask'] == 'top10k',
                   **_span_stats(selected, spans)}
            if variant['separator'] != 'B1' and source == 'printed':
                post = _span_stats([t for t in selected if t['post_sep']], spans, prefix='post_sep_')
                row.update({'post_sep_' + k: v for k, v in post.items()})
            else:
                row.update({'post_sep_' + k: None for k in COLUMN_METRICS})
            expected[col, model, source, scope] = row
    if len(block) != len(expected):
        raise ValueError('Column summary count disagrees with recomputed groups')
    for row in block:
        key = (row['column'], row['model'], row['source'], row['cell_scope'])
        if key not in expected:
            raise ValueError(f'Unexpected column summary key: {key}')
        for metric, value in expected[key].items():
            _equal_metric(row[metric], value, f'{key}.{metric}')


def prefix_check(cells, contract):
    """Check unchanged-tokenization printed argmax spans against matched greedy token prefixes."""
    checked, failed = 0, []
    for row in cells:
        if row['source'] != 'printed' or not row['all_argmax'] or row['prompt_tokens_changed']:
            continue
        column, model, cid = row['column'], row['model'], row['item_id']
        printed, greedy = (contract[column, model, source, cid][2] for source in ('printed', 'greedy_control'))
        checked += 1
        if printed != greedy[:len(printed)]:
            failed.append(cid)
    return checked, failed


def secondary_gates(block, cells, variant, contract):
    """Require greedy controls to be argmax and printed argmax spans to follow greedy token IDs."""
    failed = [r['column'] for r in block if r['source'] == 'greedy_control' and r['cell_scope'] == 'all'
              and (not r['share_argmax'] or float(r['share_argmax']) != 1.0)]
    _, divergent = prefix_check(cells, contract)
    if failed or divergent:
        raise ValueError(f'Likelihood secondary gate failed for {variant}: {failed + divergent}')


def likelihood_gate(path, columns, commit_sha):
    """Verify commit, per-model weight evidence and every published score file before reading its gate."""
    manifest = read_json(path.parent / 'manifest.json')
    if commit_sha is not None and manifest.get('commit_sha') != commit_sha:
        raise ValueError(f'Likelihood manifest does not match the deployed commit: {path}')
    weights = likelihood_model_weights(manifest)
    if set(weights) != set(columns.values()):
        raise ValueError('Missing or incomplete likelihood model_weights')
    gate_path = path.parent / 'gate.json'
    token_path = path.parent / 'per_token.csv'
    cell_path = path.parent / 'per_cell.csv'
    if (manifest['status'] != 'done'
            or manifest.get('fingerprint') != config_hash(manifest['inputs'])
            or manifest['outputs'].get('per_column.csv') != file_info(path)
            or manifest['outputs'].get('per_token.csv') != file_info(token_path)
            or manifest['outputs'].get('per_cell.csv') != file_info(cell_path)
            or manifest['outputs'].get('gate.json') != file_info(gate_path)):
        raise ValueError(f'Incomplete repaired likelihood output: {path}')
    gate = read_json(gate_path)
    v = gate['variant']
    if manifest.get('inputs', {}).get('variant') != v:
        raise ValueError('Likelihood manifest and gate variant disagree')
    return gate, manifest['inputs']


def likelihood_tables(paths, columns, strict_ids, editorial_column, commit_sha=None, *, design=None, processed_dir=None):
    """Require every repaired variant, both sources, strict gate and recomputed summaries."""
    expected = set(product(('as_printed', 'ascii'), ('B1', 'B2', 'B3'), (False, True), ('full', 'top10k')))
    if len(paths) != len(expected):
        if commit_sha is not None:
            for path in paths:
                if read_json(path.with_name('manifest.json')).get('commit_sha') != commit_sha:
                    raise ValueError(f'Likelihood manifest does not match the deployed commit: {path}')
        raise ValueError('Incomplete repaired likelihood variant matrix')
    found, rows, gates = set(), [], []
    vocabulary = None
    for path in paths:
        gate, inputs = likelihood_gate(path, columns, commit_sha)
        v = gate['variant']
        arm = tuple(v[k] for k in ('quotes', 'separator', 'bos', 'vocab_mask'))
        if arm not in expected or arm in found or v['boundary_rule'] != 'joint_encoding_v2':
            raise ValueError(f'Unexpected or repeated likelihood variant {arm}')
        found.add(arm)
        primary = arm == ('as_printed', 'B1', False, 'full')
        if (gate['applicable'] != primary or gate['status'] != ('passed' if primary else 'not_applicable')
                or primary and (set(gate['checks']) != strict_ids or gate['failed'] or
                                not all(c['ids_equal'] and c['all_argmax'] for c in gate['checks'].values()))):
            raise ValueError('Repaired likelihood gate disagrees with census strict prefixes')
        block = csv_rows(path)
        check_likelihood_columns(block, columns, v, editorial_column)
        tokens = parse_likelihood_tokens(path.with_name('per_token.csv'), v, columns)
        if v['vocab_mask'] == 'top10k':
            vocabulary = mask_archive(inputs, tokens, vocabulary, processed_dir)
        if design is None:
            raise ValueError('Likelihood verification requires frozen panel and generation controls')
        panel, prompts, control = design
        contract = panel_contract(panel, prompts, columns, v, control)
        cells = parse_likelihood_cells(path.with_name('per_cell.csv'), v, columns, tokens, contract)
        verify_recomputed_columns(block, tokens, cells, v)
        secondary_gates(block, cells, v, contract)
        for row in block:
            row['impossible_printed_sequences'] = (int(row['out_of_mask_cells'])
                if v['vocab_mask'] == 'top10k' and row['source'] == 'printed' else None)
        rows.extend(block)
        gates.append(gate)
    if found != expected:
        raise ValueError('Incomplete repaired likelihood variant matrix')
    return {'per_column': rows, 'gates': gates, 'top10k_vocabulary': vocabulary}


def validate_release_row(row):
    """Check measured evidence, filenames, digest formats and derived equality flags."""
    if row.get('weight_source') == 'unverified':
        raise ValueError('Unverified release weight source')
    if any(not row.get(field) for field in REQUIRED_PROVENANCE_FIELDS):
        raise ValueError('Release provenance CSV is missing required fields')
    for field in ('used_sha256', 'first_sha256', 'registry_sha256', 'history_sha256',
                  'original_e1_manifest_sha256', 'pinned_sha256'):
        if not re.fullmatch('[a-f0-9]{64}', row.get(field, '')):
            raise ValueError(f'Invalid SHA-256 in release provenance field {field}')
    names = json.loads(row['pinned_matching_files'])
    if (not isinstance(names, list) or not all(isinstance(name, str) and name for name in names)
            or row['used_file'] not in names or row['matches_pinned'] != 'True'
            or row['matches_first'] != str(row['first_sha256'] == row['used_sha256'])
            or row['used_sha256'] != row['pinned_sha256']):
        raise ValueError(f"Release provenance disagrees with E1 manifest or history for {row['model']}")


def read_release_provenance(path, columns, released_root, new_root, registry, history, e3_manifests):
    """Rebuild the seven-release evidence table from the original source files, in order."""
    rows = csv_rows(path)
    for row in rows:
        validate_release_row(row)
    expected_models = set(columns.values()) - {'gpt2_xl'}
    if len(expected_models) != 7 or {r['model'] for r in rows} != expected_models:
        raise ValueError('Release provenance must cover exactly the seven registered releases')
    rebuilt = compute_provenance(history, registry, released_root, new_root, e3_manifests)
    if rows != [{k: str(v) for k, v in row.items()} for row in rebuilt]:
        raise ValueError('Release provenance disagrees with E1 manifest, registry or release history')
    return rows


def load_stage_patch(patch_path):
    """Return validated path-to-hash pairs from the optional patch registration."""
    def unique_keys(pairs):
        """Build one JSON object from its pairs, rejecting ambiguous duplicate keys."""
        result = dict(pairs)
        if len(result) != len(pairs):
            raise ValueError('Duplicate key in stage patch')
        return result

    try:
        patch = json.loads(patch_path.read_text(encoding='utf-8'), object_pairs_hook=unique_keys)
    except FileNotFoundError:
        return {}
    if not isinstance(patch, dict) or patch.keys() != {'description', 'files'}:
        raise ValueError('Invalid stage patch fields')
    description = patch['description']
    if not isinstance(description, str) or not description.strip() or description.splitlines() != [description]:
        raise ValueError('Invalid stage patch description')
    files = patch['files']
    if not isinstance(files, dict) or not files:
        raise ValueError('Invalid stage patch files')
    for path, pins in files.items():
        if (not path.strip() or '\\' in path or Path(path).is_absolute() or '..' in Path(path).parts
                or Path(path).as_posix() != path or path == '.'):
            raise ValueError('Invalid stage patch path')
        if (not isinstance(pins, dict) or pins.keys() != {'frozen_sha256', 'patched_sha256'}
                or not all(isinstance(h, str) and re.fullmatch('[0-9a-f]{64}', h) for h in pins.values())):
            raise ValueError('Invalid stage patch hash pair')
    return files


def check_stage_files(manifest_files, snapshot_files, patch_path):
    """Compare both stage maps to the registered pins and return applied identity fields."""
    pins = load_stage_patch(patch_path)
    mismatch = 'Pool stage_files differ from deployed snapshot'
    if (not isinstance(manifest_files, dict) or manifest_files.keys() != snapshot_files.keys()
            or not pins.keys() <= manifest_files.keys()):
        raise ValueError(mismatch)
    applied = {}
    for path, frozen in manifest_files.items():
        deployed = snapshot_files[path]
        if path in pins:
            if pins[path] != {'frozen_sha256': frozen, 'patched_sha256': deployed}:
                raise ValueError(mismatch)
            if frozen != deployed:
                applied[path] = pins[path]
        elif frozen != deployed:
            raise ValueError(mismatch)
    return {'post_freeze_patch': applied} if applied else {}


def session_registration(pool_dir, preregistration, commit_sha, *, refs=REFS):
    """Return the frozen measurement identity after checking aggregation-only changes."""
    manifest = read_json(Path(pool_dir) / 'prepare_manifest.json')
    if judge.registered_panel(pool_dir) != 'p013':
        raise ValueError('P013 pool must use the addendum-2 panel p013')
    frozen = manifest.get('commit_sha')
    digest = file_info(preregistration)['sha256']
    if not all(re.fullmatch('[a-f0-9]{40}', sha or '') for sha in (frozen, commit_sha)):
        raise ValueError('Invalid pool or deployed commit')
    if manifest.get('preregistration_sha256') != digest:
        raise ValueError('Pool preregistration hash mismatch')
    bindings = protocol_bindings(preregistration, refs)
    if manifest.get('protocol_sha256') != bindings:
        raise ValueError('Pool preregistration, addenda or judge asset hash mismatch')
    identity = {'commit_sha': frozen, 'preregistration_sha256': digest, 'protocol_sha256': bindings}
    patch_path = Path(preregistration).parent / 'deviation_2_patch.json'
    identity.update(check_stage_files(manifest.get('stage_files'), stage_files(ROOT), patch_path))
    if 'post_freeze_patch' in identity:
        identity['post_freeze_patch_file'] = {'path': f'key-results/p013_repro_fix/{patch_path.name}',
                                              'sha256': file_info(patch_path)['sha256']}
    if frozen != commit_sha:
        identity['aggregation_commit_sha'] = commit_sha
    return identity


def session_tables(pool, prompts, columns, cells, historical, directory=None):
    """Construct paired grading tables after checking presentation and historical joins."""
    indexed = presentations(pool, prompts)
    verify_printed_and_cuts(indexed, cells, columns, prompts)
    expected = {k for k in indexed if k[2] == 'pdf' and k[3] in ('full', 'printed', 'word_cut')}
    history = historical_index(historical, expected, columns, with_sonnet=True)
    tables = defaultdict(list)
    for view, labels in reporting.label_views(pool).items():
        rows = transition_grid(pool, prompts, columns, OWN, indexed, labels)
        if view in ('final_panel', 'secondary', *reporting.SENSITIVITIES):
            join_first_session(historical, indexed, rows, columns, history=history, sonnet=view == 'secondary')
            for row in rows:
                row['interpretation'] = reporting.SESSION_CHANGE
        own, contrasts = own_tables(rows)
        outputs = {'p013_released_contrasts': reporting.released_contrasts(rows),
                   'p013_own_contrasts': contrasts}
        sensitivity = view in reporting.SENSITIVITIES
        pairs, authors = comparison_tables(rows, cells)
        for pair in pairs:
            if pair['from'].startswith('first_'):
                pair['interpretation'] = reporting.SESSION_CHANGE
        outputs.update(p013_released_fourway=released_table(rows), p013_own_e1=own,
                       p013_transition_pairs=pairs, p013_author_agreement=authors,
                       p013_crossed_display=reporting.crossed_table(rows))
        if not sensitivity:
            outputs['p013_transitions'] = rows
        tags = {'judge': 'final_panel' if sensitivity else view,
                'sensitivity': view if sensitivity else 'observed'}
        for name, block in outputs.items():
            tables[name].extend(public_cut_names(r | tags) for r in block)
    tables['p013_reliability'] = reliability_rows(pool)
    tables['p013_reconciliation'] = reporting.reconciliation(pool, tables, directory)
    return tables


def build(pool_dir, census_dir, likelihood_paths, out, refs=REFS, provenance=None, first_session=None,
          preregistration=PREREGISTRATION, commit_sha=None, *, processed_dir=None,
          registry=ROOT / 'code/main/configs/eval_models.yaml', history=None, e3_manifests=None,
          released_root=ROOT / 'runs/eval-20261109-generate-v2/outputs',
          own_root=ROOT / 'runs/eval-20261109-generate-ours/outputs',
          new_root=ROOT / 'runs/eval-20261203-p013-generate/outputs'):
    """Resolve the saved dual session and publish tables after validating all joins."""
    if provenance is None:
        raise ValueError('Release provenance CSV is required')
    if e3_manifests is None or processed_dir is None:
        raise ValueError('P013 aggregation requires E3 manifests and processed directory')
    registration = session_registration(pool_dir, preregistration,
                                        commit_sha if commit_sha is not None else os.environ.get('TS_GIT_SHA'),
                                        refs=refs)
    reporting.unfinished_ledger(pool_dir, Path(out))
    prompts, columns, cells, _, panel_paths = load_panel(refs)
    gen_args = SimpleNamespace(released_root=Path(released_root), own_root=Path(own_root),
                               new_root=Path(new_root), commit_sha=registration['commit_sha'])
    gen_rows, _ = generations(gen_args, columns, prompts, variants=True)
    expected_census_inputs = census_input_hashes(refs, panel_paths, gen_rows)
    pool = scored_pool(pool_dir)
    historical = first_session if first_session is not None else {
        k: ROOT / 'runs' / run / 'final.jsonl' for k, run in FIRST_RUNS.items()}
    tables = session_tables(pool, prompts, columns, cells, historical, pool_dir)
    census = read_census(census_dir, cells, columns, prompts, rows=gen_rows,
                         expected_inputs=expected_census_inputs,
                         commit_sha=registration['commit_sha'],
                         preregistration_sha256=registration['preregistration_sha256'])
    check_census_text(pool, census, columns)
    strict_ids = {r['cell_id'] for r in census['cells'] if r['strict_pdf']}
    flagged = [c['column_header'] for c in cells if c['cell_id'] == 'f10_r05_c03']
    if len(flagged) != 1:
        raise ValueError('Expected the registered editorial marker f10_r05_c03')
    likelihood = likelihood_tables(likelihood_paths, columns, strict_ids, flagged[0], registration['commit_sha'],
                                   processed_dir=processed_dir, design=(cells, prompts, control_reader(Path(new_root), gen_rows, prompts,
                                           registration['commit_sha'])))
    provenance_rows = read_release_provenance(provenance, columns, released_root, new_root, registry, history, e3_manifests)
    tables['p013_reconciliation'].extend(reporting.measurement_denominators(census, likelihood, provenance_rows))
    summary = {'panel': pool['panel'], 'session_items': len(pool['items']), **registration,
               'tables': tables, 'census': census, 'repaired_likelihood': likelihood,
               'judge_client_versions': judge_versions(pool_dir, pool),
               'prepare_manifest': file_info(Path(pool_dir) / 'prepare_manifest.json'),
               'first_session_inputs': {k: historical_files(path) for k, path in historical.items()},
               'release_provenance': provenance_rows,
               'release_provenance_file': file_info(provenance)}
    publish_summary(out, summary)


def publish_summary(out, summary):
    """Publish validated tables, narrative and the machine-readable summary."""
    for name, table in summary['tables'].items():
        encoded = [{k: json.dumps(v) if isinstance(v, (dict, list)) else v for k, v in r.items()} for r in table]
        write_csv(out / f'{name}.csv', encoded, list(dict.fromkeys(k for row in encoded for k in row)))
    with atomic_file(out / 'p013_summary.md') as stream:
        stream.write(render(summary))
    write_json(out / 'p013_summary.json', summary)


def main(argv=None):
    """Preview without reading inputs; accept a variant directory or explicit per-column paths."""
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('pool', 'census', 'out'):
        parser.add_argument('--' + name, type=Path, required=True)
    parser.add_argument('--processed-dir', type=Path, required=True)
    parser.add_argument('--preregistration', type=Path, default=PREREGISTRATION)
    parser.add_argument('--refs', type=Path, default=REFS)
    parser.add_argument('--released-root', type=Path,
                        default=ROOT / 'runs/eval-20261109-generate-v2/outputs')
    parser.add_argument('--own-root', type=Path,
                        default=ROOT / 'runs/eval-20261109-generate-ours/outputs')
    parser.add_argument('--new-root', type=Path,
                        default=ROOT / 'runs/eval-20261203-p013-generate/outputs')
    for name, run in FIRST_RUNS.items():
        parser.add_argument('--first-' + name.replace('_', '-'), type=Path,
                            default=ROOT / 'runs' / run / 'final.jsonl', help='Historical E1 final JSONL')
    parser.add_argument('--likelihood', nargs='+', type=Path, required=True)
    parser.add_argument('--registry', type=Path, default=ROOT / 'code/main/configs/eval_models.yaml')
    parser.add_argument('--history', type=Path)
    parser.add_argument('--e3-manifests', type=Path, required=True)
    parser.add_argument('--release-provenance', type=Path, required=True)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args(argv)
    if args.apply:
        if args.history is None:
            parser.error('--history is required for release provenance verification')
        from tinystories.eval.overlap_io import require_duke

        require_duke(os.environ.get('TS_GIT_SHA', ''))
        paths = [f for p in args.likelihood for f in (sorted(p.rglob('per_column.csv')) if p.is_dir() else [p])]
        build(args.pool, args.census, paths, args.out, args.refs, provenance=args.release_provenance,
              registry=args.registry, history=args.history, e3_manifests=args.e3_manifests,
              first_session={k: getattr(args, 'first_' + k) for k in FIRST_RUNS},
              processed_dir=args.processed_dir, preregistration=args.preregistration, released_root=args.released_root,
              own_root=args.own_root, new_root=args.new_root)
    print(json.dumps({'out': str(args.out), 'status': 'complete' if args.apply else 'dry_run'}))


if __name__ == '__main__':
    main()
