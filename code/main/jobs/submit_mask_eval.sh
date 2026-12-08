#!/usr/bin/env bash
# Preview the dependency chain by default. Supply --apply to submit.
set -euo pipefail
usage() { echo "Usage: $0 RUN_ROOT [--apply] [--resume]" >&2; exit 2; }
[[ $# -ge 1 && $# -le 3 && "$1" == /* ]] || usage
requested_root=$1
shift
mode=preview
resume=false
for option in "$@"; do
    case "$option" in
        --apply) [[ "$mode" == preview ]] || usage; mode=--apply ;;
        --resume) [[ "$resume" == false ]] || usage; resume=true ;;
        *) usage ;;
    esac
done
gpu_type=${TS_GPU_TYPE-a5000}
case "$gpu_type" in
    a5000|a6000|rtx_pro_6000) ;;
    *) echo "Invalid TS_GPU_TYPE: $gpu_type" >&2; exit 2 ;;
esac
: "${TS_GIT_SHA:?supply the rsynced committed SHA}"
: "${TS_CODE_DIR:?supply the committed code snapshot directory}"
project_root=/cluster/storage/userid/ece661_tinystories
export TS_ROOT="${TS_ROOT:-$project_root}"
TS_CODE_DIR=$(cd "$TS_CODE_DIR" && pwd -P)
export TS_CODE_DIR TS_GIT_SHA
[[ ! -L "$requested_root" ]] || { echo "Symlink run root: $requested_root" >&2; exit 1; }
run_root=$(python3 -c 'from pathlib import Path; import sys; print(Path(sys.argv[1]).resolve())' "$requested_root")
if [[ -e "$run_root" && ( "$resume" == false || ! -d "$run_root" ) ]]; then
    echo "Run root exists: $run_root" >&2; exit 1
fi
[[ "$run_root" == "$project_root/"* ]] || { echo "Run root outside $project_root" >&2; exit 1; }
jobs="$TS_CODE_DIR/code/main/jobs"
if [[ "$mode" == --apply ]]; then
    [[ -x "$TS_ROOT/venv/bin/python" && -f "$TS_ROOT/venv/bin/python" ]] || {
        echo "Missing executable: $TS_ROOT/venv/bin/python" >&2; exit 1; }
    [[ "$(<"$TS_CODE_DIR/GIT_SHA")" == "$TS_GIT_SHA" ]] || { echo "GIT_SHA mismatch" >&2; exit 1; }
    for stage in mask mask_aggregate; do
        [[ -r "$jobs/mech_interp_${stage}.sbatch" ]] || { echo "Missing $stage job" >&2; exit 1; }
    done
    if [[ "$resume" == true ]]; then
        mkdir -p "$run_root"
    else
        mkdir -p "$(dirname "$run_root")"
        mkdir "$run_root"
    fi
fi

submit() {
    local label=$1 response
    shift
    if [[ "$mode" == preview ]]; then
        printf 'sbatch --parsable'
        printf ' %q' "$@"
        printf '\n'
        job_id=$label
    else
        response=$(sbatch --parsable "$@")
        job_id=${response%%;*}
        [[ "$job_id" =~ ^[0-9]+$ ]] || { echo "Unexpected sbatch response: $response" >&2; exit 1; }
        printf '%s %s\n' "$label" "$job_id"
    fi
}

submit array --array=1-15%15 "--gres=gpu:${gpu_type}:1" "$jobs/mech_interp_mask.sbatch" "$run_root"
submit aggregate "--dependency=afterok:$job_id" --kill-on-invalid-dep=yes \
    "$jobs/mech_interp_mask_aggregate.sbatch" "$run_root"
