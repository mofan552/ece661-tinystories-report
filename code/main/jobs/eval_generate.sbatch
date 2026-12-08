#!/usr/bin/env bash
#SBATCH --job-name=ts_eval_generate
#SBATCH --partition=compsci-gpu
#SBATCH --gres=gpu:a5000:1
#SBATCH --cpus-per-task=8
#SBATCH --mem=64G
#SBATCH --time=12:00:00
#SBATCH --output=/cluster/storage/userid/ece661_tinystories/slurm/%x-%j.log
set -euo pipefail
export TS_ROOT="${TS_ROOT:-/cluster/storage/userid/ece661_tinystories}"
code_dir="${TS_CODE_DIR:-$TS_ROOT/code}"
export PYTHONPATH="$code_dir/code/main"
export UV_CACHE_DIR=/cluster/storage/userid/envs/uv-cache
export UV_PYTHON_INSTALL_DIR=/cluster/storage/userid/envs/uv-python
export TMPDIR
TMPDIR=$(mktemp -d "/tmp/ts_eval.${SLURM_JOB_ID:-local}.XXXXXX")
trap 'rm -rf "$TMPDIR"' EXIT
export HF_HOME=/cluster/storage/userid/hf
export HUGGINGFACE_HUB_CACHE="$HF_HOME"
export TRANSFORMERS_CACHE="$HF_HOME"
export OMP_NUM_THREADS="${SLURM_CPUS_PER_TASK:-8}"
: "${TS_GIT_SHA:?job launcher must supply the rsynced committed SHA}"
if [[ "${1:-}" == --p013-matrix ]]; then
    index="${SLURM_ARRAY_TASK_ID:?supply a one-based array index}"
    [[ "$index" =~ ^[1-9][0-9]*$ ]] || { echo 'Invalid matrix index' >&2; exit 2; }
    export TS_P013_GENERATION_MATRIX="$code_dir/code/main/jobs/matrix_p013_generate.txt"
    row=$(sed -n "${index}p" "$code_dir/code/main/jobs/matrix_p013_generate.txt")
    [[ -n "$row" ]] || { echo 'Missing matrix row' >&2; exit 2; }
    read -r -a fields <<< "$row"
    shift
    set -- "${fields[@]}" "$@" --run-id "${P013_GENERATE_RUN_ID:-eval-20261203-p013-generate}"
fi
model_key="${1:?usage: eval_generate.sbatch model_key_or_all [--sets e1,e2,c9]}"
shift
cd "$code_dir"
"$TS_ROOT/venv/bin/python" -m tinystories.eval.generate "$model_key" "$@" --apply
