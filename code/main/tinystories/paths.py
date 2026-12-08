"""Duke paths; TS_ROOT redirects all project outputs for synthetic tests."""

import os
from dataclasses import dataclass
from pathlib import Path

DEFAULT_ROOT = "/cluster/storage/userid/ece661_tinystories"
HF_HOME = "/cluster/storage/userid/hf"


@dataclass(frozen=True)
class Paths:
    """Project paths resolved from an optional root; creates no directories."""

    root: Path

    @property
    def raw(self):
        """Return the raw input directory for this root."""
        return self.root / "data/raw"

    @property
    def processed(self):
        """Return the prepared asset directory for this root."""
        return self.root / "data/processed"

    @property
    def checkpoint(self):
        """Return the checkpoint parent for this root."""
        return self.root / "checkpoint"

    @property
    def runs(self):
        """Return the run-record parent for this root."""
        return self.root / "runs"


def get_paths():
    """Resolve environment TS_ROOT (or Duke default) into Paths without writes."""
    return Paths(Path(os.environ.get("TS_ROOT", DEFAULT_ROOT)).resolve())


def configure_cache():
    """Set unset HF cache variables to Duke cache; return no value."""
    for name in ("HF_HOME", "HUGGINGFACE_HUB_CACHE", "TRANSFORMERS_CACHE"):
        os.environ.setdefault(name, HF_HOME)
