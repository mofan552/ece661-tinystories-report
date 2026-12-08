#!/usr/bin/env bash
#SBATCH --job-name=ts_overlap_metrics
#SBATCH --partition=compsci-gpu
#SBATCH --cpus-per-task=32
#SBATCH --mem=128G
#SBATCH --time=12:00:00
#SBATCH --output=/cluster/storage/userid/ece661_tinystories/slurm/%x-%j.log
set -euo pipefail
export TS_ROOT="${TS_ROOT:-/cluster/storage/userid/ece661_tinystories}"
code_dir="${TS_CODE_DIR:-$TS_ROOT/code}"
export PYTHONPATH="$code_dir/code/main"
export UV_CACHE_DIR=/cluster/storage/userid/envs/uv-cache
export UV_PYTHON_INSTALL_DIR=/cluster/storage/userid/envs/uv-python
export TMPDIR
TMPDIR=$(mktemp -d "/tmp/ts_overlap.${SLURM_JOB_ID:-local}.XXXXXX")
trap 'rm -rf "$TMPDIR"' EXIT
export HF_HOME=/cluster/storage/userid/hf
export HUGGINGFACE_HUB_CACHE="$HF_HOME"
export TRANSFORMERS_CACHE="$HF_HOME"
export OMP_NUM_THREADS="${SLURM_CPUS_PER_TASK:-32}"
: "${TS_GIT_SHA:?job launcher must supply the rsynced committed SHA}"
cd "$code_dir"
if [[ "${1:-}" == benchmark ]]; then
    shift
    "$TS_ROOT/venv/bin/python" -m tinystories.eval.nearest_story "$@" --apply
    exit
fi
"$TS_ROOT/venv/bin/python" -m tinystories.eval.overlap_metrics "$@" --apply
