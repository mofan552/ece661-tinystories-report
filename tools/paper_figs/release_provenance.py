"""Compare offline release history snapshots with registry pins and verified E1 weight hashes."""

import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from tools.paper_figs.common import ROOT, write_csv  # noqa: E402

from tinystories.eval.decoding import decoding_parameters  # noqa: E402
from tinystories.eval.weights import checked_weights
from tinystories.io_utils import config_hash, file_info, read_json  # noqa: E402

E1_FOLLOWUP_ARMS = {
    'e1_paper': {'prompt_set': 'e1_paper', 'bos': False, 'vocab_mask': 'full'},
    'e1_paper_ascii': {'prompt_set': 'e1_paper_ascii', 'bos': False, 'vocab_mask': 'full'},
    'e1_paper_ascii__bos': {'prompt_set': 'e1_paper_ascii', 'bos': True, 'vocab_mask': 'full'},
    'e1_paper_ascii__top10k': {'prompt_set': 'e1_paper_ascii', 'bos': False, 'vocab_mask': 'top10k'},
}


def weight_files(snapshot):
    """Check the supplied filename-to-content-SHA256 mapping for this commit."""
    weights = snapshot['weights']
    if not isinstance(weights, dict) or any(not name or not re.fullmatch('[0-9a-f]{64}', digest)
                                            for name, digest in weights.items()):
        raise ValueError('Each weight file needs its full content SHA-256')
    return weights


def commit_time(commit):
    """Return a timezone-aware timestamp for chronological ordering of snapshots."""
    date = datetime.fromisoformat(commit['date'].replace('Z', '+00:00'))
    if date.utcoffset() is None:
        raise ValueError('Commit dates require timezone offsets')
    return date


def extract_manifest_weights(manifest):
    """Read measured weights, accepting historical singleton records only on old schemas."""
    records = manifest.get('model_weights')
    if manifest.get('schema_version', 0) < 3:
        if records is None:
            return None
        if isinstance(records, dict):
            records = [records]
    return tuple(sorted((r['file'], r['sha256']) for r in checked_weights(records)))


def verify_e1_manifest(path, spec, arm=None):
    """Validate one completed E1 generation manifest and return its checksum and weight record."""
    manifest = read_json(path)
    inputs = manifest.get('inputs', {})
    model = inputs.get('model', {})
    entry = manifest.get('outputs', {}).get('e1', {})
    jsonl = path.with_name('e1.jsonl')
    if (manifest.get('fingerprint') != config_hash(inputs)
            or inputs.get('spec', {}).get('key') != spec['key']
            or model.get('name') != spec['name'] or model.get('revision') != spec['revision']
            or inputs.get('decoding', {}).get('e1') != decoding_parameters('e1')
            or entry.get('status') != 'done' or not jsonl.is_file()
            or entry.get('file') != file_info(jsonl)):
        raise ValueError(f'Invalid or incomplete E1 generation manifest: {path}')
    if arm is None:
        if 'variant' in inputs:
            raise ValueError(f'Original E1 manifest must not carry a follow-up variant: {path}')
    else:
        variant = inputs.get('variant', {})
        expected = E1_FOLLOWUP_ARMS[arm]
        if any(variant.get(k) != v for k, v in expected.items()):
            raise ValueError(f'Follow-up E1 arm mismatch at {path}')
    return {'manifest_sha256': file_info(path)['sha256'],
            'weights': extract_manifest_weights(manifest)}


def measured_e3(spec, directory, pinned, recorded):
    """Bind an E3 measurement to its model/revision and a uniquely identified weight file."""
    path = directory / spec['key'] / 'run.json'
    run = read_json(path)
    model = run.get('model', {})
    digest = model.get('weights', {}).get('sha256', '')
    if (run.get('status') != 'done' or model.get('name') != spec['name']
            or model.get('revision') != spec['revision'] or not re.fullmatch('[a-f0-9]{64}', digest)):
        raise ValueError(f'Invalid E3 measurement: {path}')
    if recorded and digest not in dict(recorded).values():
        raise ValueError(f'E3 weight hash differs from E1 for {spec["key"]}')
    matches = [name for name, sha in pinned.items() if sha == digest]
    if not recorded and len(matches) != 1:
        raise ValueError(f'Ambiguous E3 filename for {spec["key"]}')
    return recorded or ((matches[0], digest),), {
        'e3_sha256': digest, 'e3_matches_e1': bool(recorded), 'e3_run_manifest_sha256': file_info(path)['sha256']}


def resolve_e1_weights(spec, pinned, released_root, new_root, e3_manifests=None):
    """Return measured filename/hash pairs and the evidence identifying their source."""
    original = verify_e1_manifest(released_root / spec['key'] / 'manifest.json', spec)
    followups = {arm: verify_e1_manifest(new_root / spec['key'] / arm / 'manifest.json', spec, arm)
                 for arm in E1_FOLLOWUP_ARMS}
    explicit = {r['weights'] for r in (original, *followups.values()) if r['weights']}
    if len(explicit) > 1:
        raise ValueError(f'E1 generation arms used different weight files for {spec["key"]}')
    recorded = next(iter(explicit), ())
    evidence = {'weight_source': 'e1_manifest' if recorded else 'unverified',
                'original_e1_manifest_sha256': original['manifest_sha256'],
                'followup_e1_manifest_sha256s': json.dumps(
                    {arm: info['manifest_sha256'] for arm, info in followups.items()}, sort_keys=True)}
    if e3_manifests is not None:
        if not original['weights']:
            evidence['weight_source'] = 'e3_measured_same_revision'
        recorded, extra = measured_e3(spec, e3_manifests, pinned, recorded)
        evidence.update(extra)
    return recorded, evidence


def ordered_history(spec, commits):
    """Order commits chronologically and return commit list, pinned map and first weight commit."""
    ordered = sorted(commits, key=commit_time)
    by_revision = {c['revision']: weight_files(c) for c in ordered}
    if len(ordered) != len(by_revision) or spec['revision'] not in by_revision:
        raise ValueError(f'Duplicate commits or missing pinned snapshot for {spec["name"]}')
    first = next((c for c in ordered if c['weights']), None)
    if first is None:
        raise ValueError(f'No uploaded weights found for {spec["name"]}')
    return ordered, by_revision[spec['revision']], first


def release_rows(spec, commits, used_file, used_sha256):
    """Compare each first-upload candidate to the verified E1 weight file and SHA-256."""
    if used_sha256 and (not used_file or not re.fullmatch('[0-9a-f]{64}', used_sha256)):
        raise ValueError(f'Used weight requires filename and full SHA-256 for {spec["key"]}')
    ordered, pinned, first = ordered_history(spec, commits)
    names = sorted(name for name, sha in pinned.items() if sha == used_sha256)
    matches_pinned = pinned.get(used_file) == used_sha256
    return [{'model': spec['key'], 'repository': spec['name'], 'commits': len(ordered),
             'registry_revision': spec['revision'], 'used_file': used_file,
             'used_sha256': used_sha256, 'pinned_sha256': pinned.get(used_file, ''), 'pinned_matching_files': json.dumps(names),
             'matches_pinned': matches_pinned, 'first_revision': first['revision'],
             'first_date': first['date'], 'first_file': name, 'first_sha256': sha,
             'matches_first': sha == used_sha256}
            for name, sha in sorted(first['weights'].items())]


def provenance(history, registry, released_root, new_root, e3_manifests):
    """Join all seven TinyStories release histories to verified original and follow-up E1 runs."""
    if e3_manifests is None:
        raise ValueError('Release provenance requires E3 measurements')
    models = [s for s in yaml.safe_load(registry.read_text())['models']
              if s['kind'] == 'released' and s['key'].startswith('released_')]
    histories = read_json(history)['repositories']
    if len(models) != 7 or set(histories) != {m['name'] for m in models}:
        raise ValueError('Expected the registered seven TinyStories histories')
    rows = []
    hashes = {'registry_sha256': file_info(registry)['sha256'],
              'history_sha256': file_info(history)['sha256']}
    for spec in models:
        _, pinned, _ = ordered_history(spec, histories[spec['name']])
        measured, evidence = resolve_e1_weights(
            spec, pinned, released_root, new_root, e3_manifests=e3_manifests)
        candidates = measured or [(name, '') for name in sorted(pinned)] or [('', '')]
        for name, digest in candidates:
            for row in release_rows(spec, histories[spec['name']], name, digest):
                if not measured:
                    row.update(pinned_file=name, used_file='')
                rows.append(row | hashes | evidence)
    return rows


def main(argv=None):
    """Preview the offline comparison or publish release_provenance.csv with --apply."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--history', type=Path, required=True)
    parser.add_argument('--registry', type=Path, default=ROOT / 'code/main/configs/eval_models.yaml')
    parser.add_argument('--released-root', type=Path,
                        default=ROOT / 'runs/eval-20261109-generate-v2/outputs')
    parser.add_argument('--new-root', type=Path,
                        default=ROOT / 'runs/eval-20261203-p013-generate/outputs')
    parser.add_argument('--e3-manifests', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True, help='Output directory')
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args(argv)
    if args.apply:
        rows = provenance(args.history, args.registry, args.released_root, args.new_root,
                          e3_manifests=args.e3_manifests)
        write_csv(args.out / 'release_provenance.csv', rows, list(dict.fromkeys(k for r in rows for k in r)))
    print(json.dumps({'status': 'complete' if args.apply else 'dry_run', 'out': str(args.out)}))


if __name__ == '__main__':
    main()
