# Backbone control aggregation

`aggregate.sbatch backbone` runs `backbone.py --apply` on Duke. The Python CLI
previews by default. Apply requires a compute allocation, the xtmp root, a full
aggregation deployment SHA, `--training-sha` and at least one `--ledger`. It never
calls a judge or scheduler. The deployment SHA and frozen training SHA can differ:
these accounting fixes must be deployed before aggregation, not before training.

Inputs under `TS_ROOT`:

- `runs/<training-run>/{run.json,config.yaml,final_metrics.json}` for the 15
  original full-data and 10 new runs. Saved configs are checked when present;
  config hashes and full-data asset fingerprints are required. Every present
  new `run.json` must have `git_sha == --training-sha`, including failed records.
  Missing or different SHA is an error. This check does not apply to the 15 old
  runs; an entirely missing new run record remains pending.
- `data/processed/manifest.json`, shared `runs/e3_groups_v1.json`, and its
  checksum-bound `data/processed/val_offsets.npy`.
- Original `runs/eval-20261109-token-loss/<model>/` and new
  `runs/eval-20261116-token-loss-p012/<model>/` E3 manifests, groups and summaries.
  Use `--old-eval-root` / `--new-eval-root` for staged copies with an `outputs` layer.
- Submission ledgers, supplied with `--ledger PATH` (repeat the flag for multiple
  files, in submission order). Each nonblank noncomment line is `run_id job_id`.
  Capture these at submission time, preserve earlier files and append retries,
  or pass a separate retry ledger after the initial ledger. Attempt indices are
  one-based per run, in ledger order, not accounting-file or job-number order.
  Keep submitter `skip ...` messages in a separate raw submission log.
- `accounting/p012_training.psv`, overridden with `--accounting`. This is a raw
  pipe-delimited `sacct -X -D -P` export with headers
  `JobID,JobName,State,ElapsedRaw,NodeList,AllocTRES,Start,End,SubmitLine`.
  Export with `TZ=UTC` and
  `SLURM_TIME_FORMAT='%Y-%m-%dT%H:%M:%S%z'`; explicit offsets are honored, while
  offset-free timestamps are interpreted as UTC. Do not reuse a local-time
  export as an offset-free UTC file. Widen JobName/State/SubmitLine to avoid
  truncation. Query all ledger IDs, including every failed/retry attempt.

The ledger and backbone-control accounting job sets must match in both directions, with the
same run identity. A missing export or missing attempt for a submitted job is an
error, even when the only supplied row is a successful retry. Unlisted backbone-control jobs,
duplicate IDs, more than two attempts, multiple successes and resolved overlapping
attempts are errors. Unrelated jobs in a wider export are ignored. An unsubmitted
run stays pending. Requeued duplicate IDs need explicit accounting review; they
are never silently deduplicated. Completeness is relative to the supplied ledgers;
keep every submission ledger, since neither input alone discovers unrecorded submissions.

Rows are classified before time/allocation validation:

- `completed`: require positive known elapsed, start/end and the expected
  single-A5000/8-CPU/64-GB allocation to resolve the row. Missing evidence is
  pending; contradictory supplied evidence is an error.
- `started_and_terminated`: preserve failed, cancelled, timed-out, boot-failed,
  deadline, node-failed, OOM, preempted and revoked attempts. Missing allocation
  is allowed; missing timing remains unresolved without aborting.
- `never_started`: terminal failure with no recorded start or positive elapsed.
  Start/allocation may be absent; an explicit zero is retained. Missing elapsed
  remains unknown. A zero-cost cancellation plus a valid successful retry can
  complete; an unknown-cost cancellation plus success remains pending.
- `still_active`: active states, requeue flags (including `SPECIAL_EXIT`), unknown
  states and truncated states remain pending. They are not counted as failures.

The main `wall_clock_hours` is the sum of all attempt seconds divided by 3600
only when every elapsed value is known. `completed_attempt_hours` reports the
successful attempt separately. Known elapsed on an active row is only a snapshot;
its run remains pending. Negative or malformed elapsed is an integrity error.
No final-session duration, missing elapsed or missing attempt is replaced by zero.

Current `train.sbatch` does not emit a structured job ID into `logs/job.log`, and
`run_record.py`/`train.py` do not store it in `run.json`. `train.sbatch` uses
`SLURM_JOB_ID` for scratch/requeue and the scheduler log filename, but that does
not identify the owner of the final training record. Consequently, a completed backbone-control
record binds by the already-validated run ID plus `run.json.updated` inside the
successful job's `[Start, End + 1 second)` window. The final status update uses
UTC with microseconds; the extra second allows sacct's second precision. A time
outside that window is an error; absent binding evidence remains pending. If a
record explicitly supplies `slurm_job_id`, it must match the successful ledger
job. `attempt_binding` reports the method used. No training writer was changed.

Inputs in the committed code snapshot:

- Expected configs, original E3 policy, backbone-control preregistration and registries.
  `model_registry()` and `model_identity()` retain the original frozen-cohort
  default; the backbone-control analysis explicitly requests `include_p012=True`.
- `verify/P010/slurm_training_accounting.md` contains all 15 historical per-job
  seconds. They use the same attempt summation/division path as new runs, and
  the resulting mean hours must round to 3.04 / 4.30 / 2.59 for ref / deep_narrow /
  shallow_wide. `runtime.py` handles judging provenance, not these training times.

E3 checks retain exact frozen identity (only the processed container-manifest
identity may differ), original K=5,598, policy/context/EOS, required integer
counts from frozen offsets, summary/groups checksums, expected checkpoint/config/
seed, target/rank/count identities and partition denominators. The primary NLL
is the all/all/all marginal. Historical mean differences must round to -0.014 /
+0.041 and retain the published classes equivalent / worse, respectively.

All 25 slots remain in `per_run.csv`. Missing/failed training or evaluation leaves
the affected contrast pending. Pending accounting does not erase independently
validated NLL; any unresolved run keeps the summary pending (CLI exit 2).
Identity/integrity or published-regression errors stop before publication.

`contrasts.csv` reports four mean differences, every seed difference and 90%,
95%, 97.5% paired-t CIs (df=4). New controls use strict 97.5% classification against
+/-0.03; historical controls retain 90% equivalence / 95% beyond-margin decisions.
The interaction remains exploratory with a descriptive 90% CI.

The six artifacts are `summary.json`, `summary.md`, `per_run.csv`, `contrasts.csv`,
`attempts.csv` and `manifest.json`, written under `key-results/p012_backbone_control/`
with the manifest last. `attempts.csv` includes every historical and ledger-bound
new attempt: run ID, index, job ID, state, lifecycle class, elapsed seconds, timing
and resolution. Unknown elapsed is the literal `unknown` in that CSV and JSON
null in the summary; unknown per-run hours are empty CSV fields / JSON null.
The manifest hashes the attempt export and all ledger inputs and records both
code SHAs. Existing `preregistration.md` is preserved.

Example (on the cluster, after deployment and input collection):

```bash
sbatch --parsable "$TS_CODE_DIR/code/main/jobs/aggregate.sbatch" backbone \
  --ledger "$TS_ROOT/slurm/p012_training_${TRAINING_SHA}.txt" \
  --training-sha "$TRAINING_SHA" \
  --accounting "$TS_ROOT/accounting/p012_training.psv" \
  --old-eval-root "$TS_ROOT/runs/eval-20261109-token-loss" \
  --new-eval-root "$TS_ROOT/runs/eval-20261116-token-loss-p012" \
  --out "$TS_ROOT/key-results/p012_backbone_control"
```

Real aggregation is not run by local synthetic tests.
SLURM lifecycle/flag definitions and export controls are documented in
[Job State Codes](https://slurm.schedmd.com/job_state_codes.html) and
[sacct](https://slurm.schedmd.com/sacct.html).

## Judged cohort and two grading sessions

`aggregate.sbatch backbone-cohort` invokes `backbone_cohort.py --apply`. Direct Python
invocation previews without reading inputs or writing files; apply requires a Duke
compute allocation, a full `--commit-sha`, and input/output paths beneath the xtmp
project root. The output directory must be separate from staged inputs and deployed
code. No judge, scheduler or version-control command is called by the Python entry.

Stage the following paths relative to `--input-root` (never stage judge `raw/`):

- `references/eval/aggregate_inputs_v1.yaml`, `code/main/configs/eval_models_p012.yaml`,
  `key-results/p012_backbone_control/preregistration.md`.
- Each of `runs/eval-20261109-judge_e1_ours`, `runs/eval-20261109-judge_c9_ours`,
  `runs/eval-20261116-judge_e1_p012`, `runs/eval-20261116-judge_c9_p012`: `items.jsonl`,
  `key.json`, `report.json`, `final.jsonl`, `verdicts/gemini-3.8-flash-high.json`,
  `verdicts/claude-cli/claude-sonnet-5-5.json`, `verdicts/gemini-4-argon-high__dual.json`.
  Stage the complete historical pools, including their other models. Historical
  registry `sha256` pins are enforced; incomplete freeze observations are not pins.
- `runs/eval-20261109-overlap-ours/[outputs/]<reference>/<track>_<decoding>/{manifest.json,metrics.csv}`
  and `runs/eval-20261116-overlap-p012/[outputs/]<control>/<track>_<decoding>/{manifest.json,metrics.csv}`.
  References are `exp-20261109-ref-s661` through `-s665`; controls are
  `exp-20261116-{deep_backbone,shallow_backbone}-s661` through `-s665`.
  Tracks are `train_original_v1`, `train_cleaned`, `val`; decodings are `greedy`, `temp1`.
- `key-results/p009_diagnostics/absent_ngrams/outputs/<reference>/{manifest.json,absent_ngrams.csv}`
  and `runs/eval-20261116-absent-p012/[outputs/]<control>/{manifest.json,absent_ngrams.csv}`.
  The historical YAML contains overlap entries but **no absent-ngram entry**; the
  default reference absent root is the stored absent-ngram output above. A separate
  staged historical run may be selected with `--old-absent-root`, and is compared
  against that stored evidence. All four `--{old,new}-{overlap,absent}-root` arguments
  are relative to staging and accept a model parent with or without `outputs/`.
  `--old-overlap-root` defaults to the historical YAML entry.
- `key-results/p005_reproduction/{e1_success_grid,c9_dimension_means,overlap_per_run,overlap_condition_summary}.csv`.
- `key-results/p005_reproduction/fig16_<track>_<decoding>_occurrence_frequency_<k>_original_v1_train.csv`:
  both decodings, `k=2,3,4,5` for `train_original_v1` and `val`; `k=4` for `train_cleaned`
  (18 stored histogram tables).

Example submission after deploying a committed snapshot and staging the files above:

```bash
sbatch --export=ALL "$TS_CODE_DIR/code/main/jobs/aggregate.sbatch" backbone-cohort --commit-sha "$TS_GIT_SHA" --input-root "$TS_INPUT_ROOT" --old-overlap-root runs/eval-20261109-overlap-ours --new-overlap-root runs/eval-20261116-overlap-p012 --old-absent-root key-results/p009_diagnostics/absent_ngrams/outputs --new-absent-root runs/eval-20261116-absent-p012 --out "$TS_ROOT/key-results/p012_cohort_build/$TS_GIT_SHA"
```

The cohort must contain exactly 810 E1 and 2,250 C9 items across all 15 models;
all judgments and required adjudications must be terminal. Reference matching
requires 270 E1 and 750 C9 identical completion hashes, keyed by model, prompt/story
and generation draw. The existing `read_dual_pool` resolver and `judges.summarize`
produce the unchanged `Dual-judge primary` estimator, including refusals and the
C9 draw → prompt → run averaging order. First-session reference estimates and
judge-free reference overlap/absence must reproduce the stored published values.
Client versions come only from validated verdict runtime records. Adjudicator
identities (including runtime history) must bind the current primary checkpoint
fingerprints and verdict hashes through the existing producer source binding. Report free text
is never copied. A scoped identity registry leaves the historical default unchanged.

Outputs are `cohort_e1_per_run.csv`, `cohort_e1_summary.csv`, `cohort_c9_per_run.csv`,
`cohort_c9_summary.csv`, `cohort_contrasts.csv`, `cohort_reliability.csv`,
`regrade_e1_transitions.csv`, `regrade_e1_summary.csv`, `regrade_c9_summary.csv`,
`cohort_overlap_per_run.csv`, `cohort_overlap_summary.csv`, `cohort_absent_per_run.csv`,
`cohort_absent_summary.csv`, `cohort_summary.md`, `cohort_summary.json`, and
`cohort_manifest.json`. Tables retain published metric/count columns and add
configuration labels, per-seed values and explicit comparison denominators.
The JSON uses stable table basenames under `tables`, plus matched counts, versions
and published-reference checks; the manifest records every input's relative path,
SHA-256 and logical row count. Table 2 train means `train_original_v1`; its absence
measure is the occurrence-weighted exact `-10` sentinel share for original-V1
4-grams. Full absence tables also retain k=2–5, both roles and all three estimators
on the producer's original-V1/validation tracks. No absent cleaned-track estimate
is invented. Contrasts are descriptive within this cohort, with paired-t df=4
95% intervals and no registered decision. The published cohort tables are in
`key-results/p012_backbone_control/cohort/`.
