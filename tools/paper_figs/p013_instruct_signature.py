"""Measure a post hoc header-prediction signature on matched validation samples."""

import argparse
import csv
import hashlib
import io
import json
import os
import random
import re
import tempfile
from collections import Counter
from pathlib import Path

import numpy as np
import torch
import transformers
import yaml
from huggingface_hub import hf_hub_download, snapshot_download
from transformers import AutoModelForCausalLM, AutoTokenizer

from tinystories.eval.generate import DATA_CONFIG, load_model, load_yaml
from tinystories.eval.weights import resolved_weight_files
from tinystories.io_utils import file_info, read_json
from tinystories.paths import get_paths

CONFIG = Path(__file__).resolve().parents[2] / "code/main/configs"
STATUS = "post hoc, exploratory, not registered"
HEADER = re.compile(r"(?m)^(Random sentence|Features|Words|Summary|Story):")
EOS, SEED = 50256, 661
DATA = {
    "instruct": ("roneneldan/TinyStoriesInstruct", "TinyStories-Instruct-valid.txt",
                 "ee050ed1f8720795be342921335e821856a2b42e",
                 "5c54f64a9134334601336050c3f2250099d0a1a796b5ca46e14c61d2b4aee449"),
    "plain": ("roneneldan/TinyStories", "TinyStories-valid.txt",
              "f54c09fd23315a6f9c86f9dc80f725de7d8f9c64",
              "94e431816c4cce81ff71e4408ff8d3bda9a42e8d2663986697c3954288cb38b4"),
}
# Pinned .bin digests from the published release provenance table.
RELEASED = {
    "released_1m": "07f9609ea882b8163ff3b23d40e2b82cb715d409631beb15c84b164f3877dae7",
    "released_3m": "0e4f93a86407a3f685520e48481a236c7b5e3a4f8e4fc8d1e58f3a748d97a37c",
    "released_8m": "22c355bfabebc1f6c861b3f5d7a801e96c7f6da4af4bb0f7780096ab82ea6716",
    "released_28m": "8ddd260f51b439744c8cc785b5516327d4bf32e31ccbfa9009bfadf12557fcf5",
    "released_33m": "41316d3bad3cf7766cbc36443a71c5ef05321a1c4fa14855df537998c6dad302",
    "released_1layer_21m": "e4afe8f12f705ae981e4381865ccfee9a3950854f8850fae2977fe9f84ae3a57",
    "released_2layers_33m": "b75ab0c9fbac45c194f14751616514c86dea23dd380891f5135a3adb664bbb43",
}
INSTRUCT = {
    "1M": ("91a21569cfb24446d543b05b7f6f273c84d028b5",
           "1424eb5d86382f74a80bb41f0b61eebbaff614a51c615bd51e51272467b54e3b"),
    "3M": ("59dda77dd86dcba794aa1612141f6026eea32b5c",
           "ebffa5a2215f2119211abf3c72131058b0ed99bb9b1d35642467eae3ee96d5bc"),
    "8M": ("5c0ee6f7ff9a27423dba63d98fac17bf3239cb92",
           "abc53547a64f3490ed82ccaf6435549e3ce461a2bea3a2b43b00ac0ac44c8250"),
    "28M": ("96c7ddf6012aaec1b227a1a663f09de016de0621",
            "6a08f03c0a16cd2719bcc6dbcdf07c5a03c69e878c3e9005e633a3281c22ecf8"),
    "33M": ("a16a5748e848e534c3efa91b4d96dd752db27e5f",
            "08b1e98e725f2009cfb13479bbbb6919acd11bec085059ee6b1979e6e9fa25fd"),
}
IDENTITY_PAIRS = [
    ("released_1layer_21m", "roneneldan/TinyStories-Instuct-1Layer-21M", "1132ffe264bcb45bd0cb86c370f41e7442fdcef1"),
    ("released_2layers_33m", "roneneldan/TinyStories-Instruct-2Layers-33M", "aa1f924af0f074107f4332bad240a57fd17b02af"),
]
OWN_PLAIN = tuple(f"exp-20261109-{config}-s661" for config in ("ref", "deep_narrow", "shallow_wide"))
RULE = ("If max(instruct marker) >= min(base marker), both probes are undetermined. "
        "Otherwise marker <= max(instruct marker) is instruct-like, marker >= min(base marker) "
        "is base-like, and an intermediate marker is between.")


def model_rows():
    """Build the ordered model table. Args: none. Returns: pinned model dictionaries."""
    registry = yaml.safe_load((CONFIG / "eval_models.yaml").read_bytes())["models"]
    by_key = {row["key"]: row for row in registry}
    rows = [dict(key=k, repo=by_key[k]["name"], revision=by_key[k]["revision"], weight_sha256=h)
            for k, h in RELEASED.items()]
    for size, (rev, digest) in INSTRUCT.items():
        rows.append(dict(key="instruct_" + size.lower(), repo="roneneldan/TinyStories-Instruct-" + size,
                         revision=rev, weight_sha256=digest))
    rows.extend(by_key[key] for key in OWN_PLAIN)
    return rows


def publish(path, content):
    """Atomically install immutable bytes. Args: path, encoded content. Returns: None."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent) as tmp:
        tmp.write(content)
        tmp.flush()
        os.fsync(tmp.fileno())
        try:
            os.link(tmp.name, path)
        except FileExistsError:
            if path.read_bytes() != content:
                raise FileExistsError(f"Conflicting complete file: {path}") from None


def publish_json(path, value):
    """Publish canonical JSON. Args: destination and JSON value. Returns: None."""
    publish(path, (json.dumps(value, sort_keys=True, allow_nan=False) + "\n").encode())


def verify_file(path, expected):
    """Check all file bytes. Args: local path, expected SHA-256. Returns: measured SHA-256."""
    digest = file_info(path)["sha256"]
    if digest != expected:
        raise ValueError(f"SHA-256 mismatch: {path}")
    return digest


def sample_texts(raw, corpus):
    """Select sorted indices. Args: decoded file and corpus name. Returns: counts and sample."""
    pieces = [text for piece in raw.split("<|endoftext|>") if (text := piece.strip())]
    before = len(pieces)
    if corpus == "instruct":
        pieces = [text for text in pieces if re.search(r"(?m)^Story:", text)]
    indices = sorted(random.Random(SEED).sample(range(len(pieces)), 1000))
    return dict(before_filter=before, after_filter=len(pieces), dropped=before - len(pieces),
                indices=indices, texts=[pieces[i] for i in indices])


def project_tokenizer():
    """Read tokenizer identity. Args: none. Returns: name and revision."""
    spec = yaml.safe_load((CONFIG / "data.yaml").read_bytes())["tokenizer"]
    return {k: spec[k] for k in ("name", "revision")}


def tokenizer_for(spec, offline):
    """Load pinned fast tokenizer. Args: tokenizer identity, offline flag. Returns: tokenizer."""
    tokenizer = AutoTokenizer.from_pretrained(spec["name"], revision=spec["revision"],
                                              use_fast=True, local_files_only=offline)
    if not tokenizer.is_fast or tokenizer.eos_token_id != EOS:
        raise ValueError("Expected fast tokenizer with EOS 50256")
    return tokenizer


def shallow_identity(snapshots):
    """Compare pinned releases. Args: model rows, snapshot paths and verified digests by key. Returns: identity rows."""
    rows = []
    for key, repo, revision in IDENTITY_PAIRS:
        standard, directory, standard_bin = snapshots[key]
        instruct = Path(snapshot_download(repo, revision=revision, allow_patterns=["config.json", "pytorch_model.bin"]))
        standard_config = file_info(directory / "config.json")["sha256"]
        instruct_config = file_info(instruct / "config.json")["sha256"]
        instruct_bin = file_info(instruct / "pytorch_model.bin")["sha256"]
        rows.append(dict(standard_key=key, standard_repo=standard["repo"], standard_revision=standard["revision"],
                         standard_bin_sha256=standard_bin, standard_config_sha256=standard_config,
                         instruct_repo=repo, instruct_revision=revision, instruct_bin_sha256=instruct_bin,
                         instruct_config_sha256=instruct_config, bin_identical=standard_bin == instruct_bin,
                         config_identical=standard_config == instruct_config))
    return rows


def prepare(out):
    """Cache verified inputs and freeze samples. Args: output directory. Returns: None."""
    plan = dict(status=STATUS, git_sha=os.environ["TS_GIT_SHA"], data={}, models=model_rows(),
                tokenizer=project_tokenizer())
    tokenizer_for(plan["tokenizer"], offline=False)
    for corpus, (repo, name, rev, digest) in DATA.items():
        path = Path(hf_hub_download(repo, name, repo_type="dataset", revision=rev))
        verify_file(path, digest)
        plan["data"][corpus] = dict(repo=repo, file=name, revision=rev, sha256=digest,
                                    **sample_texts(path.read_bytes().decode("utf-8"), corpus))
    plan["headers"] = [header_counts(text) for text in plan["data"]["instruct"]["texts"]]
    plan["own_weights"] = {}
    snapshots = {}
    for row in plan["models"]:
        if row["key"] in OWN_PLAIN:
            plan["own_weights"][row["key"]] = resolved_weight_files(row, get_paths())
            continue
        directory = snapshot_download(row["repo"], revision=row["revision"],
                                      allow_patterns=["config.json", "pytorch_model.bin", "generation_config.json"])
        directory = Path(directory)
        bin_digest = verify_file(directory / "pytorch_model.bin", row["weight_sha256"])
        snapshots[row["key"]] = row, directory, bin_digest
    plan["shallow_identity"] = shallow_identity(snapshots)
    publish_json(out / "plan.json", plan)


def header_sections(text):
    """Split line-initial header matches at the first Story. Args: raw text. Returns: pre, post."""
    matches = list(HEADER.finditer(text))
    cut = next(i + 1 for i, match in enumerate(matches) if match[1] == "Story")
    return matches[:cut], matches[cut:]


def header_counts(text):
    """Describe full-text headers before truncation. Args: Instruct text. Returns: last label and counts."""
    pre, post = header_sections(text)
    return dict(last_header=(post or pre)[-1][1], after_story=dict(Counter(m[1] for m in post)))


def labels_for(text, offsets, corpus, *, split_markers=False):
    """Label token spans. Args: text, offsets, corpus and marker granularity. Returns: aligned names."""
    if corpus == "plain":
        return ["plain"] * len(offsets)
    pre, post = header_sections(text)
    body_start = pre[-1].end()
    body_end = post[0].start() if post else len(text)
    labels = []
    for start, end in offsets:
        if any(start < m.end() and end > m.start() for m in pre):
            labels.append("marker_pre" if split_markers else "marker")
        elif any(start < m.end() and end > m.start() for m in post):
            labels.append("marker_post" if split_markers else "marker")
        else:
            labels.append("story" if body_start <= start < body_end else "other")
    return labels


@torch.inference_mode()
def score_text(model, tokenizer, text, corpus):
    """Score one truncated sequence. Args: model, tokenizer, text, corpus. Returns: label totals."""
    encoded = tokenizer(text, add_special_tokens=False, return_offsets_mapping=True,
                        truncation=True, max_length=511)
    labels = labels_for(text, encoded["offset_mapping"], corpus, split_markers=True)
    ids = torch.tensor([[EOS, *encoded["input_ids"]]], device=model.device)
    logits = model(ids, use_cache=False).logits[0, :-1]
    nll = torch.nn.functional.cross_entropy(logits, ids[0, 1:], reduction="none").tolist()
    names = ("plain",) if corpus == "plain" else ("marker", "marker_pre", "marker_post", "story", "other")
    totals = {name: [0.0, 0] for name in names}
    for label, value in zip(labels, nll, strict=True):
        totals[label][0] += value
        totals[label][1] += 1
        if label in ("marker_pre", "marker_post"):
            totals["marker"][0] += value
            totals["marker"][1] += 1
    return totals


def read_plan(path):
    """Read and identify exact plan bytes. Args: plan path. Returns: plan and SHA-256."""
    raw = path.read_bytes()
    plan = json.loads(raw)
    if plan["models"] != model_rows() or plan["tokenizer"] != project_tokenizer():
        raise ValueError("Plan disagrees with pinned models or tokenizer")
    return plan, hashlib.sha256(raw).hexdigest()


def load_released(row, plan):
    """Load a pinned Hub binary offline. Args: model row and plan. Returns: fp32 GPU model and tokenizer."""
    repo, rev = row["repo"], row["revision"]
    weight = hf_hub_download(repo, "pytorch_model.bin", revision=rev, local_files_only=True)
    verify_file(weight, row["weight_sha256"])
    tokenizer = tokenizer_for(plan["tokenizer"], offline=True)
    model = AutoModelForCausalLM.from_pretrained(repo, revision=rev, use_safetensors=False,
                                                 dtype=torch.float32, local_files_only=True).eval().cuda()
    return model, tokenizer


def score(path, index, out):
    """Evaluate one array element. Args: plan path, one-based index, output root. Returns: None."""
    plan, digest = read_plan(path)
    row = plan["models"][index - 1]
    torch.set_float32_matmul_precision("highest")
    if row["key"] in OWN_PLAIN:
        model, tokenizer = load_model(row, get_paths(), load_yaml(DATA_CONFIG))
        weights = model._p005_weights
        if weights != plan["own_weights"][row["key"]]:
            raise ValueError(f"Checkpoint differs from prepared plan: {row['key']}")
    else:
        model, tokenizer = load_released(row, plan)
        weights = [dict(file="pytorch_model.bin", sha256=row["weight_sha256"])]
    scores = {corpus: [score_text(model, tokenizer, text, corpus) for text in data["texts"]]
              for corpus, data in plan["data"].items()}
    publish_json(out / "scores" / (row["key"] + ".json"),
                 dict(model=row, plan_sha256=digest, torch=torch.__version__,
                      transformers=transformers.__version__, gpu=torch.cuda.get_device_name(),
                      scores=scores, model_weights=weights))


def summarize(scores):
    """Pool NLL and bootstrap by text. Args: per-corpus label totals. Returns: metrics and counts."""
    pairs = {name: np.asarray([row[name] for row in scores[corpus]], dtype=np.float64)
             for corpus, names in (("plain", ["plain"]), ("instruct", ["marker", "marker_pre", "marker_post", "story", "other"]))
             for name in names}
    totals = {name: arr.sum(axis=0) for name, arr in pairs.items()}
    totals["instruct_all"] = sum(totals[k] for k in ("marker", "story", "other"))
    result = {name: float(totals[name][0] / totals[name][1])
              for name in ("plain", "marker", "story", "instruct_all")}
    for name in ("marker_pre", "marker_post"):
        nll, count = totals[name]
        result[name] = float(nll / count) if count else None
    result["story_minus_plain"] = result["story"] - result["plain"]
    result.update({f"n_tokens_{k}": int(v[1]) for k, v in totals.items()})
    rng = np.random.default_rng(SEED)
    bootstrap = {}
    for corpus, names in (("instruct", ["marker", "story"]), ("plain", ["plain"])):
        n = len(scores[corpus])
        draws = rng.integers(n, size=(2000, n))
        for name in names:
            sums, counts = pairs[name][draws].sum(axis=1).T
            if np.any(counts == 0):
                raise ValueError(f"Empty bootstrap token denominator: {name}")
            bootstrap[name] = sums / counts
    for name, samples in (("marker", bootstrap["marker"]),
                          ("story_minus_plain", bootstrap["story"] - bootstrap["plain"])):
        result[name + "_lo"], result[name + "_hi"] = np.percentile(samples, [2.5, 97.5])
    return result


def classify(rows, metric="marker"):
    """Apply the fixed reference rule. Args: summary rows. Returns: thresholds and probe decisions."""
    upper = max(row[metric] for row in rows if row["group"] == "instruct")
    lower = min(row[metric] for row in rows if row["group"] == "base")
    probes, own = {}, {}
    for row in rows:
        if row["group"] not in ("probe", "own_plain"):
            continue
        if upper >= lower:
            label = "undetermined"
        elif row[metric] <= upper:
            label = "instruct-like"
        elif row[metric] >= lower:
            label = "base-like"
        else:
            label = "between"
        if row["group"] == "probe":
            probes[row["key"]] = label
        else:
            own[row["key"]] = {metric: row[metric], "at_least_min_base": row[metric] >= lower, "label": label}
    return dict(rule=RULE, groups_separate=upper < lower, max_instruct_marker=upper,
                min_base_marker=lower, probes=probes, own_plain_check=own, metric=metric)


def aggregate(out):
    """Validate score files and publish both tables. Args: output root. Returns: None."""
    plan, digest = read_plan(out / "plan.json")
    rows = []
    groups = ["base"] * 5 + ["probe"] * 2 + ["instruct"] * 5 + ["own_plain"] * len(OWN_PLAIN)
    for model, group in zip(plan["models"], groups, strict=True):
        key = model["key"]
        record = read_json(out / "scores" / (key + ".json"))
        if record["model"] != model or record["plan_sha256"] != digest:
            raise ValueError(f"Model or plan hash mismatch: {key}")
        if group == "own_plain" and record["model_weights"] != plan["own_weights"][key]:
            raise ValueError(f"Checkpoint identity mismatch: {key}")
        scores = record["scores"]
        for corpus in DATA:
            if len(scores[corpus]) != len(plan["data"][corpus]["texts"]):
                raise ValueError(f"Incomplete scores: {key}/{corpus}")
        rows.append(dict(key=key, group=group, **summarize(scores)))
    csv_text = io.StringIO()
    columns = ["key", "group", "plain", "marker", "marker_lo", "marker_hi", "story", "instruct_all",
               "story_minus_plain", "story_minus_plain_lo", "story_minus_plain_hi"]
    columns.extend(f"n_tokens_{k}" for k in ("plain", "marker", "story", "other", "instruct_all"))
    columns.extend(["marker_pre", "marker_post", "n_tokens_marker_pre", "n_tokens_marker_post"])
    writer = csv.DictWriter(csv_text, fieldnames=columns)
    writer.writeheader()
    writer.writerows(rows)
    post_counts = Counter({name: 0 for name in ("Random sentence", "Features", "Words", "Summary", "Story")})
    for headers in plan["headers"]:
        post_counts.update(headers["after_story"])
    last_summary = sum(h["last_header"] == "Summary" for h in plan["headers"])
    summary = dict(status=STATUS, plan_sha256=digest, git_sha=plan["git_sha"], rows=rows,
                   texts_last_header_summary=last_summary, after_story_by_label=dict(post_counts),
                   preamble_only=classify(rows, "marker_pre"), **classify(rows))
    if "shallow_identity" in plan:
        summary["shallow_identity"] = plan["shallow_identity"]
    publish_json(out / "summary.json", summary)
    publish(out / "summary.csv", csv_text.getvalue().encode())


def main():
    """Dispatch prepare, score or aggregate. Args: CLI arguments via argv. Returns: None."""
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("prepare", "score", "aggregate"):
        cmd = commands.add_parser(name)
        cmd.add_argument("--out", required=True, type=Path)
        if name == "score":
            cmd.add_argument("--plan", required=True, type=Path)
            cmd.add_argument("--index", required=True, type=int, choices=range(1, 16))
    args = parser.parse_args()
    if args.command == "prepare":
        prepare(args.out)
    elif args.command == "score":
        score(args.plan, args.index, args.out)
    else:
        aggregate(args.out)


if __name__ == "__main__":
    main()
