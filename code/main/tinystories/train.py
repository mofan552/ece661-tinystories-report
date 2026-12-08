"""Resumable single-GPU training; CPU execution is intended for synthetic tests only."""

import argparse
import hashlib
import json
import math
import os
import random
import signal
import sys
import time
from pathlib import Path
from threading import Event

import numpy as np
import torch
import yaml
from transformers import GPTNeoForCausalLM

from tinystories.checkpoint import (
    latest_checkpoint,
    load_checkpoint,
    restore_rng,
    rng_state,
    save_checkpoint,
    save_milestones,
)
from tinystories.io_utils import (
    atomic_file,
    config_hash,
    file_info,
    read_json,
    safe_name,
    write_json,
)
from tinystories.model import build_config
from tinystories.paths import configure_cache, get_paths
from tinystories.run_record import create_run, update_run
from tinystories.training_utils import (
    TokenSchedule,
    causal_loss,
    evaluate,
    open_tokens,
    precision_context,
    sample_batch,
)

DEFAULTS = {"sequence_length": 512, "seed": 661, "dtype": "bf16", "train_split": "train",
            "log_every_steps": 1}


def derived_registration(manifest, train_split):
    """Validate derived source/parameter provenance; return selected registered asset identities."""
    candidates = [(key, value) for key, value in manifest.get('derived_splits', {}).items()
                  if (key == 'p007' or key.startswith('p011_'))
                  and train_split in value.get('splits', {})]
    if not candidates:
        raise ValueError(f"Unregistered derived split: {train_split}")
    if len(candidates) != 1:
        raise ValueError(f'Ambiguous derived registration: {train_split}')
    key, registered = candidates[0]
    label = key.upper()
    names = [f"{train_split}{suffix}" for suffix in (".bin", "_offsets.npy", "_ids.txt")]
    outputs = registered.get("outputs", {})
    if any(name not in outputs for name in names):
        raise ValueError(f"Incomplete {label} registration for derived split: {train_split}")
    source, parameters = registered.get("source", {}), registered.get("parameters", {})
    source_names = ("train.bin", "train_offsets.npy", "stories_train.jsonl")
    expected_source = {"p004_fingerprint": manifest.get("fingerprint"),
                       "tokenizer": manifest.get("tokenizer"),
                       "train_assets": {name: manifest["outputs"].get(name) for name in source_names}}
    if (not expected_source["p004_fingerprint"] or not expected_source["tokenizer"]
            or any(info is None for info in expected_source["train_assets"].values())
            or source != expected_source or not parameters
            or registered.get("fingerprint") != config_hash({"source": source, "parameters": parameters})):
        raise ValueError(f"Stale or invalid {label} source/parameter fingerprint: {train_split}")
    return {name: outputs[name] for name in names}


def asset_identity(processed, train_split):
    """Validate selected manifest output hashes; return their immutable content identity."""
    manifest = read_json(processed / "manifest.json")
    outputs = manifest["outputs"]
    names = [f"{split}.bin" for split in (train_split, "dev", "val")]
    names += [f"eval_windows_{split}.npy" for split in ("dev", "val")]
    registered = {}
    if train_split.startswith(('train_topk', 'train_random_')) or any(
            train_split in value.get('splits', {}) for key, value in
            manifest.get('derived_splits', {}).items() if key.startswith('p011_')
            and train_split != 'train'):
        registered = derived_registration(manifest, train_split)
        names += [f"{train_split}_offsets.npy", f"{train_split}_ids.txt"]
    hashes = {}
    for name in names:
        if name not in outputs:
            raise ValueError(f"Missing manifest asset: {name}")
        if not (processed / name).is_file() or file_info(processed / name) != outputs[name]:
            raise ValueError(f"Corrupt manifest asset: {name}")
        if name in registered and outputs[name] != registered[name]:
            label = 'P007' if train_split == 'train_topk' or train_split.startswith('train_random_s') else 'P011'
            raise ValueError(f"{label} registration differs from manifest asset: {name}")
        hashes[name] = outputs[name]["sha256"]
    return config_hash(hashes)


def initial_model(config):
    """Seed and construct the training model explicitly on CPU; return model and state hash."""
    random.seed(config["seed"])
    np.random.seed(config["seed"])
    torch.manual_seed(config["seed"])
    with torch.device("cpu"):
        model = GPTNeoForCausalLM(build_config(**config["model"]))
    digest = hashlib.sha256()
    for name, value in sorted(model.state_dict().items()):
        tensor = value.detach().cpu().contiguous()
        header = json.dumps([name, str(tensor.dtype), list(tensor.shape)], separators=(",", ":"))
        digest.update(header.encode() + b"\n")
        digest.update(tensor.reshape(-1).view(torch.uint8).numpy().tobytes())
    return model, digest.hexdigest()


def apply_overrides(config, overrides):
    """Cast key=value overrides to original scalar types; return effective config."""
    for override in overrides:
        key, separator, value = override.partition("=")
        parts = key.split(".")
        target = config
        if len(parts) == 2 and parts[0] == "model":
            target = config["model"]
        elif len(parts) != 1:
            raise ValueError(f"Unknown override key: {key}")
        name = parts[-1]
        if not separator or name not in target:
            raise ValueError(f"Unknown or malformed override: {override}")
        original = target[name]
        if type(original) not in (str, int, float, bool):
            raise ValueError(f"Override key must be scalar: {key}")
        try:
            if isinstance(original, bool):
                if value.lower() not in ("true", "false"):
                    raise ValueError("expected true or false")
                target[name] = value.lower() == "true"
            else:
                target[name] = type(original)(value)
        except ValueError as error:
            raise ValueError(f"Invalid override {override}: {error}") from error
    return config


def load_config(path, overrides=()):
    """Return validated effective training config from a YAML path, with defaults."""
    config = apply_overrides(DEFAULTS | yaml.safe_load(Path(path).read_text()), overrides)
    milestones = config.get("milestone_tokens", [])
    if not isinstance(milestones, list) or any(type(v) is not int or v <= 0 for v in milestones):
        raise ValueError("milestone_tokens must be a list of positive integers")
    positive = ("token_budget", "batch_tokens", "micro_batch", "eval_every_tokens",
                "eval_tokens", "ckpt_every_tokens", "sequence_length", "log_every_steps")
    for name in positive:
        if not isinstance(config[name], int) or config[name] <= 0:
            raise ValueError(f"{name} must be a positive integer")
    unit = config["micro_batch"] * config["sequence_length"]
    if config["batch_tokens"] % unit:
        raise ValueError("batch_tokens must be divisible by micro_batch * sequence_length")
    if config["dtype"] not in ("bf16", "fp32"):
        raise ValueError("dtype must be bf16 or fp32")
    for name in ("lr", "min_lr", "weight_decay", "grad_clip"):
        if not math.isfinite(config[name]) or config[name] < 0:
            raise ValueError(f"{name} must be finite and nonnegative")
    if config["lr"] <= 0 or config["min_lr"] > config["lr"] or config["grad_clip"] <= 0:
        raise ValueError("Invalid learning rate or gradient clip")
    if not 0 <= config["warmup_tokens"] < config["token_budget"]:
        raise ValueError("warmup_tokens must be in [0, token_budget)")
    if config["eval_tokens"] < config["sequence_length"]:
        raise ValueError("eval_tokens must cover at least one full window")
    safe_name(config["train_split"])
    model = config["model"]
    if "ctx" in model and model["ctx"] != config["sequence_length"]:
        raise ValueError("Model ctx and sequence_length disagree")
    model["ctx"] = config["sequence_length"]
    return config


class Trainer:
    """Single-device optimizer, independent sampler and resumable counters."""

    def __init__(self, config, paths, run_id, device, compile_model, interruption=None, assets=None):
        """Construct trainer from validated config/paths; do not start training."""
        self.config, self.paths = config, paths
        self.device = torch.device(device)
        self.fingerprint = config_hash(config)
        self.asset_fingerprint = assets or asset_identity(paths.processed, config["train_split"])
        self.directory = paths.runs / safe_name(run_id)
        self.checkpoints = paths.checkpoint / run_id
        self.tokens, self.step = 0, 0
        self.interruption = interruption if interruption is not None else Event()
        self.last_metrics = {}
        self.model, self.init_weight_sha256 = initial_model(config)
        self.init_hash_source = "observed"
        self.generator = torch.Generator().manual_seed(config["seed"])
        self.model = self.model.to(self.device)
        self.optimizer = torch.optim.AdamW(self.model.parameters(), lr=config["lr"],
                                          betas=(0.9, 0.95), weight_decay=config["weight_decay"])
        self.scheduler = TokenSchedule(self.optimizer, config)
        self.stream = open_tokens(paths.processed / f"{config['train_split']}.bin", config["sequence_length"])
        self.compute_model = self.model
        if compile_model:
            if not callable(getattr(torch, "compile", None)):
                raise RuntimeError("torch.compile unavailable; use --no-compile")
            self.compute_model = torch.compile(self.model)
        self.start_time = time.perf_counter()
        self.start_tokens = 0
        self.log_time = self.start_time
        self.log_tokens = 0

    def request_interrupt(self, signum, frame):
        """Set an interruption flag on SIGUSR1; perform no I/O in the handler."""
        self.interrupted = True

    @property
    def interrupted(self):
        """Return whether startup/training has received an interruption request."""
        return self.interruption.is_set()

    @interrupted.setter
    def interrupted(self, value):
        """Set or clear the shared interruption flag from value; return nothing."""
        self.interruption.set() if value else self.interruption.clear()

    def restore(self, checkpoint, state=None):
        """Restore all training state from checkpoint, validating config identity."""
        state = state or load_checkpoint(checkpoint, self.fingerprint, self.asset_fingerprint)
        recorded_hash = state.get("init_weight_sha256")
        if recorded_hash is not None and recorded_hash != self.init_weight_sha256:
            raise ValueError("Checkpoint initialization hash differs from CPU construction")
        self.init_hash_source = (state.get("init_hash_source", "reconstructed_on_resume")
                                 if recorded_hash is not None else "reconstructed_on_resume")
        self.model.load_state_dict(state["model"])
        self.optimizer.load_state_dict(state["optimizer"])
        self.scheduler.load_state_dict(state["scheduler"])
        self.tokens, self.step = state["tokens"], state["step"]
        self.last_metrics = state["last_metrics"]
        restore_rng(state["rng"], self.generator)
        save_milestones(checkpoint, self.config.get("milestone_tokens", []), self.tokens)
        self.start_tokens = self.log_tokens = self.tokens
        self.start_time = self.log_time = time.perf_counter()
        self.trim_metrics()

    def trim_metrics(self):
        """Remove metrics beyond resumed checkpoint so replay does not duplicate steps."""
        path = self.directory / "metrics.jsonl"
        if path.exists():
            content = path.read_bytes()
            prefix = content[:content.rfind(b"\n") + 1]
            rows = [json.loads(line) for line in prefix.splitlines()]
            with atomic_file(path) as stream:
                for row in rows:
                    if row["tokens"] <= self.tokens:
                        stream.write(json.dumps(row) + "\n")

    def checkpoint(self, final=False):
        """Save complete optimizer-boundary state and return its published directory."""
        if self.step == 0:
            raise ValueError("Cannot checkpoint before the first optimizer step")
        state = {"config_hash": self.fingerprint, "asset_fingerprint": self.asset_fingerprint,
                 "train_split": self.config["train_split"], "model": self.model.state_dict(),
                 "optimizer": self.optimizer.state_dict(), "scheduler": self.scheduler.state_dict(),
                 "rng": rng_state(self.generator), "tokens": self.tokens, "step": self.step,
                 "last_metrics": self.last_metrics, "init_weight_sha256": self.init_weight_sha256,
                 "init_hash_source": self.init_hash_source}
        saved = save_checkpoint(self.checkpoints, state, final)
        save_milestones(saved, self.config.get("milestone_tokens", []), self.tokens)
        return saved

    def optimizer_step(self):
        """Accumulate exactly batch_tokens shifted targets and return mean loss and LR."""
        c = self.config
        accumulation = c["batch_tokens"] // (c["micro_batch"] * c["sequence_length"])
        self.model.train()
        self.optimizer.zero_grad(set_to_none=True)
        losses = []
        rate = self.optimizer.param_groups[0]["lr"]
        for _ in range(accumulation):
            inputs, targets = sample_batch(self.stream, c["micro_batch"], c["sequence_length"],
                                           self.generator, self.device)
            with precision_context(self.device, c["dtype"]):
                loss = causal_loss(self.compute_model, inputs, targets)
            if not torch.isfinite(loss):
                raise FloatingPointError("Non-finite training loss")
            (loss / accumulation).backward()
            losses.append(loss.detach())
        torch.nn.utils.clip_grad_norm_(self.model.parameters(), c["grad_clip"], error_if_nonfinite=True)
        self.optimizer.step()
        self.tokens += c["batch_tokens"]
        self.step += 1
        self.scheduler.step(self.tokens)
        return torch.stack(losses).mean().item(), rate

    def evaluation(self):
        """Return dev/val losses using fixed saved windows and no sampler draws."""
        measured = {}
        for split in ("dev", "val"):
            value = evaluate(self.model, self.paths.processed, split, self.config,
                             self.device, lambda: self.interrupted)
            if value is None or self.interrupted:
                return None
            measured[f"{split}_loss"] = value
        self.append_metrics({"kind": "eval", "tokens": self.tokens, "step": self.step, **measured})
        return measured

    def append_metrics(self, row):
        """Append one measured row to metrics.jsonl, flushing it to the OS."""
        with (self.directory / "metrics.jsonl").open("a", encoding="utf-8") as stream:
            stream.write(json.dumps(row, allow_nan=False) + "\n")
            stream.flush()

    def log(self, loss, rate):
        """Append current training loss/speed/memory without stale held-out values."""
        now = time.perf_counter()
        memory = torch.cuda.max_memory_allocated(self.device) / 1e9 if self.device.type == "cuda" else 0.0
        self.last_metrics = {"kind": "train", "tokens": self.tokens, "step": self.step, "train_loss": loss,
                             "lr": rate, "tokens_per_sec": (self.tokens - self.log_tokens) / max(now - self.log_time, 1e-9),
                             "peak_mem_gb": memory}
        self.append_metrics(self.last_metrics)
        self.log_time, self.log_tokens = now, self.tokens

    def run(self, record, max_steps=None):
        """Run to budget/interruption/test step limit; return 0 when done, else 99."""
        c = self.config
        saved_hash = read_json(record).get("init_weight_sha256")
        if saved_hash is not None and saved_hash != self.init_weight_sha256:
            raise ValueError("Run initialization hash differs from CPU construction")
        update_run(record, "running", tokens=self.tokens, step=self.step,
                   init_weight_sha256=self.init_weight_sha256, init_device="cpu",
                   init_hash_source=self.init_hash_source)
        evaluated = self.evaluation() if self.step == 0 and not self.interrupted else None
        completed_here = 0
        while self.tokens < c["token_budget"] and not self.interrupted:
            before = self.tokens
            loss, rate = self.optimizer_step()
            completed_here += 1
            if self.interrupted:
                self.log(loss, rate)
                return self.interrupt(record)
            due_eval = before // c["eval_every_tokens"] != self.tokens // c["eval_every_tokens"]
            if self.step % c["log_every_steps"] == 0 or due_eval or self.tokens >= c["token_budget"]:
                self.log(loss, rate)
            if due_eval or self.tokens >= c["token_budget"]:
                evaluated = self.evaluation()
            if self.interrupted:
                return self.interrupt(record)
            due_ckpt = before // c["ckpt_every_tokens"] != self.tokens // c["ckpt_every_tokens"]
            if due_ckpt:
                self.checkpoint()
            if max_steps is not None and completed_here >= max_steps:
                self.interrupted = True
        if self.interrupted:
            return self.interrupt(record)
        if self.tokens >= c["token_budget"]:
            if evaluated is None:
                evaluated = self.evaluation()
            if self.interrupted:
                return self.interrupt(record)
            self.finish(record, evaluated)
            return 0
        return self.interrupt(record)

    def interrupt(self, record):
        """Publish the last completed optimizer boundary, or exit without a step-0 save."""
        if self.step > 0:
            self.checkpoint()
        update_run(record, "interrupted", tokens=self.tokens, step=self.step)
        return 99

    def finish(self, record, evaluated):
        """Publish final checkpoint/metrics and done status only at completed budget."""
        self.checkpoint(final=True)
        elapsed = time.perf_counter() - self.start_time
        write_json(self.directory / "final_metrics.json", {
            **self.last_metrics, **evaluated, "tokens": self.tokens, "step": self.step,
            "session_elapsed_seconds": elapsed,
            "session_tokens_per_sec": (self.tokens - self.start_tokens) / max(elapsed, 1e-9),
        })
        update_run(record, "done", tokens=self.tokens, step=self.step)


def train(config_path, run_id, resume=False, no_compile=False, device="cuda", git_sha="unknown", max_steps=None, overrides=()):
    """Run training CLI logic; max_steps permits bounded synthetic recovery tests."""
    interruption = Event()
    previous = signal.signal(signal.SIGUSR1, lambda signum, frame: interruption.set())
    try:
        return train_with_interrupt(config_path, run_id, resume, no_compile, device,
                                    git_sha, max_steps, interruption, overrides)
    finally:
        signal.signal(signal.SIGUSR1, previous)


def train_with_interrupt(config_path, run_id, resume, no_compile, device, git_sha, max_steps, interruption, overrides=()):
    """Preflight immutable identities before opening a writable training session."""
    paths = get_paths()
    record = paths.runs / safe_name(run_id) / "run.json"
    overrides = list(overrides)
    config = load_config(config_path, overrides)
    fingerprint = config_hash(config)
    if record.exists() and read_json(record)["config_hash"] != fingerprint:
        raise ValueError("Run config hash differs from current config")
    if record.exists() and read_json(record)["status"] == "done" and (record.parent / "final_metrics.json").is_file():
        return 0
    assets = asset_identity(paths.processed, config["train_split"])
    if record.exists():
        saved = read_json(record)
        if saved["config_hash"] != fingerprint:
            raise ValueError("Run config hash differs from current config")
        if saved.get("asset_fingerprint") != assets:
            raise ValueError("Run asset fingerprint differs from current data")
    latest = latest_checkpoint(paths.checkpoint / run_id)
    if not resume and (latest or (record.parent / "metrics.jsonl").exists()):
        raise ValueError("Existing run output/checkpoint; pass --resume or choose a new run ID")
    state = load_checkpoint(latest, fingerprint, assets) if resume and latest else None
    record = create_run(paths, run_id, sys.argv, git_sha, config["seed"], fingerprint,
                        asset_fingerprint=assets, train_split=config["train_split"], overrides=overrides)
    return execute_training(config, paths, run_id, record, assets, latest, state,
                            resume, no_compile, device, max_steps, interruption)


def execute_training(config, paths, run_id, record, assets, latest, state, resume,
                     no_compile, device, max_steps, interruption):
    """Execute a validated session; preserve recorded progress if restoration fails."""
    trainer = None
    restored = False
    try:
        trainer = Trainer(config, paths, run_id, device, not no_compile, interruption, assets)
        if resume and latest:
            trainer.restore(latest, state)
        elif resume:
            trainer.trim_metrics()
        restored = True
        with atomic_file(record.parent / "config.yaml") as stream:
            yaml.safe_dump(config, stream)
        return trainer.run(record, max_steps)
    except Exception as error:
        update_run(record, "failed", error=f"{type(error).__name__}: {error}",
                   tokens=trainer.tokens if restored else read_json(record)["tokens"])
        raise


def main(argv=None):
    """Parse argv; print a read-only config hash or return the trainer's exit code."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path)
    parser.add_argument("--run-id")
    hash_mode = parser.add_mutually_exclusive_group()
    hash_mode.add_argument("--print-config-hash", type=Path, metavar="CONFIG",
                        help="print the effective config hash without training or writing outputs")
    hash_mode.add_argument("--print-init-hash", type=Path, metavar="CONFIG",
                          help="construct the seeded model on CPU and print its initial state hash")
    parser.add_argument("--resume", action="store_true")
    parser.add_argument("--no-compile", action="store_true")
    parser.add_argument("--device", choices=("cuda", "cpu"), default="cuda")
    parser.add_argument("--git-sha", default=os.environ.get("TS_GIT_SHA", "unknown"))
    parser.add_argument("--set", dest="overrides", action="append", default=[], metavar="KEY=VALUE")
    args = parser.parse_args(argv)
    if args.print_config_hash is not None or args.print_init_hash is not None:
        if args.config is not None or args.run_id is not None:
            parser.error("hash modes cannot be combined with --config or --run-id")
        config = load_config(args.print_config_hash or args.print_init_hash, args.overrides)
        print(config_hash(config) if args.print_config_hash else initial_model(config)[1])
        return 0
    if args.config is None or args.run_id is None:
        parser.error("--config and --run-id are required for training")
    configure_cache()
    return train(args.config, args.run_id, args.resume, args.no_compile, args.device, args.git_sha,
                 overrides=args.overrides)


if __name__ == "__main__":
    raise SystemExit(main())
