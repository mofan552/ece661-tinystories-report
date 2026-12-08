#!/usr/bin/env bash
#SBATCH --job-name=ts_decode_sweep
#SBATCH --partition=compsci-gpu
#SBATCH --gres=gpu:a5000:1
#SBATCH --cpus-per-task=8
#SBATCH --mem=32G
#SBATCH --time=04:00:00
#SBATCH --array=1-24%24
#SBATCH --output=/cluster/storage/userid/ece661_tinystories/slurm/%x-%A_%a.log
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

index=${SLURM_ARRAY_TASK_ID:?expected one-based matrix index}
[[ "$index" =~ ^[1-9][0-9]*$ ]] || { echo "Invalid matrix index: $index" >&2; exit 2; }
row=$(sed -n "${index}p" code/main/jobs/matrix_p013_decode_sweep.txt)
read -r stack model beams dtypes bos no_repeat prompt_sets extra <<< "$row"
[[ -n "$prompt_sets" && -z "$extra" ]] || { echo "Invalid matrix row $index" >&2; exit 2; }
case "$stack" in
    current) python="$TS_ROOT/venv/bin/python" ;;
    y2023)   python="${TS_2023_ENV:-/cluster/storage/userid/envs/ts2023}/bin/python" ;;
    *)       echo "Unknown stack: $stack" >&2; exit 2 ;;
esac
"$python" tools/paper_figs/p013_sweep_worker.py --plan "$run_root/plan/plan.json" \
    --stack "$stack" --model "$model" --beams "$beams" --dtypes "$dtypes" \
    --bos "$bos" --no-repeat "$no_repeat" --prompt-sets "$prompt_sets" --out "$run_root"
