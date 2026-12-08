#!/usr/bin/env bash
#SBATCH --job-name=ts_aggregate_decode_ext
#SBATCH --partition=compsci-gpu
#SBATCH --cpus-per-task=2
#SBATCH --mem=8G
#SBATCH --time=01:00:00
#SBATCH --output=/cluster/storage/userid/ece661_tinystories/slurm/%x-%j.log
set -euo pipefail
[[ $# == 1 && -n "$1" ]] || { echo "Expected RUN_ROOT" >&2; exit 2; }
case "$1" in
    /*) run_root=$1 ;;
    *)  run_root=$PWD/$1 ;;
esac
: "${TS_GIT_SHA:?supply the rsynced committed SHA}"
: "${TS_CODE_DIR:?supply the committed code snapshot directory}"
export TS_ROOT="${TS_ROOT:-/cluster/storage/userid/ece661_tinystories}"
export PYTHONPATH="$TS_CODE_DIR/code/main:$TS_CODE_DIR"
export HF_HOME=/cluster/storage/userid/hf
export HUGGINGFACE_HUB_CACHE="$HF_HOME" TRANSFORMERS_CACHE="$HF_HOME"
export HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1
export UV_CACHE_DIR=/cluster/storage/userid/envs/uv-cache
export UV_PYTHON_INSTALL_DIR=/cluster/storage/userid/envs/uv-python
export OMP_NUM_THREADS="${SLURM_CPUS_PER_TASK:-1}"
export TMPDIR
TMPDIR=$(mktemp -d "/tmp/ts_decode.${SLURM_JOB_ID:-local}.XXXXXX")
trap 'rm -rf "$TMPDIR"' EXIT
cd "$TS_CODE_DIR"

python="$TS_ROOT/venv/bin/python"
module=tools.paper_figs.p013_decode_sweep
score_dir="$run_root/score_ext"
if [[ ! -f "$score_dir/manifest.json" ]]; then
    "$python" -m "$module" score-ext --plan "$run_root/plan/plan.json" \
        --sweep "$run_root" --out "$score_dir" --apply
fi
