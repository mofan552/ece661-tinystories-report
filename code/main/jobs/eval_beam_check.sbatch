#!/usr/bin/env bash
#SBATCH --job-name=ts_eval_beam_check
#SBATCH --partition=compsci-gpu
#SBATCH --gres=gpu:a5000:1
#SBATCH --cpus-per-task=8
#SBATCH --mem=64G
#SBATCH --time=04:00:00
#SBATCH --output=/cluster/storage/userid/ece661_tinystories/slurm/%x-%j.log
set -euo pipefail
[[ $# == 2 ]] || { echo 'usage: eval_beam_check.sbatch greedy_root out' >&2; exit 2; }
: "${TS_GIT_SHA:?job launcher must supply the rsynced committed SHA}"
export TS_ROOT="${TS_ROOT:-/cluster/storage/userid/ece661_tinystories}"
code_dir="${TS_CODE_DIR:-$TS_ROOT/code}"
export PYTHONPATH="$code_dir/code/main:$code_dir"
export UV_CACHE_DIR=/cluster/storage/userid/envs/uv-cache
export UV_PYTHON_INSTALL_DIR=/cluster/storage/userid/envs/uv-python
export TMPDIR
TMPDIR=$(mktemp -d "/tmp/ts_eval_beam.${SLURM_JOB_ID:-local}.XXXXXX")
trap 'rm -rf "$TMPDIR"' EXIT
export HF_HOME=/cluster/storage/userid/hf
export HUGGINGFACE_HUB_CACHE="$HF_HOME"
export TRANSFORMERS_CACHE="$HF_HOME"
export HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1
export OMP_NUM_THREADS="${SLURM_CPUS_PER_TASK:-8}"
cd "$code_dir"
"$TS_ROOT/venv/bin/python" -m tools.paper_figs.p013_beam_check --greedy-root "$1" --out "$2" --apply
