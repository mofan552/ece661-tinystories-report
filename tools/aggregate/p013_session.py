"""Verified paper sensitivity presentations, historical joins and repeatability."""

from collections import defaultdict
from pathlib import Path

from tools.judge.protocol import confusion_and_kappa
from tools.judge.runtime_segments import frozen_identity, runtime_segments
from tools.paper_figs.common import LABELS, judge
from tools.paper_figs.cuts import sentence_cut, word_cut
from tools.paper_figs.matching import QUOTES
from tools.paper_figs.p013_inputs import prompt_group
from tools.paper_figs.scored_pool import paired_label

from tinystories.eval.samples import json_rows
from tinystories.io_utils import config_hash, file_info, read_json

ARMS = ('pdf', 'ascii')
# Registered in key-results/p013_repro_fix/deviation_2_adjudicator_timeout.md.
P013_REQUEST_LIMITS = {'gemini-4-neon-high': '300s', 'claude-cli/claude-sonnet-5-5': None,
                       'gemini-4-carbon-high': '1800s'}
VARIANTS = ('printed', 'full', 'word_cut', 'sentence_cut')
FIRST_RUNS = {'printed': 'eval-20261110-paper_fig9_11',
              'word_cut': 'eval-20261110-paper_fig9_11_truncated',
              'released': 'eval-20261109-judge_e1_released', 'own': 'eval-20261109-judge_e1_ours'}


def presentations(pool, prompts):
    """Index physical scored rows by logical presentation, checking private arm and alias metadata."""
    indexed = {}
    for row in pool['rows']:
        key = pool['key'][row['item_id']]
        model, pid, arm, variant = (key[k] for k in ('base_model', 'prompt_id', 'arm', 'variant'))
        prompt = prompts[pid]
        group = prompt_group(prompt['text'])
        display = key['display_arm']
        crossed = key['crossed']
        model_key = f'{model}-{arm}-{variant}'
        if crossed:
            model_key = f'{model}-{arm}-display-{display}-full'
            if (not key['column'] or variant != 'full' or group == 'ascii' or key['aliases']
                    or key['repeat_of'] is not None):
                raise ValueError('Invalid crossed presentation')
        if (type(crossed) is not bool or display not in ARMS or crossed != (display != arm)
                or key['generation_arm'] != arm or arm not in ARMS or variant not in (*VARIANTS, 'repeat')
                or key['model_key'] != model_key
                or row['prompt'] != (prompt['text'] if display == 'pdf' else prompt['text'].translate(QUOTES))
                or row['category'] != prompt['category'] or group != key['prompt_group']
                or key['shared_ascii'] != (group == 'ascii' and variant != 'repeat')):
            raise ValueError(f'Invalid pool presentation at {model}/{pid}/{arm}/{variant}')
        aliases = key['aliases']
        if (not isinstance(aliases, list) or any(a not in ('word_cut', 'sentence_cut') for a in aliases)
                or aliases and variant not in ('full', 'word_cut')):
            raise ValueError('Invalid aliases for generated presentations')
        for name in ('crossed_full' if crossed else variant, *aliases):
            identity = model, pid, arm, name
            if identity in indexed:
                raise ValueError(f'Duplicate graded presentation {identity}')
            indexed[identity] = row
    return indexed


def verify_printed_and_cuts(indexed, cells, columns, prompts):
    """Check registered print text, literal cuts and one grade per distinct generated presentation."""
    for cell in cells:
        model, pid = columns[cell['column_header']], cell['row_prompt_id']
        printed = cell['continuation']
        arms = ('pdf',) if prompt_group(prompts[pid]['text']) == 'ascii' else ARMS
        for arm in arms:
            key = model, pid, arm
            mapped = printed if arm == 'pdf' else printed.translate(QUOTES)
            if indexed[*key, 'printed']['completion'] != mapped:
                raise ValueError(f'Printed presentation differs from frozen cell {key}')
            full = indexed[*key, 'full']['completion']
            words = len(printed.split())
            items = {}
            for variant, text in [('full', full), ('word_cut', word_cut(full, words)),
                                  ('sentence_cut', sentence_cut(full, words))]:
                row = indexed[*key, variant]
                if row['completion'] != text or items.setdefault(text, row['item_id']) != row['item_id']:
                    raise ValueError(f'Cut text or deduplicated presentation differs at {key}/{variant}')


def check_repeat(pool, primary, duplicate):
    """Verify independently blinded duplicate links and the exact same judge-visible payload."""
    if (primary['item_id'] == duplicate['item_id']
            or pool['key'][duplicate['item_id']]['repeat_of'] != primary['item_id']
            or any(primary[k] != duplicate[k] for k in ('prompt', 'completion', 'category'))):
        raise ValueError('Repeat is not the linked byte-identical PDF full item')
    return paired_label(duplicate)


def transition_grid(pool, prompts, columns, own, indexed, labels=None):
    """Expand shared/aliased grades into the registered grid, checking each scheduled repeat."""
    def grade(item):
        """Resolve the chosen judge for this physical presentation."""
        return paired_label(item) if labels is None else labels[item['item_id']]

    used, output = set(), []
    public = {i['item_id']: i for i in pool['items']}
    for column, model in [*columns.items(), *((None, m) for m in own)]:
        for pid, prompt in prompts.items():
            group = prompt_group(prompt['text'])
            row = {'model': model, 'column': column, 'prompt_id': pid, 'category': prompt['category'],
                   'prompt_group': group, 'shared_unchanged': group == 'ascii'}
            for arm in ARMS:
                for variant in VARIANTS if column else ('full',):
                    identity = model, pid, ('pdf' if group == 'ascii' else arm), variant
                    if identity not in indexed:
                        raise ValueError(f'Missing graded item {identity}')
                    row[f'{variant}_{arm}'] = grade(indexed[identity])
                    used.add(identity)
                if column and group != 'ascii':
                    cross = model, pid, arm, 'crossed_full'
                    off = indexed.get(cross)
                    on = indexed[model, pid, arm, 'full']
                    if (off is None or off['item_id'] == on['item_id'] or off['prompt'] == on['prompt']
                            or off['completion'] != on['completion']
                            or public[off['item_id']]['rubric'] != public[on['item_id']]['rubric']):
                        raise ValueError(f'Missing or inconsistent crossed full presentation {cross}')
                    row[f'crossed_full_{arm}'] = grade(off)
                    used.add(cross)
            if column and group == 'ascii':
                identity = model, pid, 'pdf', 'repeat'
                if identity not in indexed:
                    raise ValueError(f'Missing repeat {identity}')
                repeat = indexed[identity]
                full = indexed[model, pid, 'pdf', 'full']
                if public[full['item_id']]['rubric'] != public[repeat['item_id']]['rubric']:
                    raise ValueError('Repeat rubric differs from the primary presentation')
                check_repeat(pool, full, repeat)
                row['repeat_pdf'] = grade(repeat)
                used.add(identity)
            output.append(row)
    if used != set(indexed):
        raise ValueError('Unexpected graded items outside the registered pool')
    return output


def historical_files(path):
    """Describe the final report and the item/checkpoint files used for the Sonnet-only join."""
    directory = Path(path).parent
    return {'final': file_info(path), 'items': file_info(directory / 'items.jsonl'),
            'sonnet': file_info(judge.verdict_path(directory, judge.CLAUDE_JUDGE))}


def historical_sonnet(path):
    """Bind the old Sonnet checkpoint to its own anonymous item bytes and model identity."""
    directory = Path(path).parent
    items = list(json_rows(directory / 'items.jsonl'))
    saved = read_json(judge.verdict_path(directory, judge.CLAUDE_JUDGE))
    judge.validate_checkpoint(saved, items)
    identity = saved['identity']
    if (identity['protocol']['model_id'] != judge.CLAUDE_JUDGE or identity['protocol']['task'] != 'e1'
            or identity['items_sha256'] != config_hash(items)):
        raise ValueError('Historical Sonnet checkpoint does not match model, task or items')
    verdicts = {v['item_id']: v for v in judge.validate_verdicts(saved, items, 'e1')}
    return {i['item_id']: (i, verdicts[i['item_id']]) for i in items}


def historical_index(paths, expected, columns, *, with_sonnet=False):
    """Map four original final JSONLs to comparable presentations, excluding other models/prompts."""
    if set(paths) != set(FIRST_RUNS):
        raise ValueError(f'Expected first-session paths for {tuple(FIRST_RUNS)}')
    history = {}
    for source, path in paths.items():
        sonnet = historical_sonnet(path) if with_sonnet else None
        for row in json_rows(path):
            model = columns[row['column_header']] if source == 'printed' else row['model_key']
            variant = 'full' if source in ('own', 'released') else source
            identity = model, row['prompt_id'], 'pdf', variant
            if identity not in expected:
                continue
            if source == 'released' and model not in columns.values() or source == 'own' and model in columns.values():
                raise ValueError('Unexpected model in first-session cohort')
            if identity in history or row.get('task') != 'e1':
                raise ValueError(f'Duplicate or invalid first-session row {identity}')
            if row.get('status') != 'judge_refused' and row.get('label') not in LABELS:
                raise ValueError(f'Invalid first-session final label {identity}')
            if sonnet is not None:
                public, verdict = sonnet[row['item_id']]
                if any(public[k] != row[k] for k in ('prompt', 'category', 'completion')):
                    raise ValueError(f'Historical Sonnet payload differs at {identity}')
                row['sonnet_label'] = paired_label(verdict)
            history[identity] = row
    if set(history) != expected:
        raise ValueError(f'Missing first-session presentations: {sorted(expected - set(history))[:3]}')
    return history


def join_first_session(paths, indexed, rows, columns, *, history=None, sonnet=False):
    """Attach previous labels only for byte-identical PDF presentations and retain mismatch status."""
    expected = {k for k in indexed if k[2] == 'pdf' and k[3] in ('full', 'printed', 'word_cut')}
    if history is None:
        history = historical_index(paths, expected, columns)
    for row in rows:
        for variant in ('full', 'printed', 'word_cut') if row['column'] else ('full',):
            identity = row['model'], row['prompt_id'], 'pdf', variant
            old, new = history[identity], indexed[identity]
            if old['category'] != new['category']:
                raise ValueError(f'First-session category differs at {identity}')
            same = all(old[field] == new[field] for field in ('prompt', 'completion'))
            row[f'first_{variant}_identical'] = same
            row[f'first_{variant}_pdf'] = (old['sonnet_label'] if sonnet else paired_label(old)) if same else None


def pair_summary(pairs):
    """Describe paired ordinal labels, separating undefined scores and agreement denominators."""
    valid = [(a, b) for a, b in pairs if a in LABELS and b in LABELS]
    result = confusion_and_kappa([a for a, _ in valid], [b for _, b in valid])
    same = sum(a == b for a, b in valid)
    return result | {'scheduled': len(pairs), 'undefined_pairs': len(pairs) - len(valid),
                     'agreements': same, 'raw_agreement': same / len(valid) if valid else None,
                     'success_difference': sum((b == 'success') - (a == 'success') for a, b in valid)}


def comparison_pairs(row):
    """Yield named, directed comparisons between registered presentations of one model/prompt."""
    variants = VARIANTS if row['column'] else ('full',)
    for variant in variants:
        yield f'{variant}_pdf', f'{variant}_ascii'
        if row.get(f'first_{variant}_identical'):
            yield f'first_{variant}_pdf', f'{variant}_pdf'
    if row['column']:
        for arm in ARMS:
            for left, right in (('printed', 'full'), ('printed', 'word_cut'), ('printed', 'sentence_cut'),
                                ('full', 'word_cut'), ('full', 'sentence_cut'), ('word_cut', 'sentence_cut')):
                yield f'{left}_{arm}', f'{right}_{arm}'
        if 'repeat_pdf' in row:
            yield 'full_pdf', 'repeat_pdf'


def comparison_tables(rows, cells):
    """Summarize explicit paired transitions, pooled repeatability and author agreement by arm."""
    paired, authors = defaultdict(list), defaultdict(list)
    paper = {(r['column_header'], r['row_prompt_id']): r['paper_label'] for r in cells}
    for row in rows:
        panel = 'unchanged' if row['shared_unchanged'] else 'changed'
        for left, right in comparison_pairs(row):
            for group in ('all', panel):
                for model in ('all', row['model']):
                    paired[model, group, left, right].append((row[left], row[right]))
        if row['column']:
            author = paper[row['column'], row['prompt_id']]
            if author not in (*LABELS, 'unmapped'):
                raise ValueError(f'Invalid paper label {author!r}')
            for arm in ARMS:
                for group in ('all', panel):
                    authors[arm, group].append((author, row[f'printed_{arm}']))
    return ([{'model': model, 'panel': group, 'from': left, 'to': right, **pair_summary(values)}
             for (model, group, left, right), values in sorted(paired.items())],
            [{'arm': arm, 'panel': group, 'unmapped_author': sum(a not in LABELS for a, _ in values),
              'refused_judgment': sum(b is None for _, b in values), **pair_summary(values)}
             for (arm, group), values in sorted(authors.items())])


def judge_versions(directory, pool):
    """Check session-bound checkpoint histories and report each client's active versions and counts."""
    items = pool['items']
    panel_name = pool.get('panel', {}).get('name', 'v1')
    judges = judge.primary_judges(panel_name)
    adjudicator = judge.panel(panel_name)['adjudicator']
    first, second = (pool['raters'][j] for j in judges)
    pending = [i for i in items if judge.needs_adjudication(first[i['item_id']], second[i['item_id']], 'e1')]
    result, client_runtimes = {}, {}
    for name in (*judges, adjudicator):
        adjudicating = name == adjudicator
        population = pending if adjudicating else items
        path = judge.verdict_path(Path(directory), name, protocol='dual' if adjudicating else None)
        segments = []
        request_limit = None
        if population or path.exists():
            saved = read_json(path)
            identity = saved['identity']
            protocol = identity['protocol']
            request_limit = protocol.get('timeout')
            if panel_name == 'p013' and (request_limit != P013_REQUEST_LIMITS[name]
                                         or name == judge.CLAUDE_JUDGE and 'timeout' in protocol):
                raise ValueError(f'Unregistered request limit for {name}: {request_limit}')
            if (identity['protocol']['model_id'] != name or identity['items_sha256'] != config_hash(population)
                    or adjudicating and identity.get('source_judges') != judge.dual_sources(directory, panel_name)
                    or {v['item_id'] for v in saved['verdicts']} != {i['item_id'] for i in population}
                    or any(frozen_identity(h['identity']) != frozen_identity(identity)
                           for h in saved.get('runtime_history', []))):
                raise ValueError(f'Judge runtime identity or population mismatch: {name}')
            segments = runtime_segments(saved, population)
        if panel_name == 'p013' and len({s['cli_version'] for s in segments}) > 1:
            raise ValueError(f'Multiple client versions in p013 checkpoint: {name}')
        if segments and panel_name == 'p013':
            client = 'claude' if name == judge.CLAUDE_JUDGE else 'agy'
            runtime = identity['runtime']
            if (client_runtimes.setdefault(client, runtime) != runtime
                    or any(h['identity']['runtime'] != runtime for h in saved.get('runtime_history', []))):
                raise ValueError(f'Judge runtime changed within p013 session: {name}')
        versions = sorted({s['cli_version'] for s in segments if s['item_count']})
        result[name] = {'segments': segments, 'versions': versions, 'request_limit': request_limit,
                        'item_count': len(population),
                        'status': ('unused' if not versions else 'single' if len(versions) == 1 else 'multiple')}
    observed = {name: usage['segments'] for name, usage in result.items() if usage['segments']}
    if 'report' in pool and pool['report'].get('runtime_segments') != observed:
        raise ValueError('Saved report and judge checkpoint runtime segments differ')
    return result
