"""Compare archived P012 requests only; default dry run, explicit --apply publishes JSON.

Matching follows tools/aggregate/cohort_regrade.py and cohort_judges.cell_identity.
No model, judge, aggregation, subprocess or network code is imported or executed.
"""

import argparse
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = 'key-results/p012_backbone_control/cohort/request_identity.json'
EXPECTED_COUNTS = {'e1': 270, 'c9': 750}
REFERENCE_MODELS = {f'exp-20261109-ref-s{s}' for s in range(661, 666)}
JUDGES = ('gemini-3.8-flash-high', 'claude-cli/claude-sonnet-5-5',
          'gemini-4-argon-high__dual')
NAME = re.compile(r'[A-Za-z0-9_.-]+\Z')
ATTEMPT = re.compile(r'\d+_(plan|fallback|claude)\.json\Z')


class NotComparable(ValueError):
    """Carry a fixed, text-free reason code for unavailable comparison evidence."""


def unique_object(pairs):
    """Decode JSON key/value pairs; return an object or reject duplicate keys."""
    result = {}
    for key, value in pairs:
        if key in result:
            raise NotComparable('duplicate_json_key')
        result[key] = value
    return result


DECODER = json.JSONDecoder(object_pairs_hook=unique_object)


class StoredInputs:
    """Read stored files beneath one root, recording digests without exporting their contents."""

    def __init__(self, root):
        """Set the input root and initialize a relative-path digest ledger."""
        self.root = Path(root).resolve()
        self.digests = {}

    def path(self, name):
        """Resolve a relative input/output name; return its path or reject root escapes."""
        relative = Path(name)
        if relative.is_absolute() or '..' in relative.parts:
            raise NotComparable('unsafe_path')
        path = (self.root / relative).resolve()
        if not path.is_relative_to(self.root):
            raise NotComparable('unsafe_path')
        return path

    def read(self, name, *, lines=False):
        """Read and hash one JSON/JSONL snapshot; return parsed data with safe failures."""
        try:
            raw = self.path(name).read_bytes()
        except OSError as error:
            raise NotComparable('missing_or_unreadable_input') from error
        digest = hashlib.sha256(raw).hexdigest()
        key = Path(name).as_posix()
        if key in self.digests and self.digests[key] != digest:
            raise NotComparable('input_changed_during_comparison')
        self.digests[key] = digest
        try:
            text = raw.decode('utf-8')
            return ([DECODER.decode(line) for line in text.splitlines() if line.strip()]
                    if lines else DECODER.decode(text))
        except (UnicodeError, json.JSONDecodeError) as error:
            raise NotComparable('invalid_json') from error

    def evidence(self):
        """Return a deterministic digest of sorted relative-path/input-hash pairs, without text."""
        records = sorted(self.digests.items())
        digest = hashlib.sha256(json.dumps(records, separators=(',', ':')).encode()).hexdigest()
        return {'files_read': len(records), 'sha256': digest,
                'definition': 'SHA-256 of compact JSON sorted [relative path, file SHA-256] pairs'}


def pool_name(task, session):
    """Return the registered relative run path for an E1/C9 session."""
    if task not in EXPECTED_COUNTS or session not in (1, 2):
        raise NotComparable('unknown_pool')
    date, suffix = ('20261109', 'ours') if session == 1 else ('20261116', 'p012')
    return f'runs/eval-{date}-judge_{task}_{suffix}'


def reference_index(inputs, directory, task):
    """Return reference cells indexed by model/prompt/draw, rejecting ambiguous populations."""
    items = inputs.read(f'{directory}/items.jsonl', lines=True)
    private = inputs.read(f'{directory}/key.json')
    if not isinstance(private, dict) or private.get('task') != task:
        raise NotComparable('invalid_pool_key')
    key = private.get('key')
    if not isinstance(key, dict) or any(not isinstance(i, dict) for i in items):
        raise NotComparable('invalid_pool_items')
    ids = [i.get('item_id') for i in items]
    if any(not isinstance(uid, str) or not NAME.fullmatch(uid) for uid in ids):
        raise NotComparable('invalid_item_identifier')
    if len(set(ids)) != len(ids) or set(ids) != set(key):
        raise NotComparable('duplicate_or_unmatched_item_identifier')
    result = {}
    for item in items:
        row = key[item['item_id']]
        if not isinstance(row, dict):
            raise NotComparable('invalid_pool_key')
        if row.get('model_key') not in REFERENCE_MODELS:
            continue
        draw = next((row[k] for k in ('replicate', 'sample_index', 'seed')
                     if row.get(k) is not None), None)
        if not isinstance(row.get('prompt_id'), str) or draw is None:
            raise NotComparable('missing_prompt_or_draw')
        cell = (row['model_key'], row['prompt_id'], json.dumps(draw, sort_keys=True))
        if cell in result:
            raise NotComparable('duplicate_reference_cell')
        if any(not isinstance(item.get(k), str) for k in ('prompt', 'category', 'completion')):
            raise NotComparable('missing_reference_text')
        result[cell] = item
    return result


def reference_pairs(first, second, expected_count=None):
    """Return one-to-one item-ID pairs only if all reference cells and exact text match."""
    if not first or set(first) != set(second):
        raise NotComparable('reference_cells_do_not_match')
    if expected_count is not None and len(first) != expected_count:
        raise NotComparable('reference_count_mismatch')
    pairs = []
    for cell in sorted(first):
        a, b = first[cell], second[cell]
        if a['completion'].encode('utf-8') != b['completion'].encode('utf-8'):
            raise NotComparable('reference_completion_mismatch')
        if any(a[k] != b[k] for k in ('prompt', 'category')):
            raise NotComparable('reference_prompt_or_category_mismatch')
        pairs.append((a['item_id'], b['item_id']))
    return pairs


def discover_judges(inputs, directories):
    """Return required judges plus every additional verdict archive shared by both sessions."""
    names = []
    for directory in directories:
        base = inputs.path(f'{directory}/verdicts')
        found = {p.relative_to(base).with_suffix('').as_posix() for p in base.rglob('*.json')}
        names.append({n for n in found if all(NAME.fullmatch(p) for p in n.split('/'))})
    return sorted(set(JUDGES) | (names[0] & names[1]))


def verdict_ids(inputs, directory, judge):
    """Return unique recorded judge item IDs, without inspecting scores or response prose."""
    saved = inputs.read(f'{directory}/verdicts/{judge}.json')
    if not isinstance(saved, dict) or not isinstance(saved.get('verdicts'), list):
        raise NotComparable('invalid_verdict_layout')
    identity = saved.get('identity')
    protocol = identity.get('protocol') if isinstance(identity, dict) else None
    if not isinstance(protocol, dict):
        raise NotComparable('invalid_verdict_identity')
    if protocol.get('model_id') != judge.removesuffix('__dual'):
        raise NotComparable('judge_identity_mismatch')
    rows = saved['verdicts']
    if any(not isinstance(v, dict) or not isinstance(v.get('item_id'), str) for v in rows):
        raise NotComparable('invalid_verdict_identifiers')
    ids = [v['item_id'] for v in rows]
    if len(ids) != len(set(ids)):
        raise NotComparable('duplicate_verdict_identifiers')
    return set(ids)


def identifier_span(text, uid):
    """Find only the top-level scored item_id JSON value token; return its character span."""
    boundaries = list(re.finditer(r'(?:\A|\n)SCORED ITEMS:\n', text))
    if len(boundaries) != 1:
        raise NotComparable('scored_payload_boundary_unavailable')
    start = boundaries[0].end()
    start += len(text[start:]) - len(text[start:].lstrip())
    try:
        payload, _ = DECODER.raw_decode(text, start)
        if not isinstance(payload, list) or len(payload) != 1 or not isinstance(payload[0], dict):
            raise NotComparable('scored_payload_not_single_item')
        if payload[0].get('item_id') != uid:
            raise NotComparable('request_item_id_mismatch')
        position = start + 1
        position += len(text[position:]) - len(text[position:].lstrip())
        position += 1  # Opening brace of the single item object, validated above.
        while True:
            position += len(text[position:]) - len(text[position:].lstrip())
            key, position = DECODER.raw_decode(text, position)
            position += len(text[position:]) - len(text[position:].lstrip())
            position += 1  # Colon; full payload has already passed the JSON decoder.
            position += len(text[position:]) - len(text[position:].lstrip())
            value_start = position
            _, position = DECODER.raw_decode(text, position)
            if key == 'item_id':
                return value_start, position
            position += len(text[position:]) - len(text[position:].lstrip())
            position += 1  # Comma; the item_id field is known to exist.
    except (json.JSONDecodeError, IndexError) as error:
        raise NotComparable('invalid_request_payload') from error


def request_text(record, uid, kind):
    """Return exact system/user text segments, removing only the scored item identifier token."""
    command = record.get('command') if isinstance(record, dict) else None
    if (not isinstance(command, list) or not all(isinstance(v, str) for v in command)
            or command.count('-p') != 1 or command.count('--system-prompt') > 1):
        raise NotComparable('request_text_unavailable')
    try:
        user = command[command.index('-p') + 1]
        system = (command[command.index('--system-prompt') + 1]
                  if '--system-prompt' in command else None)
    except IndexError as error:
        raise NotComparable('request_text_unavailable') from error
    if kind == 'claude' and system is None:
        raise NotComparable('request_text_unavailable')
    start, end = identifier_span(user, uid)
    return system, user[:start], user[end:]


def configuration_hashes(record):
    """Return recorded configuration-path/hash pairs; never infer hashes from client versions."""
    runtime = record.get('runtime')
    configs = runtime.get('configuration_files') if isinstance(runtime, dict) else None
    if not isinstance(configs, dict) or not configs:
        raise NotComparable('configuration_file_hashes_not_recorded')
    result = []
    for path, value in configs.items():
        if value is None:
            result.append((path, None))
        elif (isinstance(value, dict) and isinstance(value.get('sha256'), str)
              and re.fullmatch(r'[0-9a-fA-F]{64}', value['sha256'])):
            result.append((path, value['sha256']))
        else:
            raise NotComparable('invalid_configuration_file_hash')
    if all(value is None for _, value in result):
        raise NotComparable('configuration_file_hashes_not_recorded')
    return tuple(sorted(result))


def stored_request(inputs, directory, judge, uid):
    """Read all attempts for an item; return unambiguous text and separately available hashes."""
    base = inputs.path(f'{directory}/raw/{judge}/{uid}')
    paths = sorted(base.iterdir()) if base.is_dir() else []
    paths = [p for p in paths if p.name != '.DS_Store']
    if not paths:
        raise NotComparable('missing_requests')
    texts, configs, errors = set(), set(), set()
    for path in paths:
        match = ATTEMPT.fullmatch(path.name)
        if not path.is_file() or not match:
            raise NotComparable('unsupported_request_layout')
        if judge.startswith('claude-cli/') != (match[1] == 'claude'):
            raise NotComparable('unsupported_request_layout')
        record = inputs.read(path.relative_to(inputs.root))
        texts.add(request_text(record, uid, match[1]))
        try:
            configs.add(configuration_hashes(record))
        except NotComparable as error:
            errors.add(str(error))
    if len(texts) != 1:
        raise NotComparable('ambiguous_requests')
    if len(configs) > 1:
        errors.add('ambiguous_configuration_hashes_across_attempts')
    return next(iter(texts)), (next(iter(configs)) if len(configs) == 1 and not errors else None), errors


def reason_rows(counts):
    """Return sorted reason/count records from fixed reason codes."""
    return [{'reason': reason, 'items': count} for reason, count in sorted(counts.items())]


def empty_row(judge):
    """Return a zero-count, explicitly unavailable comparison row for a stored judge key."""
    return {'judge': judge.removesuffix('__dual'), 'storage_key': judge,
            'status': 'not_comparable', 'overlapping_items': 0, 'items_compared': 0,
            'requests_identical': 0, 'requests_differing': 0, 'items_not_comparable': 0,
            'reasons': [], 'configuration_file_hashes_equal': None,
            'configuration_hash_comparison': {'status': 'not_comparable', 'items_compared': 0,
                'equal': 0, 'differing': 0, 'unavailable': 0, 'reasons': []}}


def compare_judge(inputs, directories, judge, pairs):
    """Compare one judge on joint recorded verdict IDs; return counts and safe failure reasons."""
    row = empty_row(judge)
    try:
        ids = [verdict_ids(inputs, d, judge) for d in directories]
    except NotComparable as error:
        row['reasons'] = [{'reason': str(error), 'items': 0}]
        return row
    joint = [(a, b) for a, b in pairs if a in ids[0] and b in ids[1]]
    row['overlapping_items'] = len(joint)
    reasons, config_reasons = Counter(), Counter()
    hashes = row['configuration_hash_comparison']
    for pair in joint:
        try:
            a, b = [stored_request(inputs, d, judge, uid)
                    for d, uid in zip(directories, pair, strict=True)]
        except NotComparable as error:
            reasons[str(error)] += 1
            hashes['unavailable'] += 1
            config_reasons['request_evidence_unavailable'] += 1
            continue
        row['items_compared'] += 1
        row['requests_identical' if a[0] == b[0] else 'requests_differing'] += 1
        if a[1] is None or b[1] is None:
            hashes['unavailable'] += 1
            config_reasons.update(a[2] | b[2])
        else:
            hashes['items_compared'] += 1
            hashes['equal' if a[1] == b[1] else 'differing'] += 1
    row['items_not_comparable'] = len(joint) - row['items_compared']
    row['status'] = 'comparable' if joint and not reasons else 'not_comparable'
    row['reasons'] = reason_rows(reasons) if joint else [{'reason': 'no_overlapping_items', 'items': 0}]
    hashes['reasons'] = reason_rows(config_reasons) if joint else row['reasons']
    if joint and hashes['unavailable'] == 0:
        hashes['status'] = 'comparable'
        row['configuration_file_hashes_equal'] = hashes['differing'] == 0
    elif hashes['differing']:
        row['configuration_file_hashes_equal'] = False
    return row


def compare_pool(inputs, task, expected_count=None):
    """Compare two stored sessions of a pool; return per-judge results, never raw text."""
    directories = [pool_name(task, session) for session in (1, 2)]
    judges = discover_judges(inputs, directories)
    result = {'status': 'not_comparable', 'reference_matched_count': 0,
              'sessions': directories, 'judges': []}
    try:
        first, second = [reference_index(inputs, d, task) for d in directories]
        pairs = reference_pairs(first, second, expected_count)
    except NotComparable as error:
        result['reason'] = str(error)
        result['judges'] = [empty_row(j) for j in judges]
        for row in result['judges']:
            row['reasons'] = [{'reason': str(error), 'items': 0}]
        return result
    result['reference_matched_count'] = len(pairs)
    result['judges'] = [compare_judge(inputs, directories, j, pairs) for j in judges]
    if all(row['status'] == 'comparable' for row in result['judges']):
        result['status'] = 'comparable'
    return result


def build(root):
    """Return both pool comparisons and input provenance using read-only local file access."""
    inputs = StoredInputs(root)
    pools = {task: compare_pool(inputs, task, n) for task, n in EXPECTED_COUNTS.items()}
    return {'schema_version': 1, 'status': 'complete', 'pools': pools,
            'reference_matched_counts': {task: p['reference_matched_count'] for task, p in pools.items()},
            'matching': 'Reference model_key, prompt_id, draw (replicate/sample_index/seed); '
                        'exact UTF-8 completion and unchanged prompt/category, as in aggregation.',
            'normalization': 'Only the top-level scored item_id JSON value token is replaced; '
                             'all other user and system text is compared exactly.',
            'attempt_policy': 'Compare all stored attempts only if their normalized text agrees; '
                              'otherwise not_comparable. Configuration hashes are checked separately.',
            'configuration_policy': 'Compare recorded configuration_files path/SHA-256 maps; '
                                    'absent or ambiguous hashes are unknown, never inferred equal.',
            'input_evidence': inputs.evidence()}


def main(argv=None):
    """Compare stored inputs; print a safe summary and write only the fixed output with --apply."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args(argv)
    try:
        result = build(args.root)
        if args.apply:
            output = StoredInputs(args.root).path(OUTPUT)
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    except (NotComparable, OSError) as error:
        reason = str(error) if isinstance(error, NotComparable) else 'unreadable_or_unwritable_artifact'
        print(json.dumps({'status': 'error', 'reason': reason}))
        return 1
    print(json.dumps({'status': 'written' if args.apply else 'dry_run', 'output': OUTPUT,
                      'reference_matched_counts': result['reference_matched_counts'],
                      'pools': result['pools']}, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
