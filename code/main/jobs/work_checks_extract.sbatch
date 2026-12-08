#!/usr/bin/env bash
#SBATCH --job-name=ts_work_checks_extract
#SBATCH --partition=compsci-gpu
#SBATCH --cpus-per-task=2
#SBATCH --mem=8G
#SBATCH --time=00:30:00
#SBATCH --array=0-34%35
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
export OMP_NUM_THREADS="${SLURM_CPUS_PER_TASK:-2}"
export TMPDIR
TMPDIR=$(mktemp -d "/tmp/ts_work_checks.${SLURM_JOB_ID:-local}.XXXXXX")
trap 'rm -rf "$TMPDIR"' EXIT
export HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1
matrix="$TS_CODE_DIR/code/main/jobs/matrix_work_checks.txt"
line=$(sed -n "$((SLURM_ARRAY_TASK_ID + 1))p" "$matrix")
read -r run_id cache train_dir <<< "$line"
[[ -n "$run_id" && -n "$cache" && -n "$train_dir" ]] || { echo "Invalid matrix line" >&2; exit 1; }
"$TS_ROOT/venv/bin/python" -m tools.aggregate.work_checks extract \
    --run-id "$run_id" --cache "$TS_ROOT/$cache" --train-dir "$TS_ROOT/$train_dir" \
    --out "$1/extract/$run_id.npz"
