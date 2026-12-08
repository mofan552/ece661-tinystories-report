#!/usr/bin/env bash
#SBATCH --job-name=ts_setup_2023
#SBATCH --partition=compsci-gpu
#SBATCH --gres=gpu:a5000:1
#SBATCH --cpus-per-task=4
#SBATCH --mem=16G
#SBATCH --time=00:45:00
#SBATCH --output=/cluster/storage/userid/ece661_tinystories/slurm/%x-%j.log
set -euo pipefail

env_dir=${TS_2023_ENV:-/cluster/storage/userid/envs/ts2023}
python="$env_dir/bin/python"
freeze="$env_dir/freeze.txt"
export HF_HOME=/cluster/storage/userid/hf
export HUGGINGFACE_HUB_CACHE="$HF_HOME" TRANSFORMERS_CACHE="$HF_HOME"
export HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 DO_NOT_TRACK=1 HF_HUB_DISABLE_TELEMETRY=1
export XDG_CACHE_HOME=/cluster/storage/userid/envs/cache
export CUDA_CACHE_PATH="$XDG_CACHE_HOME/cuda" TRITON_CACHE_DIR="$XDG_CACHE_HOME/triton"

# Args: freeze receipt. Returns success for a matching install and recorded GPU smoke.
valid_env() {
    [[ -s "$1" && -x "$python" ]] || return 1
    "$python" -I - "$1" <<'PY'
import sys
from importlib.metadata import version
from pathlib import Path

if sys.version_info[:2] != (3, 10):
    sys.exit("Expected Python 3.10")

import torch

receipt = {line.replace("_", "-") if not line.startswith("#") else line
           for line in Path(sys.argv[1]).read_text().splitlines()}
pins = {"transformers": "4.29.2", "tokenizers": "0.13.3", "huggingface-hub": "0.14.1",
        "safetensors": "0.3.1", "numpy": "1.24.3", "torch": "2.0.1+cu118"}
for name, expected in pins.items():
    if version(name) != expected or f"{name}=={expected}" not in receipt:
        sys.exit(f"Expected installed and frozen {name}=={expected}")
if torch.version.cuda != "11.8":
    sys.exit("Expected CUDA 11.8 build")
if not {"# python=" + sys.version.split()[0], "# torch_cuda=11.8", "# cuda_available=True",
        "# cuda_matmul=6.0", "# worker_smoke=ok"}.issubset(receipt):
    sys.exit("Missing matching Python version or CUDA worker smoke receipt")
PY
}

if [[ $# == 1 && "$1" == --check ]]; then
    valid_env "$freeze"
    exit
fi
[[ $# == 0 ]] || { echo "Usage: setup_env_2023.sbatch [--check]" >&2; exit 2; }
: "${TS_GIT_SHA:?supply the rsynced committed SHA}"
: "${TS_CODE_DIR:?supply the committed code snapshot directory}"
export UV_CACHE_DIR=/cluster/storage/userid/envs/uv-cache
export UV_PYTHON_INSTALL_DIR=/cluster/storage/userid/envs/uv-python
export TMPDIR
TMPDIR=$(mktemp -d "/tmp/ts_setup_2023.${SLURM_JOB_ID:-local}.XXXXXX")
receipt_tmp=''
trap 'rm -rf "$TMPDIR"; if [[ -n "$receipt_tmp" ]]; then rm -f "$receipt_tmp"; fi' EXIT

mkdir -p "$(dirname "$env_dir")" "$UV_CACHE_DIR" "$UV_PYTHON_INSTALL_DIR"
exec 9>"${env_dir}.setup.lock"
flock -x 9
if valid_env "$freeze"; then
    echo "Existing Python 3.10 / CUDA 11.8 environment verified: $env_dir"
    exit 0
fi

uv="$HOME/.local/bin/uv"
if [[ ! -x "$python" ]]; then
    "$uv" venv --python 3.10 "$env_dir"
elif ! "$python" -I -c 'import sys; sys.exit(sys.version_info[:2] != (3, 10))'; then
    [[ -f "$env_dir/pyvenv.cfg" ]] || { echo "Expected a virtualenv at $env_dir" >&2; exit 1; }
    "$uv" venv --clear --python 3.10 "$env_dir"
fi
"$uv" pip install --python "$python" torch==2.0.1 --index-url https://download.pytorch.org/whl/cu118 \
    --reinstall-package torch
"$uv" pip install --python "$python" transformers==4.29.2 tokenizers==0.13.3 huggingface_hub==0.14.1 safetensors==0.3.1 numpy==1.24.3
receipt_tmp=$(mktemp "$env_dir/.freeze.XXXXXX")
"$uv" pip freeze --python "$python" > "$receipt_tmp"
"$python" -I - >> "$receipt_tmp" <<'PY'
import hashlib
import json
import os
import sys
from pathlib import Path

import torch
from transformers import AutoModelForCausalLM, GPT2Config, GPTNeoConfig

print("# python=" + sys.version.split()[0])
print("# torch_cuda=" + str(torch.version.cuda))
available = torch.cuda.is_available()
print(f"# cuda_available={available}")
if not available:
    sys.exit("CUDA device unavailable")
left = torch.tensor([[2.0]], device="cuda")
right = torch.tensor([[3.0]], device="cuda")
result = (left @ right).item()
print(f"# cuda_matmul={result}")
if result != 6.0:
    sys.exit("Unexpected CUDA matmul result")

root = Path(os.environ["TMPDIR"])
common = dict(vocab_size=64, eos_token_id=63, pad_token_id=63, bos_token_id=63)
configs = {
    "neo": GPTNeoConfig(**common, num_layers=2, hidden_size=16, num_heads=2,
                        attention_types=[[["global", "local"], 1]], max_position_embeddings=128),
    "gpt2": GPT2Config(**common, n_layer=2, n_embd=16, n_head=2, n_positions=128),
}
torch.manual_seed(661)
ids = torch.tensor([[1, 2]], device="cuda")
kwargs = dict(input_ids=ids, attention_mask=torch.ones_like(ids), do_sample=False, num_beams=3,
              num_return_sequences=1, max_new_tokens=8, eos_token_id=0, pad_token_id=0,
              length_penalty=1.0, early_stopping=False, repetition_penalty=1.0, no_repeat_ngram_size=3)
for name, config in configs.items():
    model = AutoModelForCausalLM.from_config(config)
    for safe in (True, False):
        directory = root / f"{name}_{'safe' if safe else 'bin'}"
        model.save_pretrained(directory, safe_serialization=safe)
        loaded = AutoModelForCausalLM.from_pretrained(
            directory, local_files_only=True, torch_dtype=torch.float32).eval().cuda()
        loaded.generate(**kwargs)
        loaded.half().generate(**kwargs)

snapshot = root / "neo_safe"
weight = snapshot / "model.safetensors"
record = dict(snapshot_dir=str(snapshot), model_weights=[dict(file=weight.name,
              bytes=weight.stat().st_size, sha256=hashlib.sha256(weight.read_bytes()).hexdigest())])
prefixes = {f"p{i}": [i + 1, 2] for i in range(24)}
plan = dict(commit_sha=os.environ["TS_GIT_SHA"], models={"tiny": record}, eos_token_id=63,
            prompts={"ascii": {"bos_off": prefixes}})
(root / "plan.json").write_text(json.dumps(plan))
PY
"$python" -I "$TS_CODE_DIR/tools/paper_figs/p013_sweep_worker.py" \
    --plan "$TMPDIR/plan.json" --out "$TMPDIR/sweep" --stack y2023 --model tiny \
    --beams 1,3 --dtypes fp32,fp16 --bos off --no-repeat 3 --prompt-sets ascii
echo '# worker_smoke=ok' >> "$receipt_tmp"
valid_env "$receipt_tmp"
mv -f "$receipt_tmp" "$freeze"
receipt_tmp=''
echo "Verified and recorded: $freeze"
