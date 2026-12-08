"""Convert archived release snapshots into the chronological provenance input."""

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

import yaml


def convert(raw, registry):
    """Map each short repository key and retain every commit and measured file."""
    names = {s['name'].split('TinyStories-', 1)[1]: s['name'] for s in registry['models']
             if s['kind'] == 'released' and '/TinyStories-' in s['name']}
    repositories = {}
    for short, entry in raw.items():
        if short not in names:
            raise ValueError(f'Unknown release name: {short}')
        commits = []
        for commit in entry['commits']:
            date = datetime.fromisoformat(commit['date'])
            if date.tzinfo is None:
                date = date.replace(tzinfo=timezone.utc)
            weights = {row[0]: row[1] for row in commit['weights']}
            if len(weights) != len(commit['weights']):
                raise ValueError(f"Duplicate filenames in {short}@{commit['id']}")
            commits.append(dict(revision=commit['id'], date=date.astimezone(timezone.utc).isoformat()
                                .replace('+00:00', 'Z'), weights=weights))
        repositories[names[short]] = commits
    return {'repositories': repositories}


def main(argv=None):
    """Print repository and commit counts and write a new normalized history."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', type=Path, required=True)
    parser.add_argument('--registry', type=Path, default=Path('code/main/configs/eval_models.yaml'))
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args(argv)
    raw = json.loads(args.input.read_text())
    print('before', len(raw), 'repositories', sum(len(r['commits']) for r in raw.values()), 'commits')
    result = convert(raw, yaml.safe_load(args.registry.read_text()))
    with args.out.open('x') as stream:
        json.dump(result, stream, indent=2)
    repos = result['repositories']
    print('after', len(repos), 'repositories', sum(map(len, repos.values())), 'commits')


if __name__ == '__main__':
    main()
