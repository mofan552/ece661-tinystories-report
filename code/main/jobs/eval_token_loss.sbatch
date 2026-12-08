#!/usr/bin/env bash
#SBATCH --job-name=ts_eval_token_loss
#SBATCH --partition=compsci-gpu
#SBATCH --gres=gpu:a5000:1
#SBATCH --cpus-per-task=8
#SBATCH --mem=64G
#SBATCH --time=12:00:00
#SBATCH --output=/cluster/storage/userid/ece661_tinystories/slurm/%x-%j.log
set -euo pipefail
: "${TS_GIT_SHA:?job launcher must supply the rsynced committed SHA}"
model_key="${1:?usage: eval_token_loss.sbatch model_key_or_all --run-id run_id (or TS_RUN_ID)}"
shift
run_id="${TS_RUN_ID:-}"
arguments=()
while (($#)); do
  case "$1" in
    --run-id)
      run_id="${2:?--run-id requires a value}"
      shift 2
      ;;
    --run-id=*) run_id="${1#--run-id=}"; shift ;;
    *) arguments+=("$1"); shift ;;
  esac
done
: "${run_id:?supply --run-id or TS_RUN_ID; reuse it on requeue}"
export TS_ROOT="${TS_ROOT:-/cluster/storage/userid/ece661_tinystories}"
code_dir="${TS_CODE_DIR:-$TS_ROOT/code}"
export PYTHONPATH="$code_dir/code/main"
export UV_CACHE_DIR=/cluster/storage/userid/envs/uv-cache
export UV_PYTHON_INSTALL_DIR=/cluster/storage/userid/envs/uv-python
export TMPDIR
TMPDIR=$(mktemp -d "/tmp/ts_e3.${SLURM_JOB_ID:-local}.XXXXXX")
trap 'rm -rf "$TMPDIR"' EXIT
export HF_HOME=/cluster/storage/userid/hf
export HUGGINGFACE_HUB_CACHE="$HF_HOME"
export TRANSFORMERS_CACHE="$HF_HOME"
export OMP_NUM_THREADS="${SLURM_CPUS_PER_TASK:-8}"
cd "$code_dir"
"$TS_ROOT/venv/bin/python" -m tinystories.eval.token_loss "$model_key" \
  "${arguments[@]}" --run-id "$run_id" --apply
