"""Optimizer-boundary checkpoints published by atomic directory rename."""

import os
import random
import re
import shutil

import numpy as np
import torch


def rng_state(generator):
    """Capture Python, NumPy, torch, CUDA and dedicated sampler RNG state."""
    return {"python": random.getstate(), "numpy": np.random.get_state(),
            "torch": torch.get_rng_state(), "sampler": generator.get_state(),
            "cuda": torch.cuda.get_rng_state_all() if torch.cuda.is_available() else []}


def restore_rng(state, generator):
    """Restore saved state into global RNGs and the dedicated CPU generator."""
    random.setstate(state["python"])
    np.random.set_state(state["numpy"])
    torch.set_rng_state(state["torch"].cpu())
    generator.set_state(state["sampler"].cpu())
    if state["cuda"] and torch.cuda.is_available():
        torch.cuda.set_rng_state_all([value.cpu() for value in state["cuda"]])


def latest_checkpoint(directory):
    """Return the newest published checkpoint directory, ignoring temporary files."""
    if not directory.exists():
        return None
    candidates = [p for p in directory.iterdir()
                  if (re.fullmatch(r"step_\d+", p.name) or p.name == "final")
                  and p.is_dir() and (p / "state.pt").is_file() and (p / "tokens").is_file()
                  and (p / "tokens").read_text().strip().isdigit()]
    return max(candidates, key=lambda p: (int((p / "tokens").read_text()), p.name == "final"),
               default=None)


def sync_directory(path):
    """Fsync directory entries at path after checkpoint publication or tombstoning."""
    descriptor = os.open(path, os.O_RDONLY)
    try:
        os.fsync(descriptor)
    finally:
        os.close(descriptor)


def verify_checkpoint(path, expected):
    """Load an existing checkpoint and reject incomplete or conflicting identity/counters."""
    state = load_checkpoint(path, expected["config_hash"], expected.get("asset_fingerprint"))
    if expected.keys() - state.keys():
        raise ValueError(f"Incomplete checkpoint state: {path}")
    if any(state[key] != expected[key] for key in ("tokens", "step")):
        raise ValueError(f"Conflicting checkpoint counters: {path}")
    if int((path / "tokens").read_text()) != state["tokens"]:
        raise ValueError(f"Conflicting checkpoint tokens file: {path}")


def save_checkpoint(directory, state, final=False):
    """Publish a complete state dict atomically; retain last two step dirs and final."""
    directory.mkdir(parents=True, exist_ok=True)
    name = "final" if final else f"step_{state['step']:012d}"
    target = directory / name
    if target.exists():
        verify_checkpoint(target, state)
        return target
    temporary = directory / (name + ".tmp")
    if temporary.exists():
        shutil.rmtree(temporary)
    temporary.mkdir()
    try:
        with (temporary / "state.pt").open("wb") as stream:
            torch.save(state, stream)
            stream.flush()
            os.fsync(stream.fileno())
        with (temporary / "tokens").open("w") as stream:
            stream.write(str(state["tokens"]))
            stream.flush()
            os.fsync(stream.fileno())
        sync_directory(temporary)
        os.replace(temporary, target)
        sync_directory(directory)
    finally:
        if temporary.exists():
            shutil.rmtree(temporary)
    older = sorted(p for p in directory.glob("step_*") if re.fullmatch(r"step_\d+", p.name))
    for path in older[:-2]:
        deleting = path.with_name(path.name + ".deleting")
        os.replace(path, deleting)
        sync_directory(directory)
        shutil.rmtree(deleting)
    return target


def load_checkpoint(path, fingerprint, asset_fingerprint=None):
    """Return trusted local training state, rejecting incompatible config hashes."""
    state = torch.load(path / "state.pt", map_location="cpu", weights_only=False)
    if state["config_hash"] != fingerprint:
        raise ValueError("Checkpoint config hash differs from current config")
    if asset_fingerprint is not None and state.get("asset_fingerprint") != asset_fingerprint:
        raise ValueError("Checkpoint asset fingerprint differs from current data")
    if int((path / "tokens").read_text()) != state["tokens"]:
        raise ValueError("Checkpoint tokens file differs from state")
    return state


def save_milestones(source, milestones, tokens):
    """Atomically hard-link source into missing reached milestone dirs; return nothing."""
    directory = source.parent
    for milestone in sorted(set(milestones)):
        target = directory / f"milestone_{milestone}"
        if milestone > tokens or target.exists():
            continue
        temporary = directory / (target.name + ".tmp")
        if temporary.exists():
            shutil.rmtree(temporary)
        temporary.mkdir()
        try:
            for name in ("state.pt", "tokens"):
                os.link(source / name, temporary / name)
                with (temporary / name).open("rb") as stream:
                    os.fsync(stream.fileno())
            sync_directory(temporary)
            os.replace(temporary, target)
            sync_directory(directory)
        finally:
            if temporary.exists():
                shutil.rmtree(temporary)
