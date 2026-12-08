# Retention-curve aggregation

`retention.py` reads the ten original reference filtered/random runs and the
20 P011 runs. It uses the existing `inference.paired` and `inference.holm`
helpers. Overall NLL is E3 `all/all/all`, not the training-time packed loss.
Common-only and rare-containing use `references/eval/e3_groups_v1.yaml` with
K=5,598. Every completed model must match the shared `runs/e3_groups_v1.json`:
stored fingerprint, policy, edges, word-count digest, length rule and all
non-manifest sources. Only `sources.manifest` may differ after additive split
registrations; the stored freeze fingerprint must remain unchanged. No
generation or judging is involved.

Run only in a Duke compute allocation, after the committed snapshot is deployed:

```bash
sbatch "$TS_CODE_DIR/code/main/jobs/aggregate.sbatch" retention \
  --r50-eval-root "$TS_ROOT/runs/eval-20261109-token-loss" \
  --new-eval-root "$TS_ROOT/runs/eval-20261116-token-loss-p011" \
  --out "$TS_ROOT/key-results/p011_retention_curve"
```

`TS_CODE_DIR` and the 40-character `TS_GIT_SHA` identify the same committed
snapshot; `TS_ROOT` is the project data root. These paths use the native remote
layout, with each model directly under its E3 job directory. A staged copy
with an `outputs/` layer can instead pass that layer as the corresponding
`--*-eval-root`. Training inputs are always `$TS_ROOT/runs/<run_id>/run.json`
and `final_metrics.json`, plus `config.yaml` when available. Each new run must
record the expected tagged split in its run record or config. Recorded config
hashes and asset fingerprints must match the expected configuration and
registered assets; conflicting evidence is an error, including for failed runs.

Aggregation also requires `$TS_ROOT/data/processed/manifest.json`, the original
`filter_report.json`, and `filter_report_r75.json` / `filter_report_r90.json`.
Reports must match their registered checksums, identities, K and split counts.
`p011_r75` must carry retention 0.75 and `p011_r90` retention 0.90. Actual K,
raw/cleaned retention and all split story/token counts appear in both summaries;
r50 metadata comes from the original report. Missing publications are errors.

The existing frozen-group schema does not store a target total. At aggregation
time, the reader verifies `data/processed/val_offsets.npy` against the shared
freeze and derives expected targets using its context cap and first-token
exclusion rule. Required completion and count fields must be integers and equal
these independent expectations. CSV story and target counts must each sum
across the two partitions and match the frozen totals. This computation runs
only in the Duke aggregation job; local tests use synthetic offsets.

The direct CLI defaults to a read-only preview. Actual aggregation requires
`--apply`, a Duke compute allocation and the committed SHA. The sbatch wrapper
adds `--apply`. Its existing invocation without `retention` is unchanged.
The only accepted CLI destination is a `key-results/p011_retention_curve`
directory. The preregistration file is never overwritten.

Outputs: `per_run.csv`, `contrasts.csv`, `adjacent.csv`, `summary.json`,
`summary.md`, and a last-written `manifest.json` binding inputs and outputs.
Contrasts include all five seed differences, 95%/90% paired-t intervals,
pointwise equivalence at ±0.03 nats, and Holm-adjusted p-values on exactly
the r75 and r90 overall contrasts. Adjacent contrasts retain seed pairing.
Completed r50 means must round to +0.127, −0.008 and +0.248; otherwise the
build fails before publication. This check must still be run on the real
inputs on Duke; synthetic tests only establish the arithmetic and guard.

All 30 planned rows are retained. Failed/missing/incomplete runs are explicitly
pending, and five-seed inference remains unavailable for incomplete pairs.
Incomplete output builds exit with status 2 after writing the pending report.
Corrupt checksums, changed configurations or incompatible evaluation targets
raise an error rather than silently excluding a run.

Final-checkpoint binding remains unavailable: E3 stores the state file digest
in `inputs.model.state`, but training `run.json` does not store a final checkpoint
digest. The aggregator does not claim to compare those identities.

`wall_clock_hours` is populated only from an explicitly recorded total
`training_wall_seconds`. Existing training outputs expose only
`session_elapsed_seconds`, which is reported separately as `last_session_hours`.
Missing total time remains null; it is never inferred from throughput, file
timestamps or the last session. Terminal tokens must equal 1,000,079,360.

For a failed training run, preserve its failed record and checkpoint separately,
then rerun the same seed/configuration once from scratch as preregistered.
The ordinary training submitter uses `--resume`; submitting it unchanged against
a failed run's existing checkpoint is not a from-scratch retry. The resolved
canonical run must retain the original run ID for pairing, and both attempt
records must remain available. Never substitute another seed.
