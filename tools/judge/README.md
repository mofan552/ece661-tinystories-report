# P005 blinded judging: C5 revision 2

All writing/calling commands require `--apply`; otherwise they only print a preview.
Use pulled, manifest-bound completions. Keep the private `key.json` (0600) within
project access boundaries. Real judging is an operator action; implementation tests
install fake `agy` and `claude` executables for every test, with a process-launch
guard across the suite and the existing additional CLI-test guard.

```bash
.venv/bin/python tools/judge/judge.py prepare --task e1 --directory <pool> --inputs <model_a>/e1.jsonl <model_b>/e1.jsonl --apply
.venv/bin/python tools/judge/judge.py run --task e1 --directory <pool> --judge gemini-3.8-flash-high --workers 4 --apply
.venv/bin/python tools/judge/judge.py run --task e1 --directory <pool> --judge claude-cli/claude-sonnet-5-5 --workers 4 --apply
.venv/bin/python tools/judge/judge.py adjudicate --task e1 --directory <pool> --protocol dual --workers 4 --apply
.venv/bin/python tools/judge/judge.py report --task e1 --directory <pool> --protocol dual --apply
```

The commands above use the original panel (`v1`: Flash and Sonnet, Argon adjudication),
which applies to the first evaluation session. The P013 follow-up pool uses panel `p013`
(preregistration addendum 2): primary `gemini-4-neon-high`, secondary
`claude-cli/claude-sonnet-5-5`, adjudicator `gemini-4-carbon-high`. Its pool records the
panel, `run` refuses a judge outside it, and each client version must stay constant
within the session.

For agy judges, `run` and `adjudicate` accept `--agy-print-timeout SECONDS`
(60–3600 seconds, default 300). Each agy verdict file records the timeout in its
protocol identity, so a checkpoint can resume only with the same value.

```bash
.venv/bin/python tools/judge/judge.py run --task e1 --directory <p013_pool> --judge gemini-4-neon-high --workers 4 --apply
.venv/bin/python tools/judge/judge.py run --task e1 --directory <p013_pool> --judge claude-cli/claude-sonnet-5-5 --workers 4 --apply
.venv/bin/python tools/judge/judge.py adjudicate --task e1 --directory <p013_pool> --protocol dual --workers 4 --apply
```

For C9 use a separate pool, `--task c9` and `c9.jsonl`. Preparation validates complete
ordered generation IDs, checksums, decoding inputs and the rubric/calibration freeze.
The public payload contains only anonymous item ID, category, prompt, completion and
E1 rubric (C9 also constructs the split story). No private model key, source path or
other judge's scores are sent. Each item is one fresh request.

## Subscription Sonnet backend

Judge ID: `claude-cli/claude-sonnet-5-5`. The executable defaults to
`~/.local/bin/claude`; override with `--claude /absolute/path` or `CLAUDE_JUDGE_BIN`.
It never relies on a shell alias or adds `--dangerously-skip-permissions`.
The exact invocation is:

```text
claude -p <single item payload> --model claude-sonnet-5-5 --effort medium --tools "" --setting-sources "" --system-prompt <task template + calibration> --no-session-persistence --strict-mcp-config --disable-slash-commands --output-format stream-json --verbose
```

Stdin is `/dev/null`, cwd is a new empty temporary directory on every attempt, and
all writes inside that directory cause failure. The system and user prompts are
split from the same pinned text used by agy, at `SCORED ITEMS:`. CLI version is
obtained with `--version` in its own empty cwd and recorded in run identity and every
raw attempt. Parse newline-delimited events, archive the complete `system/init` event as
`init_event`, and require exactly one final `result` event. Init must report `tools == []`,
`mcp_servers == []`, `slash_commands == []` and `model == "claude-sonnet-5-5"`; missing,
duplicate or invalid init fails without retry. This is bounded isolation evidence.
The final event's `result` accepts plain or fenced JSON and must satisfy
the existing strict verdict validator. Every `modelUsage` key must start with
`claude-sonnet-5-5`; a different/missing resolved model fails the attempt.

Raw records retain argv, CLI version, resolved model keys, usage, input/output token
counts, `duration_api_ms`, `terminal_reason`, `stop_reason`, return code, stdout,
stderr and created paths. Input totals include uncached, cache-read and cache-created
tokens (snake-case `usage`, or camel-case `modelUsage` when usage is absent).
`--input-token-ceiling N` sets the isolation ceiling: E1 defaults to 6000, C9 to
12000. Excess or missing usage fails the attempt. The ceiling and pinned CLI flags are fingerprinted;
resume with the same setting. Pre-hardening CLI checkpoints have a different protocol
identity and must be re-judged in a new pool or preserved separately by the operator. Raw attempts are never overwritten on resume.

Malformed/failed outputs permit three retries after the first attempt. Usage/rate
limits and quota exhaustion stop queued work immediately, allow active calls to
checkpoint, and save `status: usage_limit`. CLI exits 2 with a clear JSON error;
repeat the same command later to resume only missing IDs. Do not change models
midway. Provider safety refusals are terminal `judge_refused`, retain their raw
text and have no retries. Claude structured safety/refusal stop reasons are also
recorded with provider/reason metadata; generic refusal prose is still malformed.

## Dual primary and completeness

`report --protocol dual` requires complete Flash and CLI Sonnet verdicts plus every
triggered Argon adjudication. It fails before publishing a new report when inputs
are incomplete. `adjudicate --protocol dual` uses the full pool, accepts `--workers`
and `--limit`, and resumes. It cannot be combined with `--subset audit`.
With no protocol argument, the Python API/CLI automatically selects dual once a
CLI Sonnet verdict file exists; `--protocol single` retains the historical report
route. Always use explicit `--protocol dual` for current primary production.

- E1: use the agreed label, otherwise the adjudicated label.
- C9: for each dimension independently, average the two scores when their gap is
  at most 2; use Argon only for dimensions with gap greater than 2.
- If one judge refused, use the other and flag `one_judge_refused` plus its judge ID.
  If both refused, retain `judge_refused` and exclude it from means. An adjudicator
  refusal is separately flagged and excluded; it never supplies a zero score.

Reports record resolution counts, per-judge refusals, one-sided and two-sided
refusals, adjudicator refusals, adjudication triggers and per-dimension overrides.
Model/category summaries retain refusal counts beside means. C9 averages replicates
within prompts, then prompts within each run; training seeds remain separate.

Reliability uses the entire full-pool pair **before adjudication**. Pairs containing
refusals are counted explicitly and omitted from numeric reliability. Overall,
category, cohort and cohort/category tables report linear weighted kappa, agreement
and confusion matrices; C9 includes absolute/signed differences (Sonnet minus
Flash), gap rates and separate age agreement. Intervals use 1000 prompt-cluster
bootstrap samples, seed 661, preserving linked models/replicates; dimension MAD,
signed-difference and gap-rate intervals are included. Reliability is not human validity.

`final.jsonl`, `report.json` and `failure_examples.json` contain the dual primary.
`report.json` sensitivity sections keep Flash-only, CLI Sonnet-only and preserved
agy Sonnet full/audit subsets separate. Matched condition effects flag sign reversals
as judge-sensitive. Missing historical agy ratings remain pending sensitivity data.
No agy-routed Sonnet scores enter the dual primary.

## Files and legacy compatibility

CLI verdicts: `verdicts/claude-cli/claude-sonnet-5-5.json`, raw attempts:
`raw/claude-cli/claude-sonnet-5-5/<item_id>/<attempt>_claude.json`.
Dual Argon verdicts: `verdicts/gemini-4-argon-high__dual.json`; its identity binds
both source-judge fingerprints and verdict hashes. Historical Argon full/audit
files are independent and cannot silently become dual adjudications.

Existing agy protocol/runtime identities and verdict fingerprints are unchanged.
The agy backend retains its version/config hashes, instruction-based tool ban,
fresh cwd, plan mode and accept-edits fallback **only on empty/whitespace responses**.
That fallback may create only `verdict.json`; raw file and stdout are preserved and
must agree. Other unexpected writes/symlinks fail. The narrow Google provider-policy
rejection remains terminal; mentions inside valid scored reasons do not match.

`--workers N` and `--limit M` do not change identities. Atomic checkpoint writes
sort by frozen item order; interruption cancels queued work while active requests
finish. No work is done again for terminal saved verdicts.

## Resuming after a CLI patch update

`run` and `adjudicate` reject a changed runtime fingerprint by default. A new migration
requires all three arguments, with the exact CLI version strings recorded on each side:

```text
--accept-runtime-change --runtime-change-from '1.5.3' --runtime-change-to '1.5.4'
```

Both runtime versions must exist and differ; `protocol.cli_version`, when present, must
agree on each side. Executable/probe changes require a version change. Item/subset hashes,
source-judge fingerprints and verdict hashes, configuration-file hashes and all other
protocol settings must match. A rejection lists differing top-level identity keys.
When the current runtime already matches, bare `--accept-runtime-change` is a no-op;
unattended resumes and already migrated 5j checkpoints remain supported.

Every resume/report validates the original checkpoint fingerprint and required item hash,
unique verdict IDs, disjoint historical memberships, membership in frozen items and saved
verdicts, and each history identity/runtime/fingerprint. Counts must sum to verdict count.
An audit extension cannot hide a changed template/configuration or combine with a runtime
migration in one call; perform and persist these as separate authorized operations.

Before further requests, a separate candidate closes the old runtime in `runtime_history`
with identity, fingerprint, ordered `item_ids`, UTC `ended_at`, `to_executable_sha256` and
`to_executable_size` (bytes). It is atomically written before updating in-memory state.
A failed write preserves both the original file and caller object. Old 5j boundaries
without binary digests are accepted; digests are not fabricated retroactively. Later
switches include only newly completed IDs; existing verdict objects remain unchanged.
Dual adjudication retains its source binding even after an accepted source migration.

Both report modes retain `runtime_segments[judge_id]` as ordered `{cli_version, item_count}`
entries, including a possibly empty current segment. Aggregate `provenance.json` instead
keys entries by **role**, keeping `role`, actual identity `judge`, checked input `path`,
`required`, `status`, `segments` and `switches` separate. Optional absence, declared optional
missing, required missing and unresolved adjudication requirement are explicit statuses.
Runtime history corruption aborts provenance loading rather than producing plausible counts.
Aggregate exposure and before/after sensitivity tables are additive; primary statistics
and combination rules remain unchanged. See `tools/aggregate/README.md` for table semantics.

Legacy `select-audit`, `run --subset audit`, `adjudicate --subset audit` and
`report --protocol single --primary ...` remain available for historical sensitivity
work. Audit selection remains deterministic, blinded, matched within training seed,
and frozen before scores unless a recorded override applies. The audit panels no
longer determine primary estimates. The stale `audit-sheet` path has been removed;
it now exits with a pointer to the cross-pool human kit below.

Required current report wording:

> After a quota-driven amendment, we restored full dual judging using newly available subscription access. Released-model E1 results and C9 Flash scores had already been computed (E1 inspected); our models' partially computed Flash scores remained uninspected. The amendment log records that no one read the 140-item Sonnet audit scores. Every item was assessed separately by Flash and CLI Sonnet, withholding model identities and the other judge's scores; specified disagreements underwent Argon adjudication. Earlier agy-Sonnet ratings were retained only for sensitivity analyses. This amended implementation measures fixed-prompt, LLM-scored performance. Agreement does not establish human validity; shared judge biases remain possible, and no human audit was completed.

Offline verification:

```bash
.venv/bin/python -m pytest -q
.venv/bin/ruff check .
```

## Limited student human audit (P008-i)

No model is called. The sampler reads the four completed dual pools and validates
their frozen items, private keys, judge checkpoints, dual adjudications and final
labels. It never writes into those pools. The normal two commands are:

```bash
.venv/bin/python tools/judge/human_audit.py sample --apply
# Three students fill their own sheet independently, following the sampling instructions.
.venv/bin/python tools/judge/human_audit.py score --apply
```

Both commands default to dry run. Sampling refuses existing rater files or a key
unless `--force` is explicit; use this override only when deliberately replacing
the entire panel (including any filled sheets). The fixed seed is 661.
The three `delivery/human_audit/rater_{A,B,C}.csv` files written by the sampler have identical anonymous
items, independently shuffled order, UTF-8 BOM and empty applicable rating fields.
The private 0600 `runs/human-audit-20261110/key.json` is ignored by Git and never
placed in delivery. Do not share it with raters. Frozen source YAML text/hashes,
public text, source hashes and the report template are preserved privately.

E1 selects 48 items: 16 per factual/reasoning/context-tracking category; 6/5/5
final-label quotas rotate across categories so each label has 16 items overall
when available. Capped round-robin allocation handles scarce labels, and selection
aims for exactly eight pre-adjudication label disagreements within each category
subject to those quotas. C9 selects 36 items: six in each pooled score-tercile ×
cohort cell (18 own, 18 released). Terciles rank the final four-dimension mean over
all eligible C9 items; ties are shuffled with seed 661 and may cross boundaries.
Each C9 cell aims for three cases with any pre-adjudication score difference
(not only the protocol's >2 adjudication trigger). Unavailable final verdicts are
excluded; refusals do not count as scoring disagreements, and missing source-judge
labels are unavailable, never recoded as failures.
Any label/disagreement shortfall is explicit; an undersized category/cohort cell
is an error. Sample counts and shortfalls print before and after publication.

`score` validates exact item membership/content and allowed ratings without
requiring row order. Missing cells, rows or sheets produce completion counts,
`pending_human_input`, exit 1, and no statistical claim; invalid values, edited
text, duplicate/foreign IDs and filled inapplicable fields fail with exit 2.
Metrics are produced only after all three sheets are complete. The sheets are
never changed by scoring. Derived item-majority/mean rows go to
`results/agreement.csv`; all estimates, n, confusion matrices, differences and
bootstrap intervals go to `results/summary.md`. The frozen paragraph template
is filled into `results/report_paragraph.md`. Results are explicitly labelled
“limited student audit, n = …, raters were project members.”

E1 reports pairwise raw agreement/linear weighted κ and unweighted Fleiss κ.
A three-way vote tie has no majority and is excluded from LLM-versus-majority
comparisons, with its n reported. Each source judge and the resolved final
label has a human-row/LLM-column confusion matrix, linear weighted κ and
prompt-cluster percentile 95% CI, plus success-rate difference (LLM minus human).
C9 reports all three human pairwise linear weighted κ values and their mean
(only defined when all three are defined), each item's three-rater mean,
final-LLM minus human mean signed/absolute differences, and tied-average-rank
Spearman correlation with prompt-cluster percentile 95% CI. Both bootstrap
procedures use 1,000 replicates and seed 661, retaining all linked sampled
models/replicates of a prompt together. Undefined statistics stay null and
CI outputs state the number of defined replicates. This deliberately balanced,
disagreement-enriched panel supports descriptive checks, not population success
rates or independent external validation. Until real students finish rating,
the report's existing “no human audit was completed” wording remains correct.

For isolated synthetic fixtures, `--pools`, `--out`, `--private` and
`--resamples` override inputs/paths/bootstrap count. `tests/test_human_audit.py`
uses only synthetic pools and temporary synthetic ratings; tests never fill
the delivered rater sheets or invoke model binaries.
