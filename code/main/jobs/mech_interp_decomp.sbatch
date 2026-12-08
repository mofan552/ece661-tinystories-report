#!/usr/bin/env bash
#SBATCH --job-name=ts_mech_interp_decomp
#SBATCH --partition=compsci-gpu
#SBATCH --array=1-10%10
#SBATCH --gres=gpu:a5000:1
#SBATCH --cpus-per-task=8
#SBATCH --mem=64G
#SBATCH --time=02:00:00
#SBATCH --output=/cluster/storage/userid/ece661_tinystories/slurm/%x-%A_%a.log
set -euo pipefail
[[ $# == 1 && "$1" == /* ]] || { echo "Expected absolute RUN_ROOT" >&2; exit 2; }
: "${TS_GIT_SHA:?supply the rsynced committed SHA}"
: "${TS_CODE_DIR:?supply the committed code snapshot directory}"
export TS_ROOT="${TS_ROOT:-/cluster/storage/userid/ece661_tinystories}"
export TS_CODE_DIR TS_GIT_SHA
cd "$TS_CODE_DIR"
[[ "$(<GIT_SHA)" == "$TS_GIT_SHA" ]] || { echo "GIT_SHA mismatch" >&2; exit 1; }
export PYTHONPATH="$TS_CODE_DIR/code/main:$TS_CODE_DIR"
export HF_HOME=/cluster/storage/userid/hf
export HF_HUB_CACHE="$HF_HOME" HUGGINGFACE_HUB_CACHE="$HF_HOME" TRANSFORMERS_CACHE="$HF_HOME"
export UV_CACHE_DIR=/cluster/storage/userid/envs/uv-cache
export UV_PYTHON_INSTALL_DIR=/cluster/storage/userid/envs/uv-python
export OMP_NUM_THREADS="${SLURM_CPUS_PER_TASK:-4}"
export TMPDIR
TMPDIR=$(mktemp -d "/tmp/ts_mech_interp.${SLURM_JOB_ID:-local}.XXXXXX")
trap 'rm -rf "$TMPDIR"' EXIT
export HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1
index=${SLURM_ARRAY_TASK_ID:?}
[[ "$index" =~ ^([1-9]|10)$ ]] || { echo "Invalid array index: $index" >&2; exit 2; }
condition=topk
if (( index > 5 )); then condition=rand; fi
run="exp-20261110-ref-${condition}-s$((661 + (index - 1) % 5))"
"$TS_ROOT/venv/bin/python" -m tools.mech_interp.group_decomposition score --run "$run" --out "$1/decomposition/$run"
