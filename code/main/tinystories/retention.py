"""Additive, manifest-last retention publications sharing the P007 analysis engine."""

import fcntl
import hashlib
import os
import re
import tempfile
from contextlib import contextmanager, nullcontext
from pathlib import Path

from tinystories import filtering as base
from tinystories.io_utils import config_hash, file_info, read_json, write_json


def split_names(tag):
    """Return legacy-to-tagged split names for a lowercase ASCII publication tag."""
    if not isinstance(tag, str) or not re.fullmatch('[a-z][a-z0-9_]*', tag):
        raise ValueError('A lowercase ASCII retention tag is required')
    return {'train_topk': f'train_topk_{tag}', **{
        f'train_random_s{s}': f'train_random_{tag}_s{s}' for s in base.SEEDS}}


def expected_outputs(tag):
    """Return the complete tagged publication inventory, excluding shared P007 arrays."""
    return {f'filter_report_{tag}.json'} | {
        name + suffix for name in split_names(tag).values()
        for suffix in ('.bin', '_offsets.npy', '_ids.txt')}


def tag_seed_component(tag):
    """Return a stable unsigned 64-bit seed component from a tag's UTF-8 SHA-256."""
    return int.from_bytes(hashlib.sha256(tag.encode('utf-8')).digest()[:8], 'big')


def publication_plan(processed, tokenizer_spec, raw_count, retention, tag):
    """Validate P007 provenance and retention; return manifest, identity and expected names."""
    names = expected_outputs(tag)
    if retention is None:
        raise ValueError('retention and tag are both required')
    base.retention_floor(raw_count, retention)
    manifest = read_json(processed / 'manifest.json')
    source = base.source_identity(processed, manifest, tokenizer_spec)
    p007 = manifest.get('derived_splits', {}).get('p007', {})
    fingerprint = config_hash({'source': source, 'parameters': p007.get('parameters', {})})
    if (not p007 or p007.get('source') != source
            or p007.get('parameters', {}).get('raw_train_stories') != raw_count
            or not base.reusable(processed, manifest, fingerprint)):
        raise ValueError('A complete, unchanged P007 registration is required')
    parameters = dict(p007['parameters'], retention=retention, tag=tag,
                      p007_fingerprint=p007['fingerprint'],
                      rng_tag_component=tag_seed_component(tag),
                      rng='SeedSequence([seed, attempt, rng_tag_component])')
    identity = {'source': source, 'parameters': parameters}
    return manifest, identity | {'fingerprint': config_hash(identity)}, names


def publication_state(processed, manifest, identity, names, tag):
    """Return skip/dry_run or reject stale registrations and existing destination files."""
    saved = manifest.get('derived_splits', {}).get(f'p011_{tag}')
    if saved is not None:
        if (saved.get('fingerprint') == identity['fingerprint']
                and saved.get('source') == identity['source']
                and saved.get('parameters') == identity['parameters']
                and set(saved.get('splits', {})) == {'train', *split_names(tag).values()}
                and set(saved.get('outputs', {})) == names
                and all((processed / n).is_file() and file_info(processed / n)
                        == saved['outputs'][n] == manifest['outputs'].get(n) for n in names)):
            return 'skip'
        raise ValueError(f'Conflicting or incomplete p011_{tag} registration; no files rewritten')
    if any(os.path.lexists(processed / n) or n in manifest['outputs'] for n in names):
        raise ValueError(f'Refusing existing p011_{tag} output files or manifest entries')
    return 'dry_run'


@contextmanager
def publication_lock(processed):
    """Serialize tagged publishers on the processed directory without rewriting any files."""
    descriptor = os.open(processed, os.O_RDONLY)
    try:
        fcntl.flock(descriptor, fcntl.LOCK_EX)
        yield
    finally:
        os.close(descriptor)


def publication_may_be_committed(processed, registration, tag):
    """Return whether disk references this registration; preserve assets if disk is unreadable."""
    try:
        saved = read_json(processed / 'manifest.json')
    except (OSError, ValueError):
        return True
    return saved.get('derived_splits', {}).get(f'p011_{tag}') == registration


def commit_publication(processed, staging, manifest, registration, tag):
    """Publish manifest-last; unlink failed assets only when disk confirms no registration."""
    published = []
    original = read_json(processed / 'manifest.json')
    if original != manifest:
        raise ValueError('Source manifest changed during retention analysis')
    try:
        for name in sorted(registration['outputs']):
            os.link(staging / name, processed / name)
            published.append(name)
        if read_json(processed / 'manifest.json') != original:
            raise ValueError('Source manifest changed during retention publication')
        manifest['outputs'].update(registration['outputs'])
        manifest['derived_splits'][f'p011_{tag}'] = registration
        write_json(processed / 'manifest.json', manifest)
    except BaseException:
        if not publication_may_be_committed(processed, registration, tag):
            for name in published:
                (processed / name).unlink()
        raise


def publish(processed, tokenizer_spec, manifest, identity, raw_count, retention, tag):
    """Analyze the full cleaned pool and publish tagged assets; return the completed identity."""
    report, _, selections, assets = base.analyze(processed, tokenizer_spec, raw_count, retention,
                                                identity['parameters']['rng_tag_component'])
    names = split_names(tag)
    report['splits'] = {names.get(n, n): s for n, s in report['splits'].items()}
    report.update(identity, retention_target=retention, tag=tag,
                  evaluation_partition_k=manifest['derived_splits']['p007']['k'])
    report['control_matching']['rng'] = identity['parameters']['rng']
    selections = {names[n]: indices for n, indices in selections.items()}
    with tempfile.TemporaryDirectory(prefix=f'.p011_{tag}_', dir=processed) as temporary:
        staging = Path(temporary)
        outputs = base.stage_outputs(staging, report, {}, selections, assets,
                                     report_name=f'filter_report_{tag}.json')
        registration = identity | {'k': report['k'], 'splits': report['splits'], 'outputs': outputs}
        commit_publication(processed, staging, manifest, registration, tag)
    return {'status': 'done', 'fingerprint': identity['fingerprint'], 'k': report['k']}


def filter_retention(processed, tokenizer_spec, apply, raw_count, retention, tag):
    """Plan or publish an additive retention dataset; skip only complete identical registrations."""
    processed = Path(processed)
    with publication_lock(processed) if apply else nullcontext():
        manifest, identity, names = publication_plan(processed, tokenizer_spec, raw_count, retention, tag)
        status = publication_state(processed, manifest, identity, names, tag)
        if status == 'skip' or not apply:
            return {'status': status, **identity}
        return publish(processed, tokenizer_spec, manifest, identity, raw_count, retention, tag)
