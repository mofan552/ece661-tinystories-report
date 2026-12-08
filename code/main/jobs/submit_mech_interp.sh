#!/usr/bin/env bash
# Preview the dependency chain by default. Supply --apply to submit.
set -euo pipefail
usage() { echo "Usage: $0 RUN_ROOT [--apply]" >&2; exit 2; }
[[ $# -ge 1 && $# -le 2 && -n "$1" && "$1" != --* ]] || usage
[[ $# == 1 || "$2" == --apply ]] || usage
: "${TS_GIT_SHA:?supply the rsynced committed SHA}"
: "${TS_CODE_DIR:?supply the committed code snapshot directory}"
project_root=/cluster/storage/userid/ece661_tinystories
export TS_ROOT="${TS_ROOT:-$project_root}"
TS_CODE_DIR=$(cd "$TS_CODE_DIR" && pwd -P)
export TS_CODE_DIR TS_GIT_SHA
[[ ! -L "$1" ]] || { echo "Run root exists: $1" >&2; exit 1; }
run_root=$(python3 -c 'from pathlib import Path; import sys; print(Path(sys.argv[1]).resolve())' "$1")
[[ ! -e "$run_root" ]] || { echo "Run root exists: $run_root" >&2; exit 1; }
[[ "$run_root" == "$project_root/"* ]] || { echo "Run root outside $project_root" >&2; exit 1; }
jobs="$TS_CODE_DIR/code/main/jobs"
mode=${2:-preview}
if [[ "$mode" == --apply ]]; then
    [[ -x "$TS_ROOT/venv/bin/python" && -f "$TS_ROOT/venv/bin/python" ]] || {
        echo "Missing executable: $TS_ROOT/venv/bin/python" >&2; exit 1; }
    [[ "$(<"$TS_CODE_DIR/GIT_SHA")" == "$TS_GIT_SHA" ]] || { echo "GIT_SHA mismatch" >&2; exit 1; }
    for stage in provenance event decomp decomp_aggregate; do
        [[ -r "$jobs/mech_interp_${stage}.sbatch" ]] || { echo "Missing $stage job" >&2; exit 1; }
    done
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

submit provenance "$jobs/mech_interp_provenance.sbatch" "$run_root"
submit event "$jobs/mech_interp_event.sbatch" "$run_root"
submit array --array=1-10%10 "$jobs/mech_interp_decomp.sbatch" "$run_root"
submit aggregate "--dependency=afterok:$job_id" --kill-on-invalid-dep=yes \
    "$jobs/mech_interp_decomp_aggregate.sbatch" "$run_root"
