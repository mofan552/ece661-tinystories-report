#!/usr/bin/env bash
# Preview matrix rows by default. Apply submits two independently gated arrays.
set -euo pipefail
: "${TS_GIT_SHA:?supply the rsynced committed SHA}"
: "${TS_CODE_DIR:?supply the committed code snapshot directory}"
[[ $# -ge 1 && $# -le 2 && -n "$1" && "$1" != --* ]] &&
    [[ $# == 1 || "$2" == --apply || "$2" == --preflight-only ]] || { echo "Usage: $0 RUN_ROOT [--apply|--preflight-only]" >&2; exit 2; }
case "$1" in
    /*) run_root=$1 ;;
    *)  run_root=$PWD/$1 ;;
esac
TS_CODE_DIR=$(cd "$TS_CODE_DIR" && pwd -P)
export TS_CODE_DIR TS_GIT_SHA
jobs="$TS_CODE_DIR/code/main/jobs"
current=''
y2023=''
index=0
while IFS= read -r row || [[ -n "$row" ]]; do
    index=$((index + 1))
    read -r stack model beams dtypes bos no_repeat prompt_sets extra <<< "$row"
    [[ -n "$prompt_sets" && -z "$extra" ]] || { echo "Invalid row $index" >&2; exit 2; }
    case "$stack" in
        current) current="${current:+$current,}$index" ;;
        y2023)   y2023="${y2023:+$y2023,}$index" ;;
        *)       echo "Unknown stack in row $index" >&2; exit 2 ;;
    esac
    printf '%2d %s\n' "$index" "$row"
done < "$jobs/matrix_p013_decode_sweep.txt"
[[ "$index" == 24 && -n "$current" && -n "$y2023" ]] || { echo "Incomplete matrix" >&2; exit 2; }
[[ $# == 2 ]] || exit 0

project_root=/cluster/storage/userid/ece661_tinystories
export TS_ROOT="${TS_ROOT:-$project_root}"

require_file() {
    [[ -f "$1" && -r "$1" ]] || { echo "Missing or unreadable: $1" >&2; exit 1; }
}

preflight() {
    local key arm prompts
    [[ -f "$TS_ROOT/venv/bin/python" && -x "$TS_ROOT/venv/bin/python" ]] || { echo "Missing executable: $TS_ROOT/venv/bin/python" >&2; exit 1; }
    [[ ! -L "$run_root" ]] || { echo "Run root exists: $run_root" >&2; exit 1; }
    run_root=$(python3 -c 'import sys; from pathlib import Path; print(Path(sys.argv[1]).resolve())' "$run_root")
    [[ ! -e "$run_root" ]] || { echo "Run root exists: $run_root" >&2; exit 1; }
    [[ "$run_root" == "$project_root/"* ]] || { echo "Run root outside $project_root: $run_root" >&2; exit 1; }
    require_file "$TS_CODE_DIR/GIT_SHA"
    [[ "$(<"$TS_CODE_DIR/GIT_SHA")" == "$TS_GIT_SHA" ]] || { echo "GIT_SHA mismatch" >&2; exit 1; }
    local archive="$TS_CODE_DIR/key-results/p013_repro_fix/beam_check"
    require_file "$archive/beam_cells.csv"
    for key in released_1m released_3m released_8m released_28m released_33m \
               released_1layer_21m released_2layers_33m gpt2_xl; do
        for arm in beam5_h64 greedy_h64_check; do
            for prompts in ascii pdf; do
                require_file "$archive/generations/$arm/$prompts/$key.jsonl"
            done
        done
    done
    for arm in ascii_B{1,2,3}_bos_off_full; do
        require_file "$TS_ROOT/runs/eval-20261203-p013-likelihood/outputs/$arm/per_token.csv"
    done
}

preflight
echo "Preflight passed: $run_root"
[[ "$2" == --apply ]] || exit 0

# Args: label then sbatch arguments. Prints the accepted ID and sets job_id for dependencies.
submit() {
    local label=$1 response
    shift
    response=$(sbatch --parsable "$@")
    job_id=${response%%;*}
    [[ "$job_id" =~ ^[0-9]+$ ]] || { echo "Unexpected sbatch response: $response" >&2; exit 1; }
    printf '%s %s\n' "$label" "$job_id"
}

setup=''
if bash "$jobs/setup_env_2023.sbatch" --check; then
    echo 'setup skipped (verified ts2023)'
else
    submit setup "$jobs/setup_env_2023.sbatch"
    setup=$job_id
fi
submit prepare "$jobs/eval_decode_prepare.sbatch" "$run_root"
prepare=$job_id
submit current "--array=$current%24" --kill-on-invalid-dep=yes "--dependency=afterok:$prepare" \
    "$jobs/eval_decode_sweep.sbatch" "$run_root"
current_array=$job_id
submit y2023 "--array=$y2023%24" --kill-on-invalid-dep=yes "--dependency=afterok:$prepare${setup:+:$setup}" \
    "$jobs/eval_decode_sweep.sbatch" "$run_root"
old_array=$job_id
submit aggregate --kill-on-invalid-dep=yes "--dependency=afterok:$current_array:$old_array" \
    "$jobs/aggregate_decode_sweep.sbatch" "$run_root"
