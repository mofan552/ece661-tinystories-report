#!/usr/bin/env bash
#SBATCH --job-name=ts_aggregate_decode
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
stacks=${DECODE_STACKS:-current,y2023}
case "$stacks" in
    current,y2023) score_dir="$run_root/score" ;;
    current|y2023|y2023,current) score_dir="$run_root/score_${stacks//,/_}" ;;
    *) echo "Invalid DECODE_STACKS: $stacks" >&2; exit 2 ;;
esac
if [[ ! -f "$score_dir/manifest.json" ]]; then
    "$python" -m "$module" score --plan "$run_root/plan/plan.json" --stacks "$stacks" \
        --sweep "$run_root" --out "$score_dir" --apply
fi
if [[ ! -f "$run_root/rank_bound/rank_bound_summary.json" ]]; then
    "$python" -m "$module" rank-bound \
        --likelihood-root "$TS_ROOT/runs/eval-20261203-p013-likelihood/outputs" \
        --beam-cells key-results/p013_repro_fix/beam_check/beam_cells.csv \
        --out "$run_root/rank_bound" --apply
fi
