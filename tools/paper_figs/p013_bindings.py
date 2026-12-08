"""Portable content bindings for the paper-prompt follow-up grading protocol."""

import json
import subprocess
import sys
from pathlib import Path

from tinystories.io_utils import file_info


def protocol_bindings(registration, refs):
    """Hash the original protocol, all sibling amendments and the two supplied judge assets."""
    addenda = sorted(registration.parent.glob('preregistration_addendum_*.md'))
    required = {f'preregistration_addendum_{i}.md' for i in (1, 2, 3)}
    missing = required - {path.name for path in addenda}
    if missing:
        raise ValueError(f'Missing preregistration addendum: {sorted(missing)}')
    paths = [registration, *addenda, refs / 'rubrics_v1.yaml', refs / 'calibration_v1.yaml']
    return {path.name: file_info(path)['sha256'] for path in paths}


def imported_stage_paths(root):
    """List physical Python modules in the snapshot, excluding aggregation and installed packages."""
    paths = set()
    for module in tuple(sys.modules.values()):
        filename = getattr(module, '__file__', None)
        if not filename or not Path(filename).is_absolute():
            continue
        path = Path(filename).resolve()
        if (path.suffix == '.py' and path.is_relative_to(root) and path.is_file()
                and not path.is_relative_to(Path(sys.prefix).resolve())
                and not path.is_relative_to(root / 'tools/aggregate')):
            paths.add(path.relative_to(root).as_posix())
    return sorted(paths)


def stage_files(root):
    """Hash the measurement snapshot, discovering dependencies in a clean interpreter."""
    root = root.resolve()
    probe = ("import json, sys\nfrom pathlib import Path\nroot = Path.cwd()\n"
             "sys.path.insert(0, str(root))\n"
             "import tools.paper_figs.build_p013_pool, tools.judge.judge\n"
             "from tools.paper_figs.p013_bindings import imported_stage_paths\n"
             "print(json.dumps(imported_stage_paths(root)))")
    extra = subprocess.check_output([sys.executable, '-I', '-B', '-c', probe], cwd=root, text=True)
    paths = {root / name for name in json.loads(extra)}
    for directory in ('code/main', 'references/eval', 'tools/paper_figs', 'tools/judge'):
        paths.update(p for p in (root / directory).rglob('*') if p.is_file())
    paths.update((root / 'key-results/p013_repro_fix').glob('preregistration*.md'))
    return {p.relative_to(root).as_posix(): file_info(p)['sha256'] for p in sorted(paths)
            if '__pycache__' not in p.parts and p.suffix != '.pyc'}
