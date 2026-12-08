"""Render stored P012 cohort summaries; never estimate statistics or read reports."""

import hashlib
import json

BASE = 'key-results/p012_backbone_control/cohort'
SHAPES = ['8x256', '14x192', '4x368']
DIMS = ['grammar', 'consistency', 'plot_coherence', 'creativity']
JUDGES = {'primary': 'Flash', 'secondary': 'Sonnet', 'adjudicator': 'Argon',
          'resolved': 'Resolved'}
MEASURES = ['Ending precision', 'Neighbor similarity', 'Absent 4-grams',
            'Nearest-story precision']
STATUS = 'descriptive, within-cohort only, not registered as a decision'


def select(rows, **criteria):
    """Return one stored row selected by exact column values; reject ambiguity."""
    matches = [r for r in rows if all(r[k] == v for k, v in criteria.items())]
    if len(matches) != 1:
        raise ValueError(f'Expected exactly one row for {criteria}; got {len(matches)}')
    return matches[0]


def number(row, key='mean', digits=3, signed=False):
    """Format a named numeric cell; return a decimal string at display precision."""
    return format(float(row[key]), ('+' if signed else '') + f'.{digits}f')


def source_json(root, name, data):
    """Load stored metadata by relative path and record its content digest."""
    path = BASE + '/' + name + '.json'
    raw = (root / path).read_bytes()
    data['sources'][path] = hashlib.sha256(raw).hexdigest()
    return json.loads(raw)


def load(root, read, data):
    """Read saved CSVs and metadata, checking the structured aggregation contract."""
    names = ['cohort_e1_summary', 'cohort_c9_summary', 'cohort_contrasts',
             'cohort_reliability', 'cohort_overlap_summary', 'cohort_absent_summary',
             'regrade_e1_summary', 'regrade_e1_transitions', 'regrade_c9_summary']
    bundle = {name: read(BASE + '/' + name + '.csv') for name in names}
    for rows in bundle.values():
        for row in rows:
            row['_field'] = ', '.join(k for k in row if not k.startswith('_'))
    summary = source_json(root, 'cohort_summary', data)
    registration = 'key-results/p012_backbone_control/preregistration.md'
    raw_registration = (root / registration).read_bytes()
    data['sources'][registration] = hashlib.sha256(raw_registration).hexdigest()
    assert summary['within_cohort_rule'] in ' '.join(raw_registration.decode().split())
    assert summary['status'] == 'complete'
    assert set(summary['published_reference_checks'].values()) == {'passed'}
    assert len(bundle['cohort_contrasts']) == 14
    assert all(r['status'] == STATUS for r in bundle['cohort_contrasts'])
    # Compare stored representations only; no estimation from individual items.
    for name in names:
        actual = [{k: v for k, v in r.items() if not k.startswith('_')}
                  for r in bundle[name]]
        expected = summary['tables'][name]
        assert len(actual) == len(expected)
        for csv_row, json_row in zip(actual, expected, strict=True):
            for key, val in json_row.items():
                assert csv_row[key] == ('' if val is None else str(val))
    bundle['summary'] = summary
    return bundle


def score_tables(bundle, table):
    """Display cohort successes with seeds and all four stored quality means."""
    e1, c9 = bundle['cohort_e1_summary'], bundle['cohort_c9_summary']
    rows = []
    for shape in SHAPES:
        cells = [shape]
        for panel in ['paper', 'new']:
            row = select(e1, configuration=shape, panel=panel)
            seeds = ', '.join(row[f'seed_{s}'] for s in range(661, 666))
            cells.append(number(row, digits=1) + r'\newline (' + seeds + ')')
        cells += [number(select(c9, configuration=shape, metric='c9/all/all/' + d))
                  for d in DIMS]
        rows.append(cells)
    table('cohort_scores', 'Second grading session: five-seed means; success counts '
          'include the five values in seed order 661--665. Quality scores are on the '
          '1--10 rubric. Table~2 of the main report comes from the first grading session. '
          'Paper-prompt counts use the original PDF-prompt protocol.',
          ['Shape', 'Paper /24', 'New /30', 'Grammar', 'Consistency',
           r'\shortstack{Plot\\coherence}', 'Creativity'], rows,
          'lp{1.08in}p{1.08in}rrrr', e1 + c9)
    contrasts = bundle['cohort_contrasts']
    cells = [[r['configuration'],
              (r['panel'] + ' successes' if r['metric'] == 'successes'
               else r['metric'].split('/')[-1].replace('_', ' ')),
              number(r, signed=True),
              '[' + number(r, 'ci95_low', signed=True) + ', '
              + number(r, 'ci95_high', signed=True) + ']']
             for r in contrasts]
    table('cohort_contrasts', 'Second grading session: all 14 configuration-minus-reference '
          'contrasts. Saved 95\\% paired-$t$ intervals across five paired seeds (four degrees '
          'of freedom); success differences are counts, quality differences are score points. '
          'Paper- and all-prompt success contrasts use the original PDF-prompt protocol.',
          ['Shape', 'Endpoint', 'Mean', '95\\% CI'], cells,
          'lp{1.0in}rp{1.2in}', contrasts)


def reliability_table(bundle, table):
    """Copy cohort agreement, denominator and adjudication/refusal metadata."""
    source = bundle['cohort_reliability']
    cells = [[('Prompt labels' if r['pool'] == 'e1' else r['dimension'].replace('_', ' ')),
              r['count'], number(r, 'raw_agreement'), number(r, 'weighted_kappa'),
              r['adjudication_trigger_count'] + '/' + r['item_count'],
              r['one_judge_refused_count'], r['refused_count']] for r in source]
    table('cohort_reliability', 'Second grading session: Flash--Sonnet agreement on jointly '
          'scored items; adjudication counts and refusals refer to each whole pool, '
          'so story-pool counts repeat across dimensions. No both-judge or Argon '
          'refusals remain.',
          ['Endpoint', 'Joint $n$', 'Agreement', '$\\kappa_w$',
           'Adjudicated', r'\shortstack{One-judge\\refusals}',
           r'\shortstack{Resolved\\refusals}'], cells, 'lrrrrrr', source)


def overlap_tables(bundle, table, record, data):
    """Format overlap cells and calculate only differences between stored means."""
    source = bundle['cohort_overlap_summary']
    rows, differences = [], []
    for measure in MEASURES:
        cells = [measure]
        for shape in SHAPES:
            pair = [select(source, configuration=shape, measure=measure,
                           sample_set=track, decoding='greedy')
                    for track in ['train_original_v1', 'val']]
            cells.append(' / '.join(number(r) for r in pair))
            if shape != SHAPES[0]:
                for row in pair:
                    ref = select(source, configuration=SHAPES[0], measure=measure,
                                 sample_set=row['sample_set'], decoding='greedy')
                    differences.append(dict(configuration=shape, measure=measure,
                                            track=row['sample_set'],
                                            absolute_difference=abs(float(row['mean'])
                                                                    - float(ref['mean']))))
        rows.append(cells)
    table('cohort_overlap', 'Judge-free overlap: greedy, train / validation, in the '
          'layout and definitions of the main report Table 2. Values are five-seed means.',
          ['Measure', *SHAPES], rows, 'lrrr', source)
    sensitivity = []
    for decoding, track in [('temp1', 'train_original_v1'), ('temp1', 'val'),
                            ('greedy', 'train_cleaned'), ('temp1', 'train_cleaned')]:
        for measure in MEASURES:
            sensitivity.append([track.replace('train_original_v1', 'train V1')
                                .replace('train_cleaned', 'train cleaned'),
                                'temperature 1' if decoding == 'temp1' else 'greedy',
                                measure] + [number(select(source, configuration=shape,
                                    sample_set=track, decoding=decoding, measure=measure))
                                            for shape in SHAPES])
    table('cohort_overlap_sensitivity', 'Judge-free overlap sensitivities: temperature 1 '
          'on the original training and validation tracks, plus the cleaned training '
          'track under both decoding settings. Five-seed means.',
          ['Track', 'Decoding', 'Measure', *SHAPES], sensitivity, 'lllrrr', source)
    maximum = max(differences, key=lambda r: r['absolute_difference'])
    data['arithmetic']['cohort_overlap'] = dict(maximum=maximum, differences=differences)
    record('cohort_overlap_distance', source, {'displayed_rows': [[
        'Maximum absolute difference of follow-up minus reference, greedy train/validation',
        f"{maximum['absolute_difference']:.6f}", 'about 0.01',
        maximum['configuration'], maximum['measure'], maximum['track']]]})
    print('Maximum greedy train/validation overlap difference:',
          f"{maximum['absolute_difference']:.12f}")
    return maximum['absolute_difference']


def absent_table(bundle, table):
    """Copy all stored absent n-gram shares with explicit pooling and track labels."""
    source, rows = bundle['cohort_absent_summary'], []
    for shape in SHAPES:
        for track in ['train_original_v1', 'val']:
            for decoding in ['greedy', 'temp1']:
                for role in ['generation', 'original']:
                    cells = [shape, 'train' if track == 'train_original_v1' else 'val',
                             decoding, 'G' if role == 'generation' else 'O']
                    for k in ['2', '3', '4', '5']:
                        cells.append(' / '.join(number(select(source, configuration=shape,
                            track=track, decoding=decoding, role=role, k=k, estimator=e),
                            digits=4) for e in ['occurrence', 'distinct_global',
                                               'distinct_per_story']))
                    rows.append(cells)
    table('cohort_absent', 'Judge-free absent $n$-gram shares, five-seed means. Each cell: '
          'pooled occurrence / global distinct / mean per-story distinct. G=generated '
          'ending, O=original ending; train=original V1 training track; temp1=temperature 1. '
          'All shares use the original V1 training corpus.',
          ['Shape', 'Track', 'Decoding', 'Role', '$n=2$', '$n=3$', '$n=4$', '$n=5$'],
          rows, 'llllrrrr', source)


def prompt_regrade_tables(bundle, table):
    """Transcribe session stage counts and Argon's matched transition matrix."""
    source = bundle['regrade_e1_summary']
    first = select(source, session='first grading session')
    second = select(source, session='second grading session')
    stages = [('Flash successes', 'primary_successes'),
              ('Sonnet successes', 'secondary_successes'),
              ('Both judges agree on success', 'both_judges_success'),
              ('Items adjudicated by Argon', 'adjudicated_count'),
              ('Resolved successes', 'resolved_successes')]
    cells = [[name, first[key], second[key]] for name, key in stages]
    cells.insert(4, ['Success--partial disagreements resolved to success'] +
                 [r['success_partial_resolved_to_success'] + ' / '
                  + r['success_partial_total'] for r in [first, second]])
    for panel in ['paper', 'new', 'all']:
        cells.append([f"Five-seed mean, {panel} /{first[f'resolved_{panel}_denominator_per_seed']}"]
                     + [number(r, 'resolved_' + panel + '_mean', 1) for r in [first, second]])
    table('regrade_prompt', 'Same reference text in both grading sessions: '
          '270 matched prompt items. Counts are successes except where stated.',
          ['Stage', 'First grading session', 'Second grading session'],
          cells, 'p{3.0in}rr', source)
    transitions = [r for r in bundle['regrade_e1_transitions']
                   if r['stage'] == 'adjudicator']
    labels = ['success', 'partial', 'failure', 'judge_refused']
    rows = [[label.replace('judge_refused', 'Refused').capitalize()] +
            [select(transitions, first_session_label=label,
                    second_session_label=other)['count'] for other in labels]
            for label in labels]
    table('regrade_argon_transitions', 'Argon labels on the 40 items graded by Argon '
          'in both sessions. Rows: first grading session; columns: second grading session. '
          'The other adjudicated items were not graded by Argon in both sessions.',
          ['First / second', 'Success', 'Partial', 'Failure', 'Refused'],
          rows, 'lrrrr', transitions)


def quality_regrade_table(bundle, table):
    """Copy all stage/dimension summaries, distinguishing mean shift from item MAE."""
    source = bundle['regrade_c9_summary']
    rows = [[JUDGES[r['stage']], r['dimension'].replace('_', ' '),
             r['jointly_scored_count'], number(r, 'first_session_mean'),
             number(r, 'second_session_mean'), number(r, 'mean_signed_difference', signed=True),
             number(r, 'mean_absolute_difference'), number(r, 'identical_share')]
            for r in source]
    table('regrade_quality', 'Same 750 reference stories: means on jointly scored items. '
          'First/second refer to the first grading session/second grading session. '
          '$\\Delta$=mean signed item difference (second minus first); MAE=mean absolute '
          'item difference, not the absolute shift of the means. Identical is the share '
          'of unchanged scores among jointly scored items.',
          ['Stage', 'Dimension', '$n$', 'First', 'Second', '$\\Delta$', 'MAE', 'Identical'],
          rows, 'llrrrrrr', source)
    r = source[0]
    table('regrade_quality_triggers', 'Same 750 reference stories: adjudication triggers '
          'count stories once even when multiple dimensions are disputed.',
          ['Stage', 'First grading session', 'Second grading session'],
          [['Items adjudicated by Argon', r['first_session_adjudication_trigger_count'],
            r['second_session_adjudication_trigger_count']]], 'lrr', source)


def version_table(bundle, table):
    """Display recorded client versions as metadata, without attributing a cause."""
    versions, rows = bundle['summary']['client_versions'], []
    for pool in ['e1', 'c9']:
        for stage in ['primary', 'secondary', 'adjudicator']:
            cells = [('Prompts' if pool == 'e1' else 'Stories'), JUDGES[stage]]
            for session in [1, 2]:
                cells.append('; '.join(r['cli_version']
                                      for r in versions[f'{pool}_session_{session}'][stage]))
            rows.append(cells)
    source = [{'_source': BASE + '/cohort_summary.json',
               '_field': 'client_versions.{e1,c9}_session_{1,2}.{primary,secondary,adjudicator}'
                         '[].cli_version'}]
    table('cohort_client_versions', 'Recorded client versions by pool, judge and session. '
          'These are whole-pool version inventories; the first grading session also '
          'contained configurations outside the matched reference subset.',
          ['Pool', 'Judge', 'First grading session', 'Second grading session'], rows,
          'llp{1.75in}p{1.75in}', source)


def regrade_arithmetic(bundle, record, data):
    """Record arithmetic of saved summary cells for prose and claims only."""
    transitions = [r for r in bundle['regrade_e1_transitions'] if r['stage'] == 'adjudicator'
                   and r['first_session_label'] != 'total'
                   and r['second_session_label'] != 'total']
    rank = {'failure': 0, 'partial': 1, 'success': 2}
    up = sum(int(r['count']) for r in transitions if r['first_session_label'] in rank
             and r['second_session_label'] in rank
             and rank[r['second_session_label']] - rank[r['first_session_label']] == 1)
    down = sum(int(r['count']) for r in transitions if r['first_session_label'] in rank
               and r['second_session_label'] in rank
               and rank[r['second_session_label']] < rank[r['first_session_label']])
    quality = [r for r in bundle['regrade_c9_summary'] if r['stage'] == 'resolved']
    shift = max(abs(float(r['mean_signed_difference'])) for r in quality)
    agreement = float(bundle['regrade_e1_summary'][0]['resolved_between_sessions_agreement'])
    data['arithmetic']['cohort_regrade'] = dict(argon_up_one=up, argon_down=down,
                                              max_resolved_mean_shift=shift,
                                              resolved_label_agreement=agreement)
    record('cohort_regrade_prose', transitions + quality + bundle['regrade_e1_summary'],
           {'displayed_rows': [['Argon up one / down', up, down],
                               ['Maximum resolved quality mean shift', shift, 'at most 0.08'],
                               ['Resolved prompt-label agreement', f'{100 * agreement:.0f}%']]})
    return up, down, shift, agreement


def request_identity_table(root, data, table):
    """Display only structured request-identity counts and qualified hash evidence."""
    identity = source_json(root, 'request_identity', data)
    names = {'gemini-3.8-flash-high': 'Flash',
             'claude-cli/claude-sonnet-5-5': 'Sonnet', 'gemini-4-argon-high': 'Argon'}
    rows, sources = [], []
    for pool, result in identity['pools'].items():
        for judge in result['judges']:
            equal = judge['configuration_file_hashes_equal']
            rows.append(['Prompts' if pool == 'e1' else 'Stories', names[judge['judge']],
                         f"{judge['items_compared']}/{judge['overlapping_items']}",
                         judge['requests_identical'], judge['requests_differing'],
                         judge['items_not_comparable'],
                         'unknown' if equal is None else ('yes' if equal else 'no')])
            sources.append(dict(judge, _source=BASE + '/request_identity.json',
                                _field=f'pools.{pool}.judges[].items_compared, overlapping_items, '
                                'requests_identical, requests_differing, items_not_comparable, '
                                'configuration_file_hashes_equal, reasons'))
    table('cohort_request_identity', 'Stored requests after replacing only the scored item '
          'identifier: compared / overlapping items, identical and differing requests, '
          'unavailable comparisons, and equality of recorded configuration-file hashes.',
          ['Pool', 'Judge', 'Compared', 'Identical', 'Differing', 'Unavailable', 'Hashes equal'],
          rows, 'llrrrrl', sources)


def prose(maximum, arithmetic):
    """Return source-grounded subsection text; all numeric tables are generated separately."""
    _, _, shift, _ = arithmetic  # prompt regrade arithmetic stays recorded, not displayed
    return r'''\clearpage
\subsubsection{Judged evaluation and overlap of the follow-up configurations}
\label{sec:cohort_judged}
The two follow-up configurations and the reference were graded as one cohort in the second grading session: three configurations with five seeds each (15 checkpoints), 810 prompt items and 2,250 stories. The reference generations were re-graded unchanged. The rubric, judges (Flash, Sonnet and Argon) and resolution rule were the same as in Supplement~F.1. Stored inputs and hashes are listed in \path{key-results/p012_backbone_control/cohort/cohort_manifest.json}.
\input{tables/cohort_reliability}
\input{tables/cohort_scores}
\input{tables/cohort_contrasts}
The $14\times192$ configuration has lower mean quality scores than the reference on all four dimensions, with all four intervals excluding zero. This is consistent in direction with its loss result. The $4\times368$ differences are small and positive ($+0.04$ to $+0.17$); only consistency ($+0.075$ [0.005, 0.144]) excludes zero. Paper- and new-prompt successes do not separate: every success contrast interval includes zero.

\input{tables/cohort_overlap}
Across the four overlap measures on the greedy original-training and validation tracks, the maximum absolute difference between either new configuration and the reference is ''' + f'{maximum:.6f}' + r''' (about 0.01).
\input{tables/cohort_overlap_sensitivity}
\input{tables/cohort_absent}

\clearpage
\subsubsection{Story-quality repeatability on identical reference outputs}
\label{sec:cohort_regrade}
The 750 reference stories with byte-identical text were scored in both the first grading session and the second grading session, matched by story identifier and draw.
\input{tables/regrade_quality}
Resolved story-quality means move by at most ''' + f'{shift:.3f}' + r''' (less than 0.08) score points across dimensions. Grammar changes from 5.195 to 5.162 and consistency from 3.748 to 3.773.
Models are compared only within a session; comparing the two sessions' scores of the reference's unchanged stories measures scoring repeatability.
'''


def render(root, read, data, table, record, tables):
    """Build cohort displays and prose from saved summaries with provenance."""
    bundle = load(root, read, data)
    score_tables(bundle, table)
    reliability_table(bundle, table)
    maximum = overlap_tables(bundle, table, record, data)
    absent_table(bundle, table)
    prompt_regrade_tables(bundle, table)
    quality_regrade_table(bundle, table)
    version_table(bundle, table)
    request_identity_table(root, data, table)
    arithmetic = regrade_arithmetic(bundle, record, data)
    (tables / 'cohort_section.tex').write_text(prose(maximum, arithmetic))
    summary_source = {'_source': BASE + '/cohort_summary.json',
                      '_field': 'commit_sha, within_cohort_rule, reference_matched_counts'}
    record('cohort_composition', bundle['cohort_e1_summary'] + bundle['cohort_reliability']
           + [summary_source],
           {'displayed_rows': [['Models / configurations / seeds', '15 / 3 / 5'],
                               ['Prompt items / stories', '810 / 2250'],
                               ['Aggregation version', bundle['summary']['commit_sha']],
                               ['Within-cohort rule', bundle['summary']['within_cohort_rule']]]})
