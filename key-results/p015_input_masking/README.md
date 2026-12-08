# P015: removing excluded tokens from the input context

Evaluation only, no training. Post hoc relative to the first analysis; registered before any run (`preregistration.md`, committed in e26841c). Five paired seeds, 8x256 models, K = 5,598, rare-containing validation stories (10,542 stories, first 512 tokens). Code `tools/mech_interp/input_masking.py` at e26841c; Duke jobs 14115959 (15 x a5000) and 14115960 (aggregate). Losses, gaps and shifts are nats/target; shares are ratios. Brackets are 95% paired-t CIs over five seeds (df = 4), pointwise and not multiplicity-adjusted; only DiD_P(after) and its share are primary.

## Headline

Common targets after a story's first excluded token, top-K minus matched random:

| Input | Gap | Change from original (DiD) | Share of gap removed |
|---|---|---|---|
| O, original | +0.147 [0.141, 0.154] | | |
| P, excluded tokens deleted (primary) | +0.021 [0.018, 0.025] | +0.126 [0.121, 0.130] | 85% [84, 87] |
| S, excluded tokens replaced by " thing" | +0.028 [0.022, 0.034] | +0.119 [0.115, 0.124] | 81% [77, 85] |

Before the first excluded token the gap is +0.017 [0.012, 0.022] under every condition (inputs identical). Under P the post-event gap is +0.004 [0.001, 0.007] above that pre-event level; under S, +0.011 [0.007, 0.015]. Over all common targets in these stories (the report's +0.091), the gap falls to +0.020 under P (share removed 78% [75, 82]) and +0.023 under S (74% [70, 79]).

Pre-declared reading: **supported** for both P and S (DiD CI above 0, share CI lower bound >= 2/3).

## How the gap closes (registered sub-reading: mainly cue loss; it differs by distance)

| Change in after-target NLL vs O | top-K | random | full data |
|---|---|---|---|
| P (deletion) | +0.073 [0.070, 0.076] | +0.199 [0.197, 0.201] | +0.201 [0.199, 0.202] |
| S (substitution) | -0.019 [-0.024, -0.015] | +0.100 [0.098, 0.102] | +0.102 [0.098, 0.106] |

Pooled over all after targets, removing the excluded tokens hurts the models trained on those types (random and full data, almost identically) far more than it hurts top-K; the share of the closure due to top-K improving is -58% [-63, -54] under P and 16% [13, 19] under S. By the registered rule both sub-readings are **mainly cue loss**. This pooled figure mixes two patterns, shown below by distance from the latest excluded token (post hoc description of registered per-stratum shifts; no new rule applied):

| Stratum (after targets/seed) | top-K under P | random under P | top-K under S | random under S |
|---|---|---|---|---|
| d = 1 (25,042) | +5.88 [5.74, 6.01] | +9.02 [8.97, 9.07] | +0.66 [0.55, 0.77] | +3.46 [3.36, 3.56] |
| d = 2 (24,375) | +0.067 [0.041, 0.093] | +0.814 [0.799, 0.829] | +0.072 [0.028, 0.116] | +0.817 [0.776, 0.858] |
| d = 3-16 (292,291) | -0.056 [-0.064, -0.048] | +0.077 [0.074, 0.079] | -0.043 [-0.051, -0.034] | +0.090 [0.084, 0.095] |
| d >= 17 (1,006,421) | -0.034 [-0.037, -0.030] | +0.000 [-0.000, 0.001] | -0.032 [-0.035, -0.028] | +0.002 [0.001, 0.003] |

Within one or two tokens of an excluded token, deleting or replacing it damages every model heavily, random more than top-K, consistent with information that random uses and top-K cannot (cue loss); this editing damage is large enough to mask any active disturbance there, so the split at d <= 2 is not identified. From three tokens on, top-K improves when the tokens are removed; at d >= 17 random is essentially unchanged and the whole closure (did_P +0.034) matches top-K's improvement (-0.034): there the excluded tokens actively disturb top-K's predictions. Measured as gap mass (count x gap under O), d <= 2 and d >= 3 carry roughly equal parts of the post-event gap (about 47% and 53%). Shared editing damage enters each model's shift (it cancels only in the DiD), so the pooled active share understates top-K's improvement; as a benchmark, placebo deletion shifts both models by about +0.004 at d >= 17.

## Placebo (equal-damage check)

Deleting the rarest common types (ranks K-500..K-1) from 11,448 common-only stories raises after-target NLL about equally for top-K (+0.170 [0.169, 0.172]) and random (+0.171 [0.170, 0.173]); reweighted placebo DiD +0.001 [-0.002, 0.003], so the registered qualification does not apply. DiD_P minus reweighted placebo DiD: +0.125 [0.121, 0.129]. Limits: the placebo deletes far fewer tokens (0.21 vs 2.55 per window), and its strata do not all agree (d1_cont_q -0.80 [-1.26, -0.34], 221 targets; d2_q +0.046 [0.034, 0.057]; d3_16_q and d >= 17 near 0), so it supports equal damage on average, mainly for the far strata, rather than in every stratum.

## Where the gap sits (distance from the latest excluded token)

| Stratum | Targets/seed | Gap O | Gap P | Share removed by P |
|---|---|---|---|---|
| d = 1, word continuation | 2,983 | 8.10 | 0.96 | 88% |
| d = 1, other | 22,059 | 2.14 | -0.46 | 122% |
| d = 2 | 24,375 | 0.91 | 0.17 | 82% |
| d = 3-16 | 292,291 | 0.18 | 0.04 | 75% |
| d >= 17 | 1,006,421 | 0.053 | 0.019 | 64% |

The per-target effect is largest right after the excluded token but extends far beyond it (d >= 17 carries 1.0M of the 1.35M after targets). At d = 1 (other) the gap reverses under P (-0.46 [-0.55, -0.38]) but not under S (-0.02 [-0.15, 0.10]), which accounts for most of the small difference between DiD_P and DiD_S. 30.0% of the excluded tokens in the windows (8,079 of 26,896) are word-internal fragments (no leading space), so S often replaces part of a word.

## Sanity checks (all passed; `sanity.json`)

- C1: recomputed O losses match the stored E3 fp16 cache for every checkpoint and every target, kept or dropped (max difference 0.0078 nats, within the registered per-target tolerance); class means over kept targets within 6.2e-5. Class means over the few dropped targets alone (2-23 per cell, 1.5-9.6 nats) differ by up to 8.0e-4 (placebo: 5.4e-4), consistent with fp16 rounding of the cache; the gate applied to those cells was the per-target tolerance.
- C2: undropped O means equal B.2a's `common_after_outside` (1,348,160 targets/seed; top-K and random, 10 checkpoints) and E3's rare-story common means (2,387,964 targets/seed; all 15 checkpoints); largest difference 7.0e-8 nats.
- C3: before-target NLL identical across O, P, S (max per-target difference 1.9e-6); same for the placebo under Q.
- C4: counts identical across all 15 checkpoints. C5 is a run-time assertion (not in `sanity.json`); every job completed, so it held for every story. Dropped: 31 targets/seed in rare stories (no context left after deletion; O gap on them +2.96, negligible weight) and 2/seed in the placebo.

## Caveats

Deletion and substitution change the text for both models; the placebo supports equal damage only for common types in other stories. The rest of each story was still written around the excluded word. 8x256 models, one cutoff. The result says most of the post-event gap is carried by the excluded tokens' presence in the input. Two contributions are visible: information the other models use near the token (cue loss) and disturbance of top-K's predictions further on (active disturbance); their relative size near the token is not identified, and the registered pooled sub-reading ("mainly cue loss") should be read with that limit. It does not identify the internal computation.

## Files

`preregistration.md`, `aggregate.json` (headline, readings), `contrasts.csv` (all registered contrasts with per-seed values), `per_seed_means.csv`, `sanity.json`, `scores/<model>/score.json`, `manifest.json` (jobs, GPU, SHA, checkpoint identities, file hashes), `remote_sha256.txt`.
