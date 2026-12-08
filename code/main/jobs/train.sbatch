#!/usr/bin/env bash
#SBATCH --job-name=ts_train
#SBATCH --partition=compsci-gpu
#SBATCH --gres=gpu:a5000:1
#SBATCH --cpus-per-task=8
#SBATCH --mem=64G
#SBATCH --time=12:00:00
#SBATCH --signal=B:USR1@300
#SBATCH --requeue
#SBATCH --output=/cluster/storage/userid/ece661_tinystories/slurm/%x-%j.log
set -euo pipefail

export TS_ROOT="${TS_ROOT:-/cluster/storage/userid/ece661_tinystories}"
export UV_CACHE_DIR=/cluster/storage/userid/envs/uv-cache
export UV_PYTHON_INSTALL_DIR=/cluster/storage/userid/envs/uv-python
export HF_HOME=/cluster/storage/userid/hf
export HUGGINGFACE_HUB_CACHE="$HF_HOME"
export TRANSFORMERS_CACHE="$HF_HOME"
export TMPDIR
TMPDIR=$(mktemp -d "/tmp/ts_train.${SLURM_JOB_ID:-local}.XXXXXX")
trap 'rm -rf "$TMPDIR"' EXIT
code_dir="${TS_CODE_DIR:-$TS_ROOT/code}"
export PYTHONPATH="$code_dir/code/main"
export OMP_NUM_THREADS="${SLURM_CPUS_PER_TASK:-8}"
: "${TS_GIT_SHA:?job launcher must supply the rsynced committed SHA}"
config="${1:?usage: train.sbatch config run_id}"
run_id="${2:?usage: train.sbatch config run_id}"
[[ "$run_id" =~ ^[a-zA-Z0-9][a-zA-Z0-9_-]*$ ]] || exit 2
if [[ "$config" != /* ]]; then config="$code_dir/$config"; fi
mkdir -p "$TS_ROOT/runs/$run_id/logs" "$TS_ROOT/checkpoint/$run_id"
exec >> "$TS_ROOT/runs/$run_id/logs/job.log" 2>&1
child_pid=""
child_status=""
forward_usr1() {
    # Retire forwarding immediately: a second signal must not interrupt wait.
    trap '' USR1
    if [[ -n "$child_pid" ]]; then
        kill -USR1 "$child_pid" 2>/dev/null || true
        set +e
        wait "$child_pid"
        child_status=$?
        child_pid=""
        trap '' USR1
        set -e
    fi
}
trap forward_usr1 USR1
"$TS_ROOT/venv/bin/python" -m tinystories.train --config "$config" \
    --run-id "$run_id" --git-sha "$TS_GIT_SHA" --resume "${@:3}" &
child_pid=$!
set +e
wait "$child_pid"
status=$?
child_pid=""
# Ignore late notifications after reaping; restoring the default would kill bash.
trap '' USR1
set -e
if [[ -n "$child_status" ]]; then status="$child_status"; fi
if [[ "$status" -eq 99 ]]; then
    scontrol requeue "${SLURM_JOB_ID:?submit through sbatch}"
    exit 0
fi
exit "$status"
