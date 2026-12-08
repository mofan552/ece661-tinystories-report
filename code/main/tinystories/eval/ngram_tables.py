"""Exact int32-tuple n-gram tables via bounded external sort, never corpus hash maps."""

import argparse
import heapq
import json
import os
import tempfile
from datetime import datetime
from pathlib import Path

import numpy as np

from tinystories.eval.overlap_io import (
    CORPORA,
    corpus_identity,
    corpus_rows,
    identity_fingerprint,
    identity_matches,
    job_record,
    locked,
    require_duke,
)
from tinystories.eval.text_ngrams import tokenizer_identity, word_tokens
from tinystories.io_utils import (
    atomic_file,
    file_info,
    read_json,
    safe_name,
    write_json,
)
from tinystories.paths import get_paths

KS = (2, 3, 4, 5)


def key_dtype(k):
    """Return a fixed-width lexicographically ordered tuple of k signed int32 IDs."""
    if k not in KS:
        raise ValueError('Expected k in 2..5')
    return np.dtype([(f'w{i}', '<i4') for i in range(k)])


def pack_keys(grams, vocabulary, k):
    """Pack tuples into exact structured keys; unknown word IDs are -1, never collide."""
    return np.array([tuple(vocabulary.get(word, -1) for word in gram) for gram in grams],
                    dtype=key_dtype(k))


def save_array(path, array):
    """Atomically save a numeric array without allowing pickle payloads."""
    with atomic_file(path, 'wb') as stream:
        np.save(stream, array, allow_pickle=False)


def chunk_tables(factory, vocabulary, k, directory, chunk_size):
    """Yield sorted unique chunk paths using at most chunk_size occurrence keys."""
    buffer = np.empty(chunk_size, dtype=key_dtype(k))
    used, index = 0, 0
    for row in factory():
        ids = np.array([vocabulary[word] for word in word_tokens(row['text'])], dtype='<i4')
        if len(ids) < k:
            continue
        windows = np.lib.stride_tricks.sliding_window_view(ids, k)
        keys = windows.view(key_dtype(k)).reshape(-1)
        offset = 0
        while offset < len(keys):
            size = min(chunk_size - used, len(keys) - offset)
            buffer[used:used + size] = keys[offset:offset + size]
            used, offset = used + size, offset + size
            if used == chunk_size:
                yield publish_chunk(directory, index, buffer)
                index, used = index + 1, 0
    if used:
        yield publish_chunk(directory, index, buffer[:used])


def publish_chunk(directory, index, buffer):
    """Unique one bounded occurrence buffer and return its key/count paths."""
    keys, counts = np.unique(buffer, return_counts=True)
    key_path, count_path = Path(directory) / f'c{index}_keys.npy', Path(directory) / f'c{index}_counts.npy'
    save_array(key_path, keys)
    save_array(count_path, counts.astype('<i8'))
    return key_path, count_path


def merge_group(parts, target, k, block_size=65536):
    """Merge a bounded fan-in of mmap tables with an O(fan-in + block_size) heap."""
    arrays = [(np.load(p, mmap_mode='r'), np.load(c, mmap_mode='r')) for p, c in parts]
    capacity = sum(len(keys) for keys, _ in arrays)
    raw_keys, raw_counts = target.with_suffix('.keys_raw'), target.with_suffix('.counts_raw')
    heap = [(tuple(int(v) for v in keys[0]), i, 0) for i, (keys, _) in enumerate(arrays) if len(keys)]
    heapq.heapify(heap)
    key_buffer, count_buffer = [], []
    size = 0
    with raw_keys.open('wb') as keys_out, raw_counts.open('wb') as counts_out:
        while heap:
            gram, part, pos = heapq.heappop(heap)
            count = int(arrays[part][1][pos])
            push_next(heap, arrays, part, pos)
            while heap and heap[0][0] == gram:
                _, part, pos = heapq.heappop(heap)
                count += int(arrays[part][1][pos])
                push_next(heap, arrays, part, pos)
            key_buffer.append(gram)
            count_buffer.append(count)
            size += 1
            if len(key_buffer) == block_size:
                flush_buffers(keys_out, counts_out, key_buffer, count_buffer, k)
        flush_buffers(keys_out, counts_out, key_buffer, count_buffer, k)
    result = target.with_name(target.name + '_keys.npy'), target.with_name(target.name + '_counts.npy')
    raw_to_npy(raw_keys, result[0], key_dtype(k), size, block_size)
    raw_to_npy(raw_counts, result[1], np.dtype('<i8'), size, block_size)
    if size > capacity:
        raise RuntimeError('Invalid external merge size')
    return result


def push_next(heap, arrays, part, pos):
    """Advance a sorted run in a merge heap; return nothing."""
    pos += 1
    keys = arrays[part][0]
    if pos < len(keys):
        heapq.heappush(heap, (tuple(int(v) for v in keys[pos]), part, pos))


def flush_buffers(keys_out, counts_out, key_buffer, count_buffer, k):
    """Write bounded key/count buffers as raw bytes and clear them in place."""
    keys_out.write(np.array(key_buffer, dtype=key_dtype(k)).tobytes())
    counts_out.write(np.array(count_buffer, dtype='<i8').tobytes())
    key_buffer.clear()
    count_buffer.clear()


def raw_to_npy(source, target, dtype, size, block_size):
    """Copy a raw stream to an exactly sized mmap NPY using bounded blocks."""
    output = np.lib.format.open_memmap(target, mode='w+', dtype=dtype, shape=(size,))
    with source.open('rb') as stream:
        for start in range(0, size, block_size):
            block = np.fromfile(stream, dtype=dtype, count=min(block_size, size - start))
            output[start:start + len(block)] = block
    output.flush()
    del output
    source.unlink()


def external_table(factory, vocabulary, k, directory, chunk_size, merge_fan_in):
    """Externally sort one corpus/k; return exact unique keys and count NPY paths."""
    parts = list(chunk_tables(factory, vocabulary, k, directory, chunk_size))
    if not parts:
        return publish_chunk(directory, 0, np.empty(0, dtype=key_dtype(k)))
    level = 0
    while len(parts) > 1:
        merged = []
        for start in range(0, len(parts), merge_fan_in):
            group = parts[start:start + merge_fan_in]
            target = Path(directory) / f'm{level}_{start}'
            merged.append(merge_group(group, target, k))
            for pair in group:
                for path in pair:
                    path.unlink()
        parts, level = merged, level + 1
    return parts[0]


def checked_files(directory, outputs):
    """Verify all registered output checksums before resume or use."""
    for name, info in outputs.items():
        path = Path(directory) / name
        if not path.exists() or file_info(path) != info:
            raise ValueError(f'N-gram table checksum mismatch: {path}')


def table_identity(source):
    """Return the exact source, tokenizer and algorithm contract for an index."""
    return {'source': source, 'tokenizer': tokenizer_identity(), 'algorithm': 'exact_tuple_v1'}


def build_tables(factory, directory, identity, chunk_size=1000000, merge_fan_in=32):
    """Build all k tables from a replayable story factory; resume completed k stages."""
    if chunk_size < 1 or merge_fan_in < 2:
        raise ValueError('Positive chunk size and merge fan-in >=2 required')
    directory = Path(directory)
    identity = table_identity(identity)
    with locked(directory / '.index.lock'):
        path = directory / 'manifest.json'
        manifest = read_json(path) if path.exists() else {
            'fingerprint': identity_fingerprint(identity), 'identity': identity,
            'outputs': {}, 'tables': {}}
        if not identity_matches(manifest.get('identity'), identity, manifest['fingerprint']):
            raise ValueError('N-gram index identity changed; use a fresh directory')
        checked_files(directory, manifest['outputs'])
        if 'vocabulary.json' not in manifest['outputs']:
            vocabulary, stories = {}, 0
            for row in factory():
                stories += 1
                for word in word_tokens(row['text']):
                    if word not in vocabulary:
                        if len(vocabulary) >= np.iinfo(np.int32).max:
                            raise ValueError('Word vocabulary exceeds int32')
                        vocabulary[word] = len(vocabulary)
            write_json(directory / 'vocabulary.json', vocabulary)
            manifest.update(stories=stories, vocabulary_size=len(vocabulary))
            manifest['outputs']['vocabulary.json'] = file_info(directory / 'vocabulary.json')
            write_json(path, manifest)
        vocabulary = read_json(directory / 'vocabulary.json')
        for k in KS:
            if str(k) in manifest['tables']:
                continue
            with tempfile.TemporaryDirectory(prefix=f'.k{k}_', dir=directory) as scratch:
                keys, counts = external_table(factory, vocabulary, k, scratch, chunk_size, merge_fan_in)
                os.replace(keys, directory / f'k{k}_keys.npy')
                os.replace(counts, directory / f'k{k}_counts.npy')
            counts = np.load(directory / f'k{k}_counts.npy', mmap_mode='r')
            manifest['tables'][str(k)] = {'total': int(counts.sum()), 'unique': len(counts)}
            for suffix in ('keys', 'counts'):
                name = f'k{k}_{suffix}.npy'
                manifest['outputs'][name] = file_info(directory / name)
            write_json(path, manifest)
        return manifest


class NgramTable:
    """Read-only exact binary-search access to one checksum-validated corpus/k."""

    def __init__(self, directory, k):
        """Load mmap keys/counts and word IDs from directory for k; verify checksums."""
        directory = Path(directory)
        key_dtype(k)
        self.k = k
        self.manifest = read_json(directory / 'manifest.json')
        identity = self.manifest['identity']
        if not identity_matches(identity, table_identity(identity['source']),
                                self.manifest['fingerprint']):
            raise ValueError('N-gram table identity/tokenizer/algorithm mismatch')
        names = ('vocabulary.json', f'k{k}_keys.npy', f'k{k}_counts.npy')
        checked_files(directory, {name: self.manifest['outputs'][name] for name in names})
        self.vocabulary = read_json(directory / 'vocabulary.json')
        self.keys = np.load(directory / f'k{k}_keys.npy', mmap_mode='r')
        self.counts = np.load(directory / f'k{k}_counts.npy', mmap_mode='r')
        self.total = self.manifest['tables'][str(k)]['total']

    def frequency(self, kgrams):
        """Return exact occurrence counts for tuple queries, zero for absent grams."""
        grams = list(kgrams)
        if any(len(gram) != self.k for gram in grams):
            raise ValueError('Query k-gram width differs from table')
        packed = pack_keys(grams, self.vocabulary, self.k)
        positions = np.searchsorted(self.keys, packed)
        result = np.zeros(len(grams), dtype=np.int64)
        valid = np.flatnonzero(positions < len(self.keys))
        valid = valid[self.keys[positions[valid]] == packed[valid]]
        result[valid] = self.counts[positions[valid]]
        return result

    def log_frequency(self, kgrams):
        """Return log10(count/total occurrences), with exactly -10 for absent grams."""
        counts = self.frequency(kgrams)
        result = np.full(len(counts), -10., dtype=np.float64)
        present = counts > 0
        result[present] = np.log10(counts[present] / self.total)
        return result


def main(argv=None):
    """Preview or execute named CPU corpus indexing on a Duke allocation."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--corpus', choices=(*CORPORA, 'all'), default='all')
    parser.add_argument('--chunk-size', type=int, default=1000000)
    parser.add_argument('--merge-fan-in', type=int, default=32)
    parser.add_argument('--run-id', default=f'eval-{datetime.now():%Y%m%d}-ngram')
    parser.add_argument('--git-sha', default=os.environ.get('TS_GIT_SHA', ''))
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args(argv)
    safe_name(args.run_id)
    corpora = CORPORA if args.corpus == 'all' else [args.corpus]
    if not args.apply:
        print(json.dumps({'status': 'dry_run', 'corpora': corpora, 'k': KS}))
        return
    require_duke(args.git_sha)
    paths = get_paths()
    for name in corpora:
        identity = corpus_identity(name)
        directory = paths.root / 'eval/ngram' / name
        with job_record(paths.runs / args.run_id / name, args.git_sha, identity):
            build_tables(lambda: corpus_rows(name), directory, identity,
                         args.chunk_size, args.merge_fan_in)


if __name__ == '__main__':
    main()
