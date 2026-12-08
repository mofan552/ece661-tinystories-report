#!/usr/bin/env bash
#SBATCH --job-name=ts_near_dup_exact_aggregate
#SBATCH --partition=compsci-gpu
#SBATCH --cpus-per-task=4
#SBATCH --mem=16G
#SBATCH --time=00:30:00
#SBATCH --output=/cluster/storage/userid/ece661_tinystories/slurm/%x-%j.log
set -euo pipefail
[[ $# -ge 1 && $# -le 2 && "$1" == /* && ( $# == 1 || "$2" == --resume ) ]] || { echo "Expected absolute RUN_ROOT" >&2; exit 2; }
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
TMPDIR=$(mktemp -d "/tmp/ts_near_dup_exact.${SLURM_JOB_ID:-local}.XXXXXX")
trap 'rm -rf "$TMPDIR"' EXIT
root=$1
shift
if [[ "${1:-}" == --resume ]]; then
    set -- --overwrite
fi
"$TS_ROOT/venv/bin/python" -m tools.aggregate.near_dup_exact aggregate \
    --pairs "$root/exact_pairs" --lsh-flags "$TS_ROOT/runs/eval-20261207-near-dup/aggregate/val_flags.csv" \
    --train "$TS_ROOT/data/processed/stories_train.jsonl" --out "$root/exact_aggregate" "$@"
