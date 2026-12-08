#!/usr/bin/env bash
#SBATCH --job-name=ts_aggregate
#SBATCH --partition=compsci-gpu
#SBATCH --cpus-per-task=2
#SBATCH --mem=8G
#SBATCH --time=01:00:00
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
TMPDIR=$(mktemp -d "/tmp/ts_aggregate.${SLURM_JOB_ID:-local}.XXXXXX")
trap 'rm -rf "$TMPDIR"' EXIT
export MPLCONFIGDIR="$TMPDIR/matplotlib"
export PYTHONPATH="$TS_CODE_DIR/code/main"
cd "$TS_CODE_DIR"

reject_managed_options() {
    local first="$1" second="$2" arg option
    shift 2
    for arg in "$@"; do
        option=${arg%%=*}
        # argparse accepts both --name=value and unambiguous long-option prefixes.
        if [[ "$option" == --?* && ( "$first" == "$option"* || "$second" == "$option"* ) ]]; then
            printf 'Scheduler supplies this option: %s\n' "$option" >&2
            exit 2
        fi
    done
}

if [[ "${1:-}" == p013-compare ]]; then
    shift
    reject_managed_options --old-commit --new-commit "$@"
    exec "$TS_ROOT/venv/bin/python" tools/paper_figs/compare_runs.py --apply \
        --old-commit 61c20434c2f6a13267eb866506b7b3a14ed4f7c4 --new-commit "$TS_GIT_SHA" "$@"
fi
if [[ "${1:-}" == p013-census ]]; then
    shift
    exec "$TS_ROOT/venv/bin/python" tools/paper_figs/p013_census.py --apply "$@"
fi
if [[ "${1:-}" == p013 ]]; then
    shift
    reject_managed_options --processed-dir --e3-manifests "$@"
    exec "$TS_ROOT/venv/bin/python" tools/aggregate/p013.py --apply \
        --processed-dir "$TS_ROOT/data/processed" --e3-manifests "$TS_INPUT_ROOT/runs/eval-20261109-token-loss/outputs" "$@"
fi
if [[ "${1:-}" == retention ]]; then
    shift
    exec "$TS_ROOT/venv/bin/python" tools/aggregate/retention.py --apply "$@"
fi
if [[ "${1:-}" == backbone ]]; then
    shift
    exec "$TS_ROOT/venv/bin/python" tools/aggregate/backbone.py --apply "$@"
fi
if [[ "${1:-}" == backbone-cohort ]]; then
    shift
    exec "$TS_ROOT/venv/bin/python" tools/aggregate/backbone_cohort.py --apply "$@"
fi
"$TS_ROOT/venv/bin/python" tools/aggregate/aggregate.py build \
    --inputs "${TS_AGGREGATE_INPUTS:-references/eval/aggregate_inputs_v1.yaml}" \
    --out "${TS_AGGREGATE_OUT:-$TS_ROOT/key-results/aggregate/$TS_GIT_SHA}" --apply
