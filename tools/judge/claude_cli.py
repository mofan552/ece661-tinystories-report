"""Isolated Claude subscription requests with model/usage guards and resumable quota stops."""

import json
import os
import re
import subprocess
import tempfile
from pathlib import Path

MODEL = 'claude-sonnet-5-5'
JUDGE_ID = f'claude-cli/{MODEL}'
FLAGS = ['--model', MODEL, '--effort', 'medium', '--tools', '', '--setting-sources', '']
TAIL_FLAGS = ['--no-session-persistence', '--strict-mcp-config', '--disable-slash-commands',
              '--output-format', 'stream-json', '--verbose']
LIMIT = re.compile(r'usage[_ -]?limit|rate[_ -]?limit|resource_exhausted|quota|'
                   r'(?:hit|reached|exceeded).{0,30}\blimit|limit.{0,25}(?:reached|exceeded)', re.I)


class UsageLimit(ValueError):
    """Signal a subscription limit: stop queued work and preserve checkpoints for later resume."""


class IsolationError(ValueError):
    """Reject unverifiable or unexpected init isolation without retrying the attempt."""


def token_ceiling(task, value=None):
    """Return a positive custom input-token ceiling or the frozen per-task default."""
    value = (6000 if task == 'e1' else 12000) if value is None else value
    if type(value) is not int or value < 1:
        raise ValueError('input token ceiling must be a positive integer')
    return value


def resolve_claude(value=None):
    """Resolve a binary path, never a shell alias; return explicit/env/default installed path."""
    path = Path(value or os.environ.get('CLAUDE_JUDGE_BIN') or
                Path.home() / '.local/bin/claude').expanduser().resolve()
    if not path.is_file() or not os.access(path, os.X_OK):
        raise ValueError(f'claude executable missing: {path}')
    return str(path)


def runtime_identity(executable):
    """Record the CLI version using devnull and a fresh empty cwd; return backend identity."""
    with tempfile.TemporaryDirectory(prefix='p005_claude_version_') as temporary:
        response = subprocess.run([executable, '--version'], stdin=subprocess.DEVNULL,
                                  cwd=temporary, capture_output=True, text=True,
                                  timeout=30, check=False)
    if response.returncode != 0 or not response.stdout.strip():
        raise ValueError('Cannot record claude --version')
    return {'backend': 'claude-cli', 'executable': executable,
            'claude_version': response.stdout.strip(), 'version_command': [executable, '--version'],
            'isolation': 'fresh empty cwd; devnull stdin; no tools/settings/session persistence'}


def protocol_identity(task, runtime, ceiling):
    """Return additional CLI protocol fields; args are runtime and ceiling, result is a dict."""
    return {'backend': 'claude-cli', 'model': MODEL, 'effort': 'medium',
            'cli_version': runtime['claude_version'], 'flags': FLAGS + ['--system-prompt',
                '<task template + calibration>'] + TAIL_FLAGS,
            'input_token_ceiling': token_ceiling(task, ceiling), 'stdin': '/dev/null',
            'temperature': 'claude_cli_default', 'retries': 3,
            'tool_policy': 'empty tools/MCP/slash commands and exact model verified from system/init',
            'isolation': runtime['isolation']}


def usage_counts(envelope):
    """Return total input (including both cache counts) and output tokens from CLI usage."""
    usage = envelope.get('usage')
    if isinstance(usage, dict) and 'input_tokens' in usage:
        counts = [usage.get(k, 0) for k in ('input_tokens', 'cache_read_input_tokens',
                                          'cache_creation_input_tokens', 'output_tokens')]
    else:
        usage = list(envelope.get('modelUsage', {}).values())
        if not usage or any(not isinstance(v, dict) or 'inputTokens' not in v for v in usage):
            raise ValueError('Missing reported input token usage')
        counts = [sum(v.get(k, 0) for v in usage) for k in
                  ('inputTokens', 'cacheReadInputTokens', 'cacheCreationInputTokens', 'outputTokens')]
    if any(type(n) is not int or n < 0 for n in counts):
        raise ValueError('Invalid token usage')
    return sum(counts[:3]), counts[3]


def stream_result(record):
    """Archive init and select one terminal result from newline-delimited CLI events."""
    events, init, results = [], [], []
    try:
        for line in record['stdout'].splitlines():
            if not line.strip():
                continue
            event = json.loads(line)
            if not isinstance(event, dict):
                raise ValueError('Expected Claude stream-json event object')
            events.append(event)
            if event.get('type') == 'system' and event.get('subtype') == 'init':
                init.append(event)
                record['init_event'] = init[0]
                validate_init(init)
            if event.get('type') == 'result':
                results.append(event)
    except IsolationError:
        raise
    except ValueError:
        if LIMIT.search(record['stderr']) or LIMIT.search(record['stdout']):
            raise UsageLimit('Claude usage limit; checkpoint saved, resume later') from None
        raise
    if LIMIT.search(record['stderr']) or any(e.get('is_error') and LIMIT.search(str(e)) for e in events):
        raise UsageLimit('Claude usage limit; checkpoint saved, resume later')
    if not init:
        raise IsolationError('Claude isolation: expected exactly one system/init event, got 0')
    if len(results) != 1 or events[-1] is not results[0]:
        raise ValueError('Expected exactly one final Claude result event')
    return results[0]


def validate_init(events):
    """Require one init event with empty inventories and exact model; return None or fail closed."""
    if len(events) != 1:
        raise IsolationError(f'Claude isolation: expected exactly one system/init event, got {len(events)}')
    for field in ('tools', 'mcp_servers', 'slash_commands'):
        if events[0].get(field) != []:
            raise IsolationError(f'Claude isolation: init {field} must equal []; got {events[0].get(field)!r}')
    if events[0].get('model') != MODEL:
        raise IsolationError(f'Claude isolation: init model must equal {MODEL}; got {events[0].get("model")!r}')


def parse_envelope(record):
    """Validate stream init, record final metadata and enforce model/usage guards; return result."""
    envelope = stream_result(record)
    record.update({k: envelope.get(k) for k in ('usage', 'modelUsage', 'duration_api_ms',
                                              'terminal_reason', 'stop_reason')})
    reasons = ' '.join(str(envelope.get(k, '')) for k in
                       ('terminal_reason', 'stop_reason', 'error', 'errors'))
    result = str(envelope.get('result', ''))
    if envelope.get('is_error') or record['returncode'] != 0 or '"verdicts"' not in result:
        reasons += ' ' + str(envelope.get('result', ''))
    if LIMIT.search(reasons):
        raise UsageLimit('Claude usage limit; checkpoint saved, resume later')
    models = envelope.get('modelUsage', {})
    record['resolved_models'] = list(models) if isinstance(models, dict) else []
    record['input_tokens'], record['output_tokens'] = usage_counts(envelope)
    if not record['resolved_models'] or any(not m.startswith(MODEL) for m in models):
        raise ValueError(f'Unexpected resolved model: {record["resolved_models"]}')
    if record['input_tokens'] > record['input_token_ceiling']:
        raise ValueError('Claude input token ceiling exceeded (isolation guard)')
    safety = (envelope.get('terminal_reason') or envelope.get('stop_reason')) in (
        'refusal', 'safety', 'content_filter', 'safety_refusal')
    if (record['returncode'] != 0 or envelope.get('is_error')) and not safety:
        raise ValueError(f'Claude failed: {record["returncode"]}; {envelope.get("result")}')
    return envelope


def request(executable, system, user, raw_path, runtime, ceiling):
    """Run one isolated request and archive all raw output/metadata even on validation failure."""
    with tempfile.TemporaryDirectory(prefix='p005_claude_judge_') as temporary:
        command = [executable, '-p', user, *FLAGS, '--system-prompt', system, *TAIL_FLAGS]
        record = {'command': command, 'runtime': runtime, 'cwd': temporary,
                  'model': MODEL, 'input_token_ceiling': ceiling, 'stdin': '/dev/null'}
        try:
            response = subprocess.run(command, stdin=subprocess.DEVNULL, capture_output=True,
                                      text=True, cwd=temporary, timeout=330, check=False)
            record.update(stdout=response.stdout, stderr=response.stderr,
                          returncode=response.returncode)
            envelope = parse_envelope(record)
            if list(Path(temporary).iterdir()):
                raise ValueError('Claude created files in isolated working directory')
            return envelope
        except subprocess.TimeoutExpired as error:
            record.update(stdout=str(error.stdout or ''), stderr=str(error.stderr or ''),
                          returncode='timeout', error='Claude request timed out')
            raise ValueError('Claude request timed out') from error
        except (ValueError, KeyError, TypeError) as error:
            record['error'] = str(error)
            raise
        finally:
            record['created_paths'] = sorted(str(p.relative_to(temporary))
                                             for p in Path(temporary).rglob('*'))
            raw_path.parent.mkdir(parents=True, exist_ok=True)
            raw_path.write_text(json.dumps(record, ensure_ascii=False, indent=2) + '\n')


def call_judge(items, task, calibration, raw_dir, executable=None, retries=3, runtime=None,
               input_token_ceiling=None):
    """Return validated singleton verdicts; retry malformed output, never retry quota/refusal."""
    from protocol import ProviderRefusal, json_payload, judge_prompt, validate_verdicts

    executable = resolve_claude(executable)
    runtime = runtime or runtime_identity(executable)
    # Split the already pinned agy text at its exact payload boundary.
    system, payload = judge_prompt(items, task, calibration).split('\nSCORED ITEMS:\n', 1)
    user = 'SCORED ITEMS:\n' + payload
    ceiling = token_ceiling(task, input_token_ceiling)
    errors, raw_dir = [], Path(raw_dir).resolve()
    # Preserve raw attempts across interrupted runs/resumes as well as within a retry loop.
    offset = max((int(p.stem.split('_')[0]) + 1 for p in raw_dir.glob('*_claude.json')), default=0)
    for attempt in range(retries + 1):
        try:
            envelope = request(executable, system, user, raw_dir / f'{offset + attempt}_claude.json',
                               runtime, ceiling)
            reason = envelope.get('terminal_reason') or envelope.get('stop_reason')
            if reason in ('refusal', 'safety', 'content_filter', 'safety_refusal'):
                return [{'item_id': items[0]['item_id'], 'status': 'judge_refused',
                         'provider': 'claude-cli', 'refusal_reason': reason,
                         'refusal_text': str(envelope['result'])}]
            return validate_verdicts(json_payload(envelope['result']), items, task)
        except (UsageLimit, IsolationError):
            raise
        except ProviderRefusal as error:
            return [{'item_id': items[0]['item_id'], 'status': 'judge_refused',
                     'refusal_text': str(error)}]
        except (ValueError, KeyError, TypeError) as error:
            errors.append(str(error))
    raise ValueError(f'Malformed/failed batch after {retries + 1} attempts: {errors}')
