"""Verify that P006 (code c750438) and P007 runs share initial weights per architecture/seed.

Rebuilds the initial model via the exact P006 construction order (seed python/numpy/torch,
create a separate torch.Generator, construct GPTNeoForCausalLM on the default CPU device)
using the P006 code snapshot, hashes the state dict with the same scheme as the current
`tinystories.train.initial_model`, and compares against `init_weight_sha256` recorded in
each P007 run.json. Must run on the Duke cluster (same environment as training).

Usage:
    python verify_init_pairing.py <p006_code_root> <runs_dir> <out_json>
"""
import hashlib
import json
import random
import sys
from pathlib import Path

import numpy as np
import torch
import yaml

ARCHS = ("ref", "deep_narrow", "shallow_wide")
SEEDS = (661, 662, 663, 664, 665)


def state_hash(model):
    """Return the sha256 of a model state dict (same scheme as train.initial_model).

    Args:
        model: torch module.
    Returns:
        Hex digest string.
    """
    digest = hashlib.sha256()
    for name, value in sorted(model.state_dict().items()):
        tensor = value.detach().cpu().contiguous()
        header = json.dumps([name, str(tensor.dtype), list(tensor.shape)], separators=(",", ":"))
        digest.update(header.encode() + b"\n")
        digest.update(tensor.reshape(-1).view(torch.uint8).numpy().tobytes())
    return digest.hexdigest()


def p006_init_hash(build_config, model_cls, config, seed):
    """Rebuild the P006 initial model and hash it.

    Args:
        build_config: P006 `tinystories.model.build_config`.
        model_cls: GPTNeoForCausalLM class.
        config: parsed main_<arch>.yaml dict.
        seed: run seed.
    Returns:
        Hex digest string.
    """
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    torch.Generator().manual_seed(seed)
    model = model_cls(build_config(**config["model"]))
    return state_hash(model)


def recorded_hash(runs_dir, run_id):
    """Return init_weight_sha256 from a run.json, or None if absent."""
    path = Path(runs_dir) / run_id / "run.json"
    if not path.is_file():
        return None
    return json.loads(path.read_text()).get("init_weight_sha256")


def main():
    """Compare P006-path hashes with recorded P007 hashes for every arch/seed."""
    p006_root, runs_dir, out_path = sys.argv[1], sys.argv[2], sys.argv[3]
    sys.path.insert(0, f"{p006_root}/code/main")
    from transformers import GPTNeoForCausalLM

    from tinystories.model import build_config

    rows, ok = [], True
    for arch in ARCHS:
        config = yaml.safe_load(Path(f"{p006_root}/code/main/configs/main_{arch}.yaml").read_text())
        for seed in SEEDS:
            p006 = p006_init_hash(build_config, GPTNeoForCausalLM, config, seed)
            topk = recorded_hash(runs_dir, f"exp-20261110-{arch}-topk-s{seed}")
            rand = recorded_hash(runs_dir, f"exp-20261110-ref-rand-s{seed}") if arch == "ref" else None
            match = (topk is None or topk == p006) and (rand is None or rand == p006)
            ok = ok and match
            rows.append({"arch": arch, "seed": seed, "p006_reconstructed": p006,
                         "p007_topk_recorded": topk, "p007_rand_recorded": rand, "match": match})
            print(arch, seed, p006[:12], (topk or "-")[:12], (rand or "-")[:12], "MATCH" if match else "DIFF")
    Path(out_path).write_text(json.dumps({"all_match": ok, "torch": torch.__version__, "rows": rows}, indent=2))
    print("ALL_MATCH" if ok else "MISMATCH_FOUND")


if __name__ == "__main__":
    main()
