#!/usr/bin/env bash
#SBATCH --job-name=ts_setup
#SBATCH --partition=compsci-gpu
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=4
#SBATCH --mem=16G
#SBATCH --time=00:30:00
#SBATCH --output=/cluster/storage/userid/ece661_tinystories/slurm/%x-%j.log
set -euo pipefail

export TS_ROOT="${TS_ROOT:-/cluster/storage/userid/ece661_tinystories}"
export UV_CACHE_DIR=/cluster/storage/userid/envs/uv-cache
export UV_PYTHON_INSTALL_DIR=/cluster/storage/userid/envs/uv-python
export HF_HOME=/cluster/storage/userid/hf
export HUGGINGFACE_HUB_CACHE="$HF_HOME"
export TRANSFORMERS_CACHE="$HF_HOME"
export TMPDIR
TMPDIR=$(mktemp -d "/tmp/ts_setup.${SLURM_JOB_ID:-local}.XXXXXX")
trap 'rm -rf "$TMPDIR"' EXIT
code_dir="${TS_CODE_DIR:-$TS_ROOT/code}"
export PYTHONPATH="$code_dir/code/main"
: "${TS_GIT_SHA:?job launcher must supply the rsynced committed SHA}"
run_id="setup-$(date +%Y%m%d)-${SLURM_JOB_ID:?submit through sbatch}"
mkdir -p "$TS_ROOT/runs/$run_id/logs" "$UV_CACHE_DIR" "$UV_PYTHON_INSTALL_DIR"
exec >> "$TS_ROOT/runs/$run_id/logs/job.log" 2>&1
uv_bin="$HOME/.local/bin/uv"
if [[ ! -x "$TS_ROOT/venv/bin/python" ]]; then
    "$uv_bin" venv --python 3.12 "$TS_ROOT/venv"
fi
record_status() {
    "$TS_ROOT/venv/bin/python" -m tinystories.run_record --run-id "$run_id" \
        --git-sha "$TS_GIT_SHA" --status "$1" "${@:2}"
}
finish_job() {
    status=$?
    if [[ "$status" -eq 0 ]]; then record_status done;
    else record_status failed --error "setup exited $status"; fi
    rm -rf "$TMPDIR"
    exit "$status"
}
record_status running
trap finish_job EXIT
"$uv_bin" pip install --python "$TS_ROOT/venv/bin/python" \
    -r "$code_dir/code/main/requirements.txt" --torch-backend cu128
"$TS_ROOT/venv/bin/python" - <<'PY'
import importlib.metadata as metadata
for package in ("torch", "transformers", "huggingface_hub", "numpy", "pyyaml"):
    print(f"{package}=={metadata.version(package)}")
import torch
print("CUDA", torch.version.cuda, "available", torch.cuda.is_available())
PY
nvidia-smi
