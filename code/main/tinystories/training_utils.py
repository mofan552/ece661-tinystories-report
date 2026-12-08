"""Sampling, token-driven learning rates and fixed-window causal evaluation."""

import math
from contextlib import nullcontext

import numpy as np
import torch
import torch.nn.functional as functional


def open_tokens(path, length):
    """Memory-map uint16 path, rejecting empty or too-short shifted-token streams."""
    if path.stat().st_size % 2 or path.stat().st_size <= length * 2:
        raise ValueError(f"Token stream must contain at least {length + 1} uint16 tokens: {path}")
    return np.memmap(path, dtype="<u2", mode="r")


def sample_batch(stream, micro_batch, length, generator, device):
    """Draw contiguous length+1 spans using generator; return shifted input/target."""
    starts = torch.randint(len(stream) - length, (micro_batch,), generator=generator)
    array = np.stack([stream[int(start):int(start) + length + 1] for start in starts])
    values = torch.as_tensor(array.astype(np.int64), device=device)
    return values[:, :-1], values[:, 1:]


def precision_context(device, dtype):
    """Return bf16 autocast when requested, otherwise a no-op context manager."""
    return torch.autocast(device_type=device.type, dtype=torch.bfloat16) if dtype == "bf16" else nullcontext()


def causal_loss(model, inputs, targets):
    """Return mean next-token cross-entropy on explicitly shifted targets."""
    logits = model(inputs, use_cache=False).logits
    return functional.cross_entropy(logits.float().reshape(-1, logits.shape[-1]), targets.reshape(-1))


class TokenSchedule:
    """Serializable warmup/cosine schedule driven solely by completed tokens."""

    def __init__(self, optimizer, config):
        """Bind optimizer/config and initialize the first optimizer-step learning rate."""
        self.optimizer = optimizer
        self.config = config
        self.tokens = 0
        self.step(0)

    def rate(self, tokens):
        """Return the learning rate for tokens, clamped at the configured floor."""
        c = self.config
        if c["warmup_tokens"] and tokens < c["warmup_tokens"]:
            return c["lr"] * tokens / c["warmup_tokens"]
        fraction = (tokens - c["warmup_tokens"]) / max(1, c["token_budget"] - c["warmup_tokens"])
        fraction = min(1.0, max(0.0, fraction))
        return c["min_lr"] + (c["lr"] - c["min_lr"]) * (1 + math.cos(math.pi * fraction)) / 2

    def step(self, tokens):
        """Set next-step LR from completed tokens; return no value."""
        self.tokens = tokens
        rate = self.rate(tokens + self.config["batch_tokens"])
        for group in self.optimizer.param_groups:
            group["lr"] = rate

    def state_dict(self):
        """Return scheduler's completed-token counter for checkpoint serialization."""
        return {"tokens": self.tokens}

    def load_state_dict(self, state):
        """Restore the serialized token counter and corresponding optimizer LR."""
        self.step(state["tokens"])


@torch.no_grad()
def evaluate(model, processed, split, config, device, interrupted=lambda: False):
    """Return mean causal loss over a fixed prefix of saved split coordinates."""
    length = config["sequence_length"]
    stream = open_tokens(processed / f"{split}.bin", length)
    coordinates = np.load(processed / f"eval_windows_{split}.npy", allow_pickle=False)
    if coordinates.ndim != 2 or coordinates.shape[1] != 2 or not len(coordinates):
        raise ValueError(f"Invalid fixed evaluation coordinates for {split}")
    required = math.ceil(config["eval_tokens"] / length)
    if len(coordinates) < required:
        raise ValueError(f"Not enough fixed evaluation windows for {split}")
    was_training = model.training
    model.eval()
    total, count = 0.0, 0
    try:
        for start, size in coordinates[:required]:
            if interrupted():
                return None
            if size != length or start < 0 or start + size >= len(stream):
                raise ValueError(f"Invalid evaluation window for {split}")
            size = min(int(size), config["eval_tokens"] - count)
            values = torch.tensor(np.asarray(stream[start:start + size + 1], dtype=np.int64), device=device)
            with precision_context(device, config["dtype"]):
                loss = causal_loss(model, values[:-1][None], values[1:][None])
            total += loss.item() * size
            count += size
    finally:
        model.train(was_training)
    return None if interrupted() else total / count
