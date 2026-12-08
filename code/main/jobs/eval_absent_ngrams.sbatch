#!/usr/bin/env bash
#SBATCH --job-name=ts_absent_ngrams
#SBATCH --partition=compsci-gpu
#SBATCH --cpus-per-task=2
#SBATCH --mem=16G
#SBATCH --time=02:00:00
#SBATCH --output=/cluster/storage/userid/ece661_tinystories/slurm/%x-%j.log
set -euo pipefail
export TS_ROOT="${TS_ROOT:-/cluster/storage/userid/ece661_tinystories}"
code_dir="${TS_CODE_DIR:-$TS_ROOT/code}"
export PYTHONPATH="$code_dir/code/main"
export UV_CACHE_DIR=/cluster/storage/userid/envs/uv-cache
export UV_PYTHON_INSTALL_DIR=/cluster/storage/userid/envs/uv-python
export TMPDIR
TMPDIR=$(mktemp -d "/tmp/ts_absent.${SLURM_JOB_ID:-local}.XXXXXX")
trap 'rm -rf "$TMPDIR"' EXIT
export HF_HOME=/cluster/storage/userid/hf
export HUGGINGFACE_HUB_CACHE="$HF_HOME"
export TRANSFORMERS_CACHE="$HF_HOME"
export OMP_NUM_THREADS="${SLURM_CPUS_PER_TASK:-2}"
: "${TS_GIT_SHA:?job launcher must supply the rsynced committed SHA}"
run_id="${1:?usage: eval_absent_ngrams.sbatch RUN_ID MODEL_LIST [--overlap-root PATH]}"
model_list="${2:?usage: eval_absent_ngrams.sbatch RUN_ID MODEL_LIST [--overlap-root PATH]}"
shift 2
cd "$code_dir"
"$TS_ROOT/venv/bin/python" -m tinystories.eval.absent_ngrams \
    --run-id "$run_id" --models-file "$model_list" "$@" --apply
