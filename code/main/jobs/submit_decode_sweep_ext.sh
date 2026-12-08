#!/usr/bin/env bash
# Preview by default. --smoke selects the standalone dual-stack CUDA job.
set -euo pipefail
: "${TS_GIT_SHA:?supply the rsynced committed SHA}"
: "${TS_CODE_DIR:?supply the committed code snapshot directory}"
usage() { echo "Usage: $0 RUN_ROOT [--smoke] [--apply|--preflight-only]" >&2; exit 2; }
[[ $# -ge 1 && -n "$1" && "$1" != --* ]] || usage
case "$1" in
    /*) run_root=$1 ;;
    *)  run_root=$PWD/$1 ;;
esac
shift
mode=preview
smoke=false
for option in "$@"; do
    case "$option" in
        --apply|--preflight-only) [[ "$mode" == preview ]] || usage; mode=$option ;;
        --smoke) [[ "$smoke" == false ]] || usage; smoke=true ;;
        *) usage ;;
    esac
done
TS_CODE_DIR=$(cd "$TS_CODE_DIR" && pwd -P)
export TS_CODE_DIR TS_GIT_SHA
jobs="$TS_CODE_DIR/code/main/jobs"
models=(released_1m released_3m released_8m released_28m released_33m released_1layer_21m released_2layers_33m gpt2_xl)
preview_matrix() {
    local index=0 seen row stack model extra
    seen=' '
    while IFS= read -r row || [[ -n "$row" ]]; do
        index=$((index + 1))
        read -r stack model extra <<< "$row"
        if [[ -n "$extra" || ! "$stack" =~ ^(current|y2023)$ || " ${models[*]} " != *" $model "* ||
              "$seen" == *" $stack/$model "* ]]; then
            echo "Invalid or duplicate matrix row $index: $row" >&2
            exit 2
        fi
        seen+="$stack/$model "
        printf '%2d %s\n' "$index" "$row"
    done < "$jobs/matrix_p013_decode_sweep_ext.txt"
    [[ "$index" == 16 ]] || { echo "Incomplete matrix" >&2; exit 2; }
}

if "$smoke"; then
    if [[ "$mode" == preview ]]; then
        printf 'sbatch --parsable %q\n' "$jobs/smoke_decode_sweep_ext.sbatch"
        exit 0
    fi
else
    preview_matrix
fi
[[ "$mode" != preview ]] || exit 0

project_root=/cluster/storage/userid/ece661_tinystories
export TS_ROOT="${TS_ROOT:-$project_root}"

require_file() {
    [[ -f "$1" && -r "$1" ]] || { echo "Missing or unreadable: $1" >&2; exit 1; }
}

preflight() {
    local key arm prompts
    [[ -f "$TS_ROOT/venv/bin/python" && -x "$TS_ROOT/venv/bin/python" ]] || { echo "Missing executable: $TS_ROOT/venv/bin/python" >&2; exit 1; }
    require_file "$TS_CODE_DIR/GIT_SHA"
    [[ "$(<"$TS_CODE_DIR/GIT_SHA")" == "$TS_GIT_SHA" ]] || { echo "GIT_SHA mismatch" >&2; exit 1; }
    if "$smoke"; then
        bash "$jobs/setup_env_2023.sbatch" --check
        return
    fi
    [[ ! -L "$run_root" ]] || { echo "Run root exists: $run_root" >&2; exit 1; }
    run_root=$(python3 -c 'import sys; from pathlib import Path; print(Path(sys.argv[1]).resolve())' "$run_root")
    [[ ! -e "$run_root" ]] || { echo "Run root exists: $run_root" >&2; exit 1; }
    [[ "$run_root" == "$project_root/"* ]] || { echo "Run root outside $project_root: $run_root" >&2; exit 1; }
    local archive="$TS_CODE_DIR/key-results/p013_repro_fix/beam_check"
    require_file "$archive/beam_cells.csv"
    require_file "$TS_CODE_DIR/key-results/p013_repro_fix/top10k_vocabulary.json"
    require_file "$TS_CODE_DIR/key-results/p013_repro_fix/decode_sweep/score/sweep_cells.csv"
    for key in "${models[@]}"; do
        for arm in beam5_h64 greedy_h64_check beam5_long; do
            for prompts in ascii pdf; do
                require_file "$archive/generations/$arm/$prompts/$key.jsonl"
            done
        done
    done
    for arm in {as_printed,ascii}_B{1,2,3}_bos_off_{full,top10k}; do
        require_file "$TS_ROOT/runs/eval-20261203-p013-likelihood/outputs/$arm/per_token.csv"
    done
    bash "$jobs/setup_env_2023.sbatch" --check
}

preflight
echo "Preflight passed: $run_root"
[[ "$mode" == --apply ]] || exit 0

# Args: label then sbatch arguments. Prints the accepted ID and sets job_id for dependencies.
submit() {
    local label=$1 response
    shift
    response=$(sbatch --parsable "$@")
    job_id=${response%%;*}
    [[ "$job_id" =~ ^[0-9]+$ ]] || { echo "Unexpected sbatch response: $response" >&2; exit 1; }
    printf '%s %s\n' "$label" "$job_id"
}

if "$smoke"; then
    submit smoke "$jobs/smoke_decode_sweep_ext.sbatch"
    exit 0
fi
submit rank "$jobs/rank_bound_ext.sbatch" "$run_root"
submit prepare "$jobs/eval_decode_prepare_ext.sbatch" "$run_root"
submit generation --kill-on-invalid-dep=yes "--dependency=afterok:$job_id" \
    "$jobs/eval_decode_sweep_ext.sbatch" "$run_root"
submit aggregate --kill-on-invalid-dep=yes "--dependency=afterok:$job_id" \
    "$jobs/aggregate_decode_sweep_ext.sbatch" "$run_root"
