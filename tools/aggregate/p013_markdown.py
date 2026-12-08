"""Public terminology and numerical summary for the follow-up."""

from collections import defaultdict
from itertools import product

from tools.paper_figs.matching import RULES


def public_cut_names(row):
    """Translate stored cut identifiers in report fields and comparison labels."""
    if row.get('variant') == 'sentence_cut':
        row = row | {'variant': 'punctuation-based cut'}
    return {k.replace('sentence_cut', 'punctuation_based_cut'):
            v.replace('sentence_cut', 'punctuation_based_cut') if isinstance(v, str) else v
            for k, v in row.items()}


def released_markdown(table):
    """Render the four registered presentations side by side, with the corresponding printed reference."""
    lines = ['', '| Column | Prompt arm | Printed | Full | Word cut | Punctuation-based cut |',
              '|---|---|---:|---:|---:|---:|']
    by_column = defaultdict(dict)
    for row in table:
        if row['category'] == 'all' and row['judge'] == 'final_panel' and row['sensitivity'] == 'observed':
            by_column[row['column'], row['arm']][row['variant']] = f"{row['successes']}/{row['defined']}"
    for (column, arm), scores in by_column.items():
        variants = ('printed', 'full', 'word_cut', 'punctuation-based cut')
        lines.append('| ' + ' | '.join([column, arm, *(scores[v] for v in variants)]) + ' |')
    return lines


def session_markdown(summary):
    """Display first-session coverage, ordinal agreement, repeatability and active client versions."""
    tables = summary['tables']
    lines = ['', '| Judge | First-session PDF presentation | Byte-identical / scheduled | Defined label pairs | Agreements |',
             '|---|---|---:|---:|---:|']
    for role, variant in product(('secondary', 'final_panel'), ('printed', 'word_cut', 'full')):
        transitions = [r for r in tables['p013_transitions'] if r['judge'] == role and r['sensitivity'] == 'observed']
        field = f'first_{variant}_identical'
        eligible = [r for r in transitions if field in r]
        identical = [r for r in eligible if r[field]]
        valid = [r for r in identical if None not in (r[f'first_{variant}_pdf'], r[f'{variant}_pdf'])]
        agree = sum(r[f'first_{variant}_pdf'] == r[f'{variant}_pdf'] for r in valid)
        name = 'Sonnet alone' if role == 'secondary' else 'Final panel'
        lines.append(f'| {name} | {variant} | {len(identical)}/{len(eligible)} | {len(valid)} | {agree} |')
    lines.append('')
    roles = summary['panel']
    lines.append(f"Judge panel {roles['name']}: primary {roles['primary']}, secondary {roles['secondary']}, "
                 f"adjudicator {roles['adjudicator']}.")
    lines.append('Primary contrasts are estimated within the new session under the replacement panel; '
                 'their interpretation is conditional on this panel and rubric. '
                 'Cross-session transitions describe combined evaluator and session changes.')
    lines.append('For released printed texts, the all panel includes 80 shared pairs. The changed panel contains 112 pairs per arm.')
    for row in tables['p013_author_agreement']:
        if row['panel'] in ('all', 'changed') and row['judge'] == 'final_panel' and row['sensitivity'] == 'observed':
            lines.append(f"Author versus final weighted kappa ({row['arm']} printed, {row['panel']}): "
                         f"{row['weighted_kappa']} over {row['count']}/{row['scheduled']} pairs.")
    for row in tables['p013_transition_pairs']:
        if (row['judge'] == 'final_panel' and row['sensitivity'] == 'observed'
                and (row['model'], row['panel'], row['to']) == ('all', 'all', 'repeat_pdf')):
            lines.append(f"Within-session repeats (released full outputs on unchanged prompts): {row['agreements']} agreements among {row['count']} "
                         f"defined pairs, {row['scheduled']} scheduled.")
    for judge, usage in summary['judge_client_versions'].items():
        versions = ', '.join(usage['versions']) or 'no scored items'
        if 'request_limit' in usage:
            versions += f", request limit: {usage['request_limit'] or 'not recorded'}"
        lines.append(f"{judge}: {usage['status']} ({versions}).")
    if patch := summary.get('post_freeze_patch_file'):
        lines.append(f"Post-freeze patch: {patch['path']} (SHA-256: {patch['sha256']}).")
    return lines


def render(summary):
    """Show primary comparisons and link detail tables in the self-contained numerical summary."""
    lines = census_markdown(summary['census'])
    lines.extend(graded_markdown(summary))
    lines.extend(session_markdown(summary))
    lines += ['', 'Released counts use success/defined. Refusals and the scheduled denominators '
              'are recorded in the four-way table.', '',
              'The [numerical summary](p013_summary.json) includes all cell, gate and likelihood rows.', '']
    lines.extend(f'- [{name}.csv]({name}.csv)' for name in summary['tables'])
    return '\n'.join(lines) + '\n'


def census_markdown(census):
    """Lead with finite-set census results and identify the prompt-level sign-test population."""
    lines = ['# Paper-prompt sensitivity analysis', '',
             '| Prefix rule | PDF | ASCII | ASCII + BOS | ASCII + top-10K |',
             '|---|---:|---:|---:|---:|']
    for rule in RULES:
        totals = {r['arm']: r['matched'] for r in census['summary'] if r['level'] == 'all'
                  and r['rule'] == rule and r['baseline_arm'] == 'pdf'}
        lines.append('| ' + ' | '.join([rule, *(f'{totals[a]}/192' for a in ('pdf', 'ascii', 'bos', 'top10k'))]) + ' |')
    ids = sorted({r['cell_id'] for r in census['typography_only']})
    lines += ['', 'The strict rule compares the printed text as printed, so on ASCII arms a typographic quote '
              'difference counts as a mismatch; the quote-unified row is the typography-independent comparison.',
              'Affected cells: ' + (', '.join(ids) or 'none') + '.']
    test = census['sign_test']
    lines += ['', f"Opening-quote prompts: {test['positive']} positive, {test['negative']} negative, "
              f"{test['ties']} tied. Exact two-sided p = {test['two_sided_p']:.6g} ({test['reading']}).",
              f"Unchanged completions with identical bytes: {census['identical_count']}/{len(census['byte_identity'])}.",
              f"Original PDF completions reproduced: {census['pdf_regeneration_identical_count']}/"
              f"{len(census['pdf_regeneration'])}.",
              'The sign test describes the 12 opening-quote prompts. “Not consistent” means '
              '“did not meet the registered criterion”.']
    return lines


def graded_markdown(summary):
    """Present final-panel results alongside their protocol, coverage and likelihood diagnostics."""
    lines = ['', '| Configuration | Prompt arm | Mean successes / 24 |', '|---|---|---:|']
    for row in summary['tables']['p013_own_e1']:
        if (row['judge'] == 'final_panel' and row['sensitivity'] == 'observed'
                and row['level'] == 'configuration_mean' and row['category'] == row['panel'] == 'all'):
            lines.append(f"| {row['configuration']} | {row['arm']} | {row['successes']} |")
    lines += ['', 'This post hoc follow-up uses the protocol amended after the first census and likelihood runs '
              'were inspected and before follow-up grading. The deterministic rerun checks computational '
              'reproducibility and supplies no new independent observations.',
              'Printed-text pairs measure joint prompt-and-completion typography sensitivity on the '
              'published completions. Generated PDF-versus-ASCII contrasts combine changes in generated '
              'text with changes in its presentation to judges. No numerical bound or subtraction '
              'correction is inferred from the printed-text comparison.',
              'The 20 filtering/control and 10 follow-up architecture models retain only original-protocol '
              'paper-prompt numbers. The human audit sheet remains open for teammates.',
              'The displayed success tables use final panel ratings.']
    lines.extend(released_markdown(summary['tables']['p013_released_fourway']))
    reliability = summary['tables']['p013_reliability'][0]
    likelihood = summary['repaired_likelihood']
    gate = next(r for r in likelihood['gates'] if r['applicable'])
    lines += ['', f"Primary likelihood gate: {len(gate['checks'])} strict prefixes passed. The summary covers "
              f"{len(likelihood['gates'])} registered likelihood variants.",
              f"Pre-adjudication weighted kappa (excluding repeats): {reliability['weighted_kappa']} "
              f"over {reliability['count']} scored pairs."]
    lines += ['', 'The GPT2-XL top-10K rows are out of domain. The mask uses token frequencies '
              'from the cleaned TinyStories training corpus. Ties favor the lower token ID. EOS is included.']
    accounting = summary['tables']['p013_reconciliation'][0]
    lines.append(f"Reconciliation: {accounting['study_slots']} study, {accounting['repeat_slots']} repeat and "
                 f"{accounting['crossed_slots']} crossed slots produced {accounting['physical_items']} blinded "
                 f"items and {accounting['unique_texts']} distinct prompt/completion texts. "
                 "Judge item calls count distinct singleton assignments with a verdict or an archived attempt. Reused ratings retain their logical-cell weight.")
    lines.append('Masked likelihood rows pair finite-token diagnostics with impossible printed sequence counts. '
                 'Crossed-display effects are ASCII-minus-PDF success counts on jointly scored pairs. '
                 'The interaction compares generation effects at ASCII versus PDF display on complete quartets.')
    return lines
