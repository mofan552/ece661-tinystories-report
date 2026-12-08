#!/usr/bin/env bash
#SBATCH --job-name=ts_prepare
#SBATCH --partition=compsci-gpu
#SBATCH --cpus-per-task=16
#SBATCH --mem=64G
#SBATCH --time=04:00:00
#SBATCH --output=/cluster/storage/userid/ece661_tinystories/slurm/%x-%j.log
set -euo pipefail

export TS_ROOT="${TS_ROOT:-/cluster/storage/userid/ece661_tinystories}"
export UV_CACHE_DIR=/cluster/storage/userid/envs/uv-cache
export UV_PYTHON_INSTALL_DIR=/cluster/storage/userid/envs/uv-python
export HF_HOME=/cluster/storage/userid/hf
export HUGGINGFACE_HUB_CACHE="$HF_HOME"
export TRANSFORMERS_CACHE="$HF_HOME"
export TOKENIZERS_PARALLELISM=false
export OMP_NUM_THREADS=1
export TMPDIR
TMPDIR=$(mktemp -d "/tmp/ts_prepare.${SLURM_JOB_ID:-local}.XXXXXX")
trap 'rm -rf "$TMPDIR"' EXIT
code_dir="${TS_CODE_DIR:-$TS_ROOT/code}"
export PYTHONPATH="$code_dir/code/main"
: "${TS_GIT_SHA:?job launcher must supply the rsynced committed SHA}"
run_id="prepare-$(date +%Y%m%d)-${SLURM_JOB_ID:?submit through sbatch}"
mkdir -p "$TS_ROOT/runs/$run_id/logs"
exec >> "$TS_ROOT/runs/$run_id/logs/job.log" 2>&1
record_status() {
    "$TS_ROOT/venv/bin/python" -m tinystories.run_record --run-id "$run_id" \
        --git-sha "$TS_GIT_SHA" --status "$1" "${@:2}"
}
finish_job() {
    status=$?
    if [[ "$status" -eq 0 ]]; then record_status done;
    else record_status failed --error "prepare exited $status"; fi
    rm -rf "$TMPDIR"
    exit "$status"
}
record_status running
trap finish_job EXIT
"$TS_ROOT/venv/bin/python" -m tinystories.data_prep \
    --config "$code_dir/code/main/configs/data.yaml" --step prepare \
    --git-sha "$TS_GIT_SHA" --workers "${SLURM_CPUS_PER_TASK:-16}" --apply "$@"
