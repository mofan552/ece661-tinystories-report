#!/usr/bin/env bash
#SBATCH --job-name=ts_gpt2xl_sampling
#SBATCH --partition=compsci-gpu
#SBATCH --gres=gpu:a5000:1
#SBATCH --array=1-3%3
#SBATCH --cpus-per-task=4
#SBATCH --mem=48G
#SBATCH --time=12:00:00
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
TMPDIR=$(mktemp -d "/tmp/ts_gpt2xl_sampling.${SLURM_JOB_ID:-local}.XXXXXX")
trap 'rm -rf "$TMPDIR"' EXIT
export HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1
python="$TS_ROOT/venv/bin/python"
case "${SLURM_ARRAY_TASK_ID:?expected one-based task index}" in
    1) stage=(score --prompt-set pdf) ;;
    2) stage=(score --prompt-set ascii) ;;
    3) python="${TS_2023_ENV:-/cluster/storage/userid/envs/ts2023}/bin/python"
       stage=(pipeline-check) ;;
    *) echo "Unknown array task: $SLURM_ARRAY_TASK_ID" >&2; exit 2 ;;
esac
"$python" -m tools.paper_figs.p013_gpt2xl_sampling "${stage[@]}" --out "$1"
