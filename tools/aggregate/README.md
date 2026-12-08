# Staged-artifact aggregation

This tool performs CPU aggregation and plotting of staged tables. Real-artifact builds
run only on Duke; local execution is limited to tiny synthetic tests and lint.
It never downloads data, loads checkpoint weights, evaluates models, runs Git, or contacts Duke.
`runs/` is read-only. Parameter counts use `arch_report.py` with meta tensors.

The first build writes new output directories. If aggregate summaries already exist,
this command previews the replacement without writing; add `--apply` to rebuild.
Use a new `--out` directory for an independent snapshot. Output destinations inside
`runs/` in either the staged input root or deployed code root, including resolved
directory symlinks, are rejected.

## Canonical Duke build

Deploy a committed snapshot by rsync, install the pinned runtime and development requirements in `$TS_ROOT/venv`,
and stage inputs under `$TS_ROOT/aggregate_inputs/$TS_GIT_SHA/`. Preserve each path
relative to the frozen YAML root, including `runs/train-final-pull/`, the E3 tables,
overlap outputs/manifests, `key-results/`, and auxiliary references/code. Immutable
auxiliary files may be staged from the deployed snapshot. Do not flatten directories
or change pinned bytes. Missing optional sources remain pending.

For each `runs/eval-...-judge_.../` pool, stage `items.jsonl`, `key.json`,
`report.json` and `final.jsonl` if available, both full-pool verdict files
(`gemini-3.8-flash-high.json` and `claude-cli/claude-sonnet-5-5.json`), and
`gemini-4-argon-high__dual.json` under `verdicts/`. Preserve the nested `claude-cli/`
directory. Stage historical agy Sonnet files and `audit_subset.json` for sensitivity
outputs when available. Keep the private key in the project access
boundary. Do **not** stage `raw/` judge request/response dumps; they are not inputs.
The build reads these staged files and writes only to a separate xtmp output directory.

Submit from the login gateway, using the deployed paths and SHA:

```bash
export TS_ROOT=/cluster/storage/userid/ece661_tinystories
export TS_GIT_SHA="<committed_sha>"
export TS_CODE_DIR="$TS_ROOT/code/$TS_GIT_SHA"  # actual deployed snapshot path
export TS_INPUT_ROOT="$TS_ROOT/aggregate_inputs/$TS_GIT_SHA"
sbatch --export=ALL "$TS_CODE_DIR/code/main/jobs/aggregate.sbatch"
```

The job requests CPU only (2 CPUs, 8G, 1 hour; no GPU GRES) on the existing
`compsci-gpu` partition. It requires `TS_CODE_DIR` and `TS_GIT_SHA`, changes into
the deployed snapshot, and invokes `aggregate.py build --inputs ... --out ... --apply`.
`TS_AGGREGATE_INPUTS` overrides the YAML path; `TS_AGGREGATE_OUT` overrides the
default `$TS_ROOT/key-results/aggregate/$TS_GIT_SHA`. The supplied SHA is recorded
in the summaries.

The YAML uses `root: ${TS_INPUT_ROOT}`. Unset, it resolves to `../..` relative to
the YAML for synthetic/local path checks; on Duke it resolves to the staging root.
All other unresolved root variables are rejected. The published build records its staged inputs in each output directory’s `provenance.csv`.

The frozen YAML lists 35 training logs, 42 E3 summaries and their grouping metadata,
judge-pool expected item counts and optional reports/audit verdicts, overlap model
registries and six expected tables per model, and auxiliary methodological inputs.
Every completed existing file is bound by SHA256 and expected row count. Ongoing
judge checkpoints record an observed freeze hash rather than a completion pin; they
remain pending until their full item count is available. Missing inputs
remain pending and never remove a prespecified Holm-family slot. Files absent at
freeze may subsequently appear; their actual hashes/counts are recorded in each
build's provenance. A changed pinned input is pending with a checksum diagnostic;
refreshing the input snapshot requires an explicit versioned input manifest.
Raw metric tables for E2 must match their producer's `manifest.json` checksum/count.
No Fig15 neighbour search occurs here: histogram distributions are reduced within
runs, then the per-run bin fractions are summarized across training seeds.

Outputs are scoped to `p006_architecture`, `p007_vocab_filtering`, and
`p005_reproduction`. Every PNG is 200 dpi and has an adjacent CSV. Summaries begin
with input paths, SHA256 and counts. Each metric has separate per-run and condition
mean/SD tables; `contrasts.csv` retains all five seed differences and both interval
levels. There are no sign tests. Confirmatory family timing is disclosed in every
summary; 95% intervals are pointwise and unadjusted, even when p-values use Holm.
Every practical classification includes both 95% and 90% intervals and the label
`pointwise (TOST not multiplicity-adjusted)`. A meaningful increase/decrease requires
the entire 95% interval beyond +0.03/-0.03; practical equivalence requires the 90%
interval strictly inside +/-0.03; all other cases are inconclusive. Trained-target
exposure comes from the loaded final-run rows, with missing exposure pending.
Architecture and vocabulary-filtering dev-loss figures show the full curve and a 200M–1B-token zoom, both
with across-seed SD bands and the same backing CSV. C9 plots use the full 1–10 axis.

Model identities are enumerated in `model_identities` in the deployed frozen YAML:
35 training runs, seven released checkpoints, and E1-only GPT2-XL. Unknown IDs raise
validation errors; there is no regex or released-family fallback. The df=4 p-value
uses the exact regularized incomplete beta special case `I_z(2, 1/2)`, with
`z=4/(4+t²)` and a cancellation-free tail evaluation; no SciPy dependency is needed.
NaN statistics, invalid Holm probabilities, and paired designs other than five
distinct seeds are rejected.

`packed_val_loss` and `e3/story/target/length` are distinct metrics. C9 means average
replicates within prompts then prompts within runs.

The canonical YAML declares `protocol: dual` for every judge pool. Primary estimates
are reconstructed from the complete Flash and subscription CLI Sonnet verdicts and
the independent dual Argon file. E1 uses agreement or adjudication. C9 averages each
dimension unless its gap exceeds 2, in which case it uses that dimension from Argon.
One-sided refusals use the surviving judge and are flagged; both-refused items and
adjudicator refusals are excluded with separate counts beside each mean.

Primary status is complete only when both judges cover exactly all original item/key
IDs and Argon covers exactly all triggered disagreements. An empty trigger set needs
no Argon file. Missing/partial/invalid files leave the primary pending; Flash-only
remains available in sensitivity tables. Historical Flash-only/adjudicated reports
cannot supply a dual primary. `protocol`-less historical input specs retain the old
Flash-only route for compatibility. The YAML preserves observed old report/final
hashes as historical metadata, while new dual reports are recorded in build provenance.

Full-pool reliability is recomputed from both original judges before adjudication,
including all jointly scored pairs and explicit refusal counts. It preserves category,
cohort, confusion, kappa, agreement, MAD, signed difference, gap rates and prompt-cluster
bootstrap intervals. Judge coverage, adjudication and reliability have independent
status fields; complete reliability does not imply completed primary adjudication.

`judge_audited_means.csv` exports separately labelled Flash-only, CLI Sonnet-only and
available agy Sonnet harness sensitivities for dual pools. `judge_sensitive.csv` keeps
matched jointly scored effects/sign flags. `judge_full_pool_effects.csv` separately
exports full-pool Flash-only and CLI Sonnet-only condition effects, with each judge
using its own non-refused items, replicate → prompt → run averaging and five-seed
paired inference (seed differences, n, SD and t intervals). These effects are
exploratory sensitivities; they are not the jointly scored intersection analysis.
Released models have no five-seed inference. The provenance block in every summary
includes the judging amendment’s exposure ledger and distinguishes prior inspected E1
results/computed C9 Flash scores from the uninspected 140-item Sonnet audit and
partially computed own-model Flash scores. Agy audit coverage is not required for
the dual primary. Historical input specs retain their audit and refusal-substitution
tables, including original selected/joint/scored/prompt denominators. Scored producer
verdicts omit `status`; explicit `scored` and terminal `judge_refused` are recognized.
Unknown IDs, duplicate IDs, invalid labels/dimensions or unresolved statuses never
silently become failures. No judge executable is invoked by aggregation.

The published `key-results/p007_vocab_filtering/filtering_exposure.csv` gives token counts
and duplication statistics for the full training set, the top-K subset and each of the
five matched-random subsets. Its source column identifies the staged `filter_report.json`.

Synthetic verification:

```bash
.venv/bin/python -m pytest -q
.venv/bin/ruff check .
```


Runtime-change analysis: each output family writes
`runtime_segment_counts.csv` and `runtime_segment_sensitivity.csv`. Affected pools/judges
have more than one recorded runtime segment. Counts join the frozen anonymous IDs to the
private key and registered condition/training seed, including zero cells. Additional role
and segment-index columns disambiguate repeated versions and two Sonnet input roles.
Adjudicators contribute counts only: disagreements select their population.

Sensitivity rows recompute the architecture and vocabulary-filtering judge contrasts independently before
and after each recorded switch, using the same replicate → prompt → run averaging and
five-seed paired contrasts. `judge_only` retains that judge's scored population;
`dual_primary` restricts the already resolved primary to the affected judge's segment IDs.
Each row carries switch index/timestamp, period, endpoint, seed differences, paired n and
`n_left_661`…`n_right_665` scored-item counts (`items_left_*`/`items_right_*` include refusals).
An absent or entirely refused condition in any seed makes the cell `insufficient`, with
no five-seed CI or p-value. These are exploratory sensitivity analyses, not new primary
statistics or an equivalence test of CLI behaviour. Released-vs-own comparisons remain
descriptive.

`provenance.json` uses role-keyed judge entries with a separate actual judge ID, availability
status, required flag, checked source path, version/count segments and switch timestamps.
History/fingerprint validation precedes provenance. Missing required and absent optional
inputs differ; adjudicator necessity is resolved from the computed trigger set. Summaries
disclose exact version counts, UTC switch times and the dated pre-own-score decision,
including single-runtime pools for cross-pool exposure context. CLI-behaviour equivalence
remains unverified; the counts/sensitivity tables do not establish absence of confounding.

## P013 paper-prompt follow-up

The registration is `key-results/p013_repro_fix/preregistration.md`, with addenda 1–3. `aggregate.sbatch` has three P013 modes. Each runs on the deployed snapshot of the frozen commit F.

- **`p013-census`** runs `tools/paper_figs/p013_census.py`. `--compare-to` is required. It names the first census directory, which has no manifest. The six files in that directory are checked against `references/eval/census_61c2043_inventory.json`, and `census_v1_v2_diff.csv` must have a header only.
- **`p013-compare`** runs `tools/paper_figs/compare_runs.py`. It compares the generation and likelihood outputs of F with those of 61c2043 byte for byte, after provenance fields are stripped. Both run directories must hold the full registered arm sets. The wrapper supplies both commits.
- **`p013`** runs `tools/aggregate/p013.py`. The wrapper adds `--processed-dir $TS_ROOT/data/processed` and `--e3-manifests $TS_INPUT_ROOT/runs/eval-20261109-token-loss/outputs`. The first lets the run rebuild the top-10K mask from the registered counts. The second gives the measured weight hashes of the original evaluation.

The pool must record panel `p013`, as fixed by addendum 2. Its manifest records a SHA-256 for each file in its stage paths. Aggregation recomputes these hashes on its own snapshot. `tools/aggregate/` is excluded, so aggregation code may change after grading. Every other stage file must match exactly, except a file listed in `key-results/p013_repro_fix/deviation_2_patch.json` (the judge timeout option of deviation 2), which must match its pinned frozen and patched SHA-256; the applied patch is recorded in the summary.

The P013 run reads these staged inputs under `$TS_INPUT_ROOT/runs/`:

- `final.jsonl` and `items.jsonl` from each of the four first-session pools, plus `verdicts/claude-cli/claude-sonnet-5-5.json`. The pools are `eval-20261109-judge_e1_released`, `eval-20261109-judge_e1_ours`, `eval-20261110-paper_fig9_11` and `eval-20261110-paper_fig9_11_truncated`. The P013 aggregation does not need these pools' `key.json`.
- `eval-20261109-token-loss/outputs/released_*/run.json`.
