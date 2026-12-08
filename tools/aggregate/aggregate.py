"""CLI: aggregate staged artifacts without touching runs or contacting remote services."""

import argparse
import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(ROOT / 'code/main') not in sys.path:
    sys.path.insert(0, str(ROOT / 'code/main'))

from tools.aggregate.io import input_root, safe_output, sha256  # noqa: E402
from tools.aggregate.report import build  # noqa: E402


def main(argv=None):
    """Parse build command, enforce safe destinations and publish independent section outputs."""
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    command = sub.add_parser('build')
    command.add_argument('--inputs', type=Path, required=True)
    command.add_argument('--out', type=Path, required=True)
    command.add_argument('--apply', action='store_true', help='replace existing aggregate outputs')
    args = parser.parse_args(argv)
    spec = yaml.safe_load(args.inputs.read_text())
    root = input_root(args.inputs, spec)
    out = safe_output(root, args.out)
    spec['_manifest'] = {'path': str(args.inputs.resolve()), 'kind': 'file',
                         'expected_count': 1, 'sha256': sha256(args.inputs)}
    if out.exists() and any((out / name / 'summary.md').exists() for name in
                            ('p005_reproduction', 'p006_architecture', 'p007_vocab_filtering')):
        # Existing canonical outputs require explicit --apply; new output directories are safe.
        if not getattr(args, 'apply', False):
            print('Dry run: canonical summaries exist; pass --apply to overwrite them.')
            return 0
    status = build(root, spec, out)
    print(json.dumps(status, indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
