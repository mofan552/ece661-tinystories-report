#!/usr/bin/env bash
# Preview a matrix by default; --apply submits to SLURM on the login node.
set -euo pipefail
: "${TS_GIT_SHA:?job launcher must supply the rsynced committed SHA}"
: "${TS_CODE_DIR:?job launcher must supply the committed code snapshot directory}"
export TS_GIT_SHA TS_CODE_DIR
export TS_ROOT="${TS_ROOT:-/cluster/storage/userid/ece661_tinystories}"
apply=false
if [[ "${1:-}" == --apply ]]; then apply=true; shift; fi
matrix="${1:?usage: submit_matrix.sh [--apply] matrix_file [--apply]}"
shift
if [[ "${1:-}" == --apply ]]; then apply=true; shift; fi
[[ $# -eq 0 ]] || { echo 'Unexpected arguments' >&2; exit 2; }
python="$TS_ROOT/venv/bin/python"
if [[ ! -x "$python" ]]; then python=python3; fi
exit_status=0
while IFS= read -r line || [[ -n "$line" ]]; do
    line="${line%%#*}"
    read -r -a fields <<< "$line"
    [[ ${#fields[@]} -gt 0 ]] || continue
    [[ ${#fields[@]} -ge 2 ]] || { echo "Invalid matrix row: $line" >&2; exit 2; }
    config="${fields[0]}"
    run_id="${fields[1]}"
    [[ "$run_id" =~ ^[a-zA-Z0-9][a-zA-Z0-9_-]*$ ]] || { echo "Invalid run ID: $run_id" >&2; exit 2; }
    [[ "$config" != /* && "/$config/" != *'/../'* ]] || { echo "Invalid config path: $config" >&2; exit 2; }
    for ((i=2; i<${#fields[@]}; i+=2)); do
        [[ "${fields[i]}" == --set && "${fields[i+1]:-}" == *=* ]] || {
            echo "Invalid override in row: $line" >&2; exit 2;
        }
    done
    record="$TS_ROOT/runs/$run_id/run.json"
    if [[ -f "$record" ]]; then
        status=$("$python" -c 'import json,sys; print(json.load(open(sys.argv[1]))["status"])' "$record")
        if [[ "$status" == done ]]; then
            if ! requested_hash=$(PYTHONPATH="$TS_CODE_DIR/code/main" "$python" -m tinystories.train \
                --print-config-hash "$TS_CODE_DIR/$config" "${fields[@]:2}"); then
                echo "ERROR config_hash_failed $run_id" >&2
                exit_status=1
                continue
            fi
            saved_hash=$("$python" -c 'import json,sys; print(json.load(open(sys.argv[1])).get("config_hash", ""))' "$record")
            if [[ "$requested_hash" != "$saved_hash" ]]; then
                echo "ERROR config_mismatch $run_id" >&2
                exit_status=1
                continue
            fi
            echo "skip done $run_id"
            continue
        fi
    fi
    command=(sbatch --parsable "--job-name=$run_id" "$TS_CODE_DIR/code/main/jobs/train.sbatch" "${fields[@]}")
    if "$apply"; then
        if ! queued=$(squeue -h -u "$USER" -n "$run_id" -o %i); then
            echo "ERROR queue_query_failed $run_id" >&2
            exit_status=1
            continue
        fi
        if [[ -n "$queued" ]]; then
            while IFS= read -r job_id; do
                printf 'skip queued_or_running %s %s\n' "$run_id" "$job_id"
            done <<< "$queued"
            continue
        fi
        submitted=$("${command[@]}")
        printf '%s %s\n' "$run_id" "${submitted%%;*}"
    else
        printf '%q ' "${command[@]}"
        printf '\n'
    fi
done < "$matrix"
exit "$exit_status"
