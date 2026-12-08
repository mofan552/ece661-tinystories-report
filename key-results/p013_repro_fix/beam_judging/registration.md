# Five-beam judging follow-up: registration (2026-12-06, before any item of this session is judged)

This follow-up is post hoc relative to the first analysis and to the registered typography follow-up (`../preregistration.md` and addenda 1-3). It was decided after the unjudged five-beam prefix check (`../beam_check/`, itself post hoc and unregistered) had been computed and read: greedy PDF prompts match 41/192 printed spans at word boundaries, five-beam decoding 67/192 (PDF prompts) and 113/192 (ASCII prompts). It is registered here before the grading pool exists and before any judge request is sent. Nothing below changes any earlier registered number.

This file is deliberately not named `preregistration_addendum_4.md`: the earlier session binds the SHA-256 of every `preregistration_addendum_*.md` beside the registration, so a new sibling would break re-verification of that session. The new pool binds this file's SHA-256 together with the registration, addenda 1-3, the rubric and the calibration file.

## Question
Do LLM judges accept five-beam completions of the 24 paper prompts (paper Figs. 9-11) more often than the greedy completions, both full and cut to the printed span length, for PDF and ASCII prompts, per printed column (released 33M/4L in particular) and over all 8 columns?

## Frozen inputs
- Prompts `references/eval/fig9_11_prompts.yaml` (PDF) and `references/eval/fig9_11_prompts_ascii_v1.yaml` (ASCII); printed cells `references/eval/paper_fig9_11_cells_v1.json`; column mapping `references/eval/paper_fig_columns_v1.yaml`; rubric `references/eval/rubrics_v1.yaml`; calibration `references/eval/calibration_v1.yaml`. All unchanged.
- Five-beam completions: `key-results/p013_repro_fix/beam_check/generations/beam5_h64/{pdf,ascii}/<model>.jsonl` (5 beams, 64 new tokens, EOS stop, fp32; the arm behind the 67/192 and 113/192 figures). The 512-token arm `beam5_long` is not judged.
- Greedy completions: `key-results/p013_repro_fix/beam_check/generations/greedy_h64_check/{pdf,ascii}/<model>.jsonl`. These were regenerated in the same job, and `beam_cells.csv` records them byte-identical to the stored greedy outputs used in the earlier sessions for all 192 cells in both prompt sets (`greedy_bytes_equal_pdf` and `greedy_bytes_equal_ascii` all 1). The pool builder asserts this, and asserts that recomputing the boundary rule on these files gives 41, 51, 67 and 113 of 192 (greedy PDF, greedy ASCII, beam PDF, beam ASCII).
- The 8 printed columns only (1M, 2.5M, 8.3M, 28M, 33M/4L, 21M/1L, 33M/2L, GPT2-XL). Our own models are not in this session.

## Items (one new grading session)
For every printed cell (column x prompt) and every prompt set in which the prompt exists as a separate text (PDF: all 24 prompts; ASCII: the 14 prompts whose quote characters change; the 10 unchanged prompts are graded once and used in both prompt sets, as before):
- greedy full output and greedy word cut; five-beam full output and five-beam word cut. The word cut is `tools/paper_figs/cuts.py:word_cut` with n = whitespace word count of the printed span (the same cut as the earlier sessions' "cut to printed length").
- the printed span (PDF prompts: as printed; ASCII prompts: with ASCII-mapped quotes), as a within-session anchor for author agreement.
- Repeatability: the greedy full PDF output of each column on the 10 unchanged prompts is graded a second time under separate item IDs (80 items), as in the earlier session. Repeats enter no count or contrast.

Identical (prompt, completion) texts among the four generated presentations of one column, prompt and prompt set (greedy or beam, full or cut) are graded once and mapped to every slot they fill. A cell where beam and greedy text are identical therefore contributes a difference of exactly zero. Printed spans are never merged with generated text.

Counts fixed now (computed from the frozen files): 1,216 generated slots that dedupe to 1,122 graded texts, plus 304 printed spans and 80 repeats: 1,600 logical slots, 1,506 judged items. The builder refuses to publish other counts.

## Protocol (unchanged from the third, replacement-judge session)
- Panel `p013` (addendum 2): primary `gemini-4-neon-high` through Antigravity CLI, secondary `claude-cli/claude-sonnet-5-5` through Claude Code CLI, adjudicator `gemini-4-carbon-high`, same isolated tool-free request text. If any of these models is unavailable, the session stops and is reported; no model is substituted.
- Pinned clients (checked 2026-12-06 before registration): Antigravity CLI 1.5.23 from the versioned copy used in the third session (SHA-256 `11b89f933b5657a42eb487f3ba20ede6520441989d89776a4a30a41ceb4b7744`, equal to the value recorded in deviation 3), automatic updates disabled with `AGY_CLI_DISABLE_AUTO_UPDATE=1`; Claude Code 2.1.335 from its versioned install path (SHA-256 `b76fab0438c7eecafb5461d11bec1fa038268f393795bed932f3b124bb12d27c`). Both models are listed by the pinned agy client on 2026-12-06. Each binary is hashed before and after each pass; the harness records the version in every verdict identity and refuses a runtime change within the session.
- Frozen rubric, calibration examples and the three prompt labels (failure / partial / success); blinding (judges see only anonymous item ID, category, prompt, completion and rubric); seeded shuffle (seed 661); one fresh request per item.
- Adjudication rule unchanged: agreed label, otherwise the adjudicator's label. Request limits: 300 seconds for the primary judge (default), none for the secondary judge (default), 1,800 seconds for the adjudicator from the start (the deviation 2 setting), four attempts per item.

## Stop rule for client failures (copied from deviations 1-2 and their registered checks)
1. A pass runs once. If interrupted (usage limit, crash), its raw request records are first copied outside the pool; it is resumed only for items that have used fewer than four attempts in total, counted across runs from those snapshots. A verdict arriving after an item's fourth attempt in total is discarded.
2. An item without a primary or secondary verdict after four attempts is missing for that judge; its final label is the other judge's label, flagged. An item without an adjudication after four attempts is missing; every final-panel result is then reported twice, with that item's label taken from the primary and from the secondary judge. If either case occurs, the reporting code is written, tested and disclosed in a deviation note before any result is read; nothing else changes.
3. If a client version or binary changes inside a pass, the whole pass is void, set aside unread for results, and regraded under one version; this is recorded in a deviation note.
4. Provider refusals follow the existing rule (the other judge's label is used and flagged; both refused: excluded from means, counted).

## Outputs fixed now
All under `key-results/p013_repro_fix/beam_judging/`.
1. Success counts (and the full label distribution, defined and refused counts) for every column and for all 8 columns, for {greedy, beam} x {PDF, ASCII} x {full, word cut}; also by category (factual / reasoning / context tracking) for 33M/4L and overall; and for printed spans under each prompt set.
2. Paired contrasts beam minus greedy, for each of {PDF, ASCII} x {full, word cut}, for each column and for all 8 columns. Unit of pairing: the cell (same column, prompt, prompt set and variant). Point estimate: difference in success counts over jointly defined cells, with the counts of cells gained (beam success, greedy not) and lost. Interval: prompt-cluster percentile bootstrap, 95%, 1,000 resamples of the 24 prompts with replacement, seed 661 (all cells of a resampled prompt move together). Test: exact two-sided sign test over prompts on the per-prompt difference (ties dropped).
3. Every count and contrast is reported under the final panel, under each primary judge alone, and with every adjudicated item replaced by the lower and by the upper of the two primary labels (disputed-item sensitivity).
4. Author agreement on printed spans in this session (linear-weighted kappa against the paper's labels, prompt-cluster bootstrap as above); 80-item repeatability (exact agreement and linear-weighted kappa, final panel and each judge); pre-adjudication agreement between the two primary judges.
5. A reconciliation table from logical slots to judged items, judge calls, reused ratings, adjudications, refusals and missing verdicts; and a manifest with client versions, binary hashes, item counts, pool hashes and dates.

## Reading rules (fixed before results)
- Primary contrasts: overall (8 columns) beam minus greedy for {PDF, ASCII} x {full, word cut}, final panel. A contrast is called "beam accepted more often" if the difference is positive and the 95% bootstrap interval excludes zero; "greedy accepted more often" if negative and excludes zero; otherwise "not separated". No multiplicity correction; all four are reported.
- 33M/4L and the other single columns are descriptive (24 cells each); their intervals are reported but not called.
- Each contrast also states whether its sign is the same under both primary judges and both disputed-item bounds.
- Comparisons are only within this session. Greedy counts from the first or third session are not combined with this session's beam counts. Cross-session differences on byte-identical greedy items are not part of this analysis.
- These are LLM-judged, fixed-prompt results under one panel and rubric; they do not establish human judgments.
