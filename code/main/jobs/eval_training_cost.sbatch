#!/usr/bin/env bash
#SBATCH --job-name=ts_training_cost
#SBATCH --partition=compsci-gpu
#SBATCH --cpus-per-task=2
#SBATCH --mem=4G
#SBATCH --time=00:15:00
#SBATCH --output=/cluster/storage/userid/ece661_tinystories/slurm/%x-%j.log
set -euo pipefail

: "${TS_CODE_DIR:?job launcher must supply the deployed committed code directory}"
: "${TS_GIT_SHA:?job launcher must supply the rsynced committed SHA}"
export TS_ROOT="${TS_ROOT:-/cluster/storage/userid/ece661_tinystories}"
export TS_INPUT_ROOT="${TS_INPUT_ROOT:-$TS_ROOT/aggregate_inputs/$TS_GIT_SHA}"
export UV_CACHE_DIR=/cluster/storage/userid/envs/uv-cache
export UV_PYTHON_INSTALL_DIR=/cluster/storage/userid/envs/uv-python
export HF_HOME=/cluster/storage/userid/hf
export HUGGINGFACE_HUB_CACHE="$HF_HOME"
export TRANSFORMERS_CACHE="$HF_HOME"
export OMP_NUM_THREADS="${SLURM_CPUS_PER_TASK:-2}"
export TMPDIR
TMPDIR=$(mktemp -d "/tmp/ts_training_cost.${SLURM_JOB_ID:-local}.XXXXXX")
trap 'rm -rf "$TMPDIR"' EXIT
export MPLCONFIGDIR="$TMPDIR/matplotlib"
export PYTHONPATH="$TS_CODE_DIR/code/main"
run_id="${1:?usage: eval_training_cost.sbatch RUN_ID [ARCHITECTURE_PARAMETERS_CSV]}"
parameters="${2:-$TS_INPUT_ROOT/key-results/p005_reproduction/architecture_parameters.csv}"
cd "$TS_CODE_DIR"
"$TS_ROOT/venv/bin/python" -m tinystories.eval.training_cost \
    --run-id "$run_id" --architecture-parameters "$parameters" --apply
