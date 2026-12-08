# P015 registration: removing excluded tokens from the input context

Registered 2026-12-06, before any real-data scoring for this follow-up. Evaluation only; no training.

## Status and motivation

This analysis is **post hoc relative to the first analysis**: the question arose after the main E3 results (report Table 3, Supplement B.2) and the post hoc localisation in Supplement B.2a had been seen. It is registered here before any checkpoint is scored under the interventions below, and nothing in this file was chosen after looking at intervention results.

Known facts it builds on (stored values, not new results):

- At K = 5,598, in rare-containing validation stories, common targets rise from 1.621 (matched random) to 1.712 (top-K), +0.091 nats/target (`key-results/p007_vocab_filtering/e3_rare_containing_targets.csv`; report `delivery/report/main.tex` line 71).
- Post hoc (B.2a): the top-K minus random gap on common targets is +0.017 [0.012, 0.022] before a story's first excluded token and +0.147 [0.141, 0.154] after it; about 92% [90, 94] of the common-target penalty in these stories comes after it (`key-results/p014_mech_interp/decomposition/means.csv`, class `common_after_outside`, 1,348,160 targets per seed; `delivery/report/supplement.tex` B.2a).

Question: does the presence of excluded-type tokens **in the input context** cause the post-event common-target penalty? The report currently says this localisation "does not identify a causal mechanism". The hypothesis that motivates the test is our inference, not an established fact: the top-K model never saw excluded types during training, so their input representations are poorly trained and may disturb predictions of the common tokens that follow.

## Data, partition and scoring rules (unchanged from E3)

- Policy: `references/eval/e3_groups_v1.yaml` (K = 5,598, EOS = 50256, context 512, independent stories, first token of each story not scored, no invented BOS). Same official validation split, the same frozen group record `runs/e3_groups_v1.json` on Duke and the same sources verified by `tinystories.eval.token_loss.prepare_job`.
- Excluded type: token ID with P007 rank >= K, EOS exempt (this includes the training-unseen types). Common type: rank < K, non-EOS. Common types are never removed or replaced.
- Stories: the E3 `rare_containing` stories (full untruncated story contains a non-EOS token of rank >= K); about 10.5k stories, exact count reported.
- Window W of a story: its first min(L, 512) tokens, exactly the E3 window. Nothing beyond the original window is ever pulled into the input.
- Scored targets: original positions j = 1, ..., |W| - 1 with W[j] a common type. Excluded-type targets and EOS targets are not scored in this follow-up.
- Classes (defined on the original window, identical under all conditions):
  - **before**: no excluded token among W[0..j-1];
  - **after**: at least one excluded token among W[0..j-1] (this reproduces B.2a's `common_after_outside`, whose prior also includes the first context token);
  - after is further split by distance d = j - (position of the latest excluded token before j): **d1_cont** (d = 1 and the target is a word continuation: its decoded text starts with an ASCII letter, no leading space), **d1_other** (d = 1, any other target, e.g. a new word or punctuation), **d2**, **d3_16** (3 <= d <= 16) and **d17p** (d >= 17). B.2a found most of the local gap in the first two targets after the event, so these strata keep that region apart. Rare-containing stories whose first excluded token lies beyond the window contribute only before targets.

## Conditions (input sequence only; targets and their class never change)

- **O (original)**: W unchanged. Recomputed in the same job as the interventions, as a sanity check.
- **P (primary, deletion)**: W_P = W with every excluded-type token deleted, order otherwise kept. Original target j is scored at new position j' = j - (number of excluded tokens in W[0..j-1]), with prefix W_P[0..j'-1]. A target with j' = 0 (every preceding token excluded) has no context; it is dropped from **all** conditions so that O, P and S score the same target set. The number dropped is reported.
- **S (secondary, substitution)**: W_S = W with every excluded-type token replaced by one fixed common token; positions unchanged. Pre-declared rule: token 1517, which decodes to " thing" in the pinned GPT-Neo/GPT-2 tokenizer (checked locally, 2026-12-06). Reason (our judgment): a generic count noun that can stand in for many excluded content words and keeps every position and length identical, complementing P, which shifts positions. The job must assert that 1517 decodes to " thing" and has rank < K; if not, it fails without scoring and this file is amended before any result is read.

- **Q (placebo deletion, secondary)**: to test whether deleting tokens damages top-K and random equally when both models know the deleted types, the same deletion rule is applied to the E3 `common_only` stories with "excluded" replaced by "placebo type" = rank in [K - 500, K - 1] (the rarest common types; both models trained on them). Scored targets there are common types that are not placebo types; classes before_q / after_q are defined relative to the first placebo token; the same drop rule applies; O is recomputed on the same targets.

Because before targets have no excluded token in their prefix, their inputs are identical under O, P and S; their NLL must agree across conditions (check C3).

## Models

8x256 checkpoints, fp32, loaded and scored with the same code path as E3 (`load_model`, `score_batch`):

- top-K (K = 5,598): `exp-20261110-ref-topk-s661` ... `s665`;
- matched random: `exp-20261110-ref-rand-s661` ... `s665`;
- full data (secondary, descriptive): `exp-20261109-ref-s661` ... `s665`.

Each checkpoint must match the weight identity recorded in its E3 manifest. All 15 tasks run on one GPU type, with PyTorch's default fp32 matmul settings (TF32 off), as in E3. Sums are accumulated in float64.

## Statistics

For model m, seed s, condition c and class g, L(m, s, c, g) is the token-weighted mean NLL over all scored targets of class g pooled across stories (as in the report). Gap(s, c, g) = L(topK, s, c, g) - L(random, s, c, g).

**Primary**: DiD_P(s) = Gap(s, O, after) - Gap(s, P, after); report the mean over the five paired seeds and its 95% paired-t CI (df = 4, t = 2.776), as for the report's other contrasts. Single primary statistic; no multiplicity adjustment.

**Primary share**: R_P(s) = DiD_P(s) / Gap(s, O, after), the share of the post-event gap that disappears under P; mean and 95% t CI over seeds (the same per-seed-ratio method as B.2a's 92%).

**Secondary** (pointwise, unadjusted, described as such):

0. Per-model shifts d(m, c, g) = L(m, c, g) - L(m, O, g) with 95% t CIs over seeds, for every arm, condition and class. DiD_P(after) = d(random, P) - d(top-K, P): this shows whether the gap closes because top-K improves when the tokens are gone (active disturbance) or because random loses cues that top-K never could use (cue loss). Both are effects of the tokens' presence in the input; they are reported separately.

1. DiD_S and R_S, the same for S.
2. Gap(s, c, g), DiD_c(g) and (descriptively) the per-seed share DiD_c(g)/Gap(s, O, g), each with CI, for every c in {O, P, S} and g in {before, after, d1 (= d1_cont + d1_other), d1_cont, d1_other, d2, d3_16, d17p, all_common}, plus absolute L for every model. All statistics use the kept targets (after the drop rule); stories with no kept target are skipped in every condition.
3. The whole common-target gap in rare-containing stories (all_common: before and after pooled, the +0.091 analogue, on kept targets) under each condition, and the share of it that disappears under P and S (per-seed ratio, t CI).
4. Gap(s, P, after) - Gap(s, O, before), with CI: does the post-event gap fall to the pre-event level? R_P can exceed 1 if the gap reverses; it is reported as computed.
5. Placebo: after_q is split into the same distance strata as after (relative to the latest placebo token). DiD_Q per stratum and pooled, the per-model shifts under Q, and a reweighted placebo DiD_Q^w = sum over strata of w_P(stratum) * DiD_Q(stratum), where w_P is the share of each stratum among the rare-story after targets (counts are fixed across seeds). DiD_P(after) - DiD_Q^w is always reported (different stories; descriptive). Deletion density (deleted tokens per window, mean) is reported for P and Q.
8. The share of excluded tokens inside windows whose decoded text does not start with a space (word-internal fragments), to show how often S replaces a fragment rather than a whole word.
6. The O gap on the dropped targets (descriptive), so that dropping cannot silently remove a high-gap subset.
7. Full-data model: absolute L per condition and class, and L(random) - L(full) and L(topK) - L(full) per condition (descriptive; shows how much the interventions hurt a model that saw the excluded types).

## Sanity checks (must pass before any interpretation; failures are reported, not hidden)

- **C1 (O vs stored E3)**: per checkpoint, O per-target NLL vs the stored fp16 E3 cache at the same targets: |diff| <= 1e-3 * value + 1e-2 nats for every target (fp16 rounding at these magnitudes), and pooled class means within 1e-4 nats of the cache's means for the same targets.
- **C2 (O vs stored reports)**: for top-K and random, undropped O after means equal `key-results/p014_mech_interp/decomposition/means.csv` `common_after_outside` (count 1,348,160 per seed) within 1e-4 nats; undropped O means over all common targets in rare-containing stories equal `key-results/p007_vocab_filtering/e3_rare_containing_targets.csv` within 1e-4 nats (full-data model included).
- **C3 (before invariance)**: before-class pooled means under P and S equal O within 1e-4 nats, and every before target within 1e-3 nats, for every checkpoint (also before_q under Q).
- **C4**: target counts per class identical across checkpoints and conditions (rare stories and placebo); dropped count reported; undropped counts equal the stored E3 / B.2a counts (C2).
- **C5 (structure, asserted for every story at run time)**: W_P and W_Q contain no deleted-type token (including position 0) and equal W with those tokens removed, order kept; j' = j - (number of deleted-type tokens in W[0..j-1]) and W_P[j'] = W[j] (W_Q likewise) for every kept target, so each kept target's prefix is exactly its original prefix without those tokens; W_S has the same length as W, equals W at every non-excluded position and equals 1517 at every excluded position. A violation stops the job.
- C1 is evaluated on kept and dropped targets, for rare stories and the placebo stories; C2 per seed wherever the stored file has per-seed values.

## Pre-declared reading

The reading uses the 95% CIs, not only point estimates (as the report does for its margins). Let [a, b] be the CI of R_P and [l, u] the CI of DiD_P(after).

- **Supported** (most of the post-event gap is due to excluded tokens being present in the input): l > 0 and a >= 2/3.
- **At least partial**: l > 0, a >= 1/3 and a < 2/3 <= b (the CI straddles 2/3).
- **Partial**: l > 0, a >= 1/3 and b < 2/3.
- **Not supported** (the gap persists without the excluded tokens; it points to the content of these stories or to how the top-K model learned the remaining common tokens): u <= 0 (including a clearly negative DiD_P), or b < 1/3.
- **Unresolved**: anything else (e.g. l <= 0 < u, or a < 1/3 <= b).
- Sub-reading, whenever l > 0 and the reading is not "not supported": let A_P(s) = -d(s, top-K, P, after) / DiD_P(s, after), the share of the gap closure that comes from top-K improving (it can fall outside [0, 1]); with its 95% t CI [p, q]: **mainly active disturbance** if p >= 2/3; **mainly cue loss** (random loses information the tokens carry) if q <= 1/3; otherwise **mixed**. The CIs of d(top-K) and d(random) are reported alongside.
- S uses the same rules as a secondary reading. S keeps positions and inserts a fixed common word; P deletes and shifts positions. Neither separates the token's identity from the information it carries; agreement between them makes the result less dependent on one way of editing the input, and disagreement is reported as such.
- If the reweighted placebo DiD_Q^w has a 95% CI lying above 0 (top-K is hurt less by deletion than random even when both know the deleted types, which would inflate DiD_P), the reading is qualified and DiD_P - DiD_Q^w is reported next to it. A placebo CI below 0 would make DiD_P conservative and is reported without qualification.

## Caveats stated in advance

- Deletion makes sentences less grammatical and removes content for both models. The DiD assumes this damage is the same for top-K and random on the NLL scale; the placebo Q tests this on different stories and different (common) types, and the full-data model shows its size; neither proves equality here.
- Deleting or replacing an excluded token that is the stem of a multi-token word also breaks the continuation that follows; the d1_cont stratum isolates these targets.
- P shifts the positions of later targets; S keeps positions but inserts an odd word. Neither is a clean "the token never existed" counterfactual: the rest of each story was still written around the excluded word.
- These are 8x256 models at one cutoff; the result does not generalise beyond them.
- Even a large R_P shows only that removing the tokens removes the gap in these models; it does not identify which internal computation is disturbed.

## Execution

- Code: a committed SHA rsynced to Duke (`/cluster/storage/userid/ece661_tinystories/code/<sha>`); run root `/cluster/storage/userid/ece661_tinystories/runs/eval-20261206-p015-input-masking` (RUN_TAG); one SLURM array task per checkpoint (15) on the least-queued GPU type among a5000/a6000/rtx_pro_6000, then a CPU aggregation with `afterok`. Restart-safe: a completed checkpoint with the same identity is skipped.
- Results pulled back to `key-results/p015_input_masking/` with a manifest (job IDs, GPU type, SHA, input hashes).
- Changes to this file after the first result is seen are dated amendments appended below; the original text is not edited.

## Revision before any run (2026-12-06)

The first draft (same date) was reviewed for design flaws by an independent reviewer before any real-data scoring. Adopted: per-model shifts and the active-disturbance / cue-loss sub-reading; the placebo deletion Q; distance strata replacing adjacent / non-adjacent; CI-based reading with an "unresolved" class; check C5, the per-target C3 bound, C1 on dropped targets, a single GPU type and float64 sums; the gap on dropped targets and Gap(P, after) - Gap(O, before). No result of this follow-up existed when these changes were made. A second review round of the revised text (same reviewer, same day, still before any run) led to: per-stratum DiD and shares, the CI-based "at least partial" class and the narrower "not supported", the A_P sub-reading, the distance-stratified and reweighted placebo, the extended C5, and the statements of scope for kept targets and skipped stories.

## Amendments

(none)
