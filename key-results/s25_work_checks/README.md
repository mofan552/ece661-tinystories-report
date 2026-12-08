# S25 work checks: own-cutoff groups, story bootstrap, init pairing

Evaluation only, no training, no new model outputs. Post hoc and unregistered: every row carries `status = "post hoc, unregistered"`. The preregistered follow-up analysis keeps validation groups fixed at K = 5,598 (`key-results/p011_retention_curve/preregistration.md`); nothing here replaces it.

Inputs are the existing E3 token-loss caches of 35 runs: the 30 retention runs (five paired seeds 661-665 x {top-K, random} x retention {50%, 75%, 90%}) plus the five full-data runs. Code `tools/aggregate/work_checks.py` at 6809749 (PR #17); Duke jobs 14126503 (35-task CPU extract array) and 14126504 (aggregate, `afterok`). Values are nats per validation target; differences are top-K minus matched random.

## Reconciliation

Per-story sums rebuilt from the caches reproduce `key-results/p011_retention_curve/per_run.csv` at K = 5,598 for all 30 retention runs (15 top-K, 15 random) x 3 metrics: max abs difference 1.1e-7 (`reconciliation.csv`; the job fails above 2e-5). The full-data runs are not in that file; the 50% random minus full-data point estimate below (+0.0093315) matches the published values (`per_run.csv` with `key-results/p006_architecture/e3_overall.csv`) to 3e-8.

## W2: groups at each model's own cutoff

A story is rare-containing at cutoff K if its rarest non-EOS token has zero-based frequency rank >= K (`token_loss.py:79`). Own cutoffs: 5,598 (50%), 8,222 (75%), 12,087 (90%), from `filter_report_r{75,90}.json`. Brackets are paired-t 95% CIs over five seeds (df = 4), pointwise; labels use the project's ±0.03-nat TOST rule (90% interval). Every rare-containing row except the one marked is a meaningful increase.

| Retention | Cutoff | Common-only (stories) | Rare-containing (stories) |
|---|---|---|---|
| 50% | 5,598 (own) | -0.008 [-0.011, -0.004], equivalent (11,448) | +0.248 [0.244, 0.252] (10,542) |
| 75% | 5,598 | -0.006 [-0.008, -0.004], equivalent | +0.076 [0.071, 0.081] |
| 75% | 8,222 (own) | -0.003 [-0.006, -0.001], equivalent (16,959) | +0.155 [0.148, 0.161] (5,031) |
| 90% | 5,598 | -0.004 [-0.007, -0.002], equivalent | +0.019 [0.015, 0.024], equivalent |
| 90% | 12,087 (own) | -0.002 [-0.005, +0.001], equivalent (20,173) | +0.109 [0.099, 0.119] (1,817) |

At every retention's own cutoff, common-only stories are practically equivalent and the gap sits in the stories that contain tokens that model never saw. The band splits make this direct (exact, since group means are target-weighted). For the 90% models, the 8,725 stories whose rarest token ranks in [5,598, 12,087) show -0.0002; the 1,817 stories above 12,087 hold 17.6% of the rare-containing targets at K = 5,598 and contribute 0.176 x 0.109 = +0.019, i.e. the whole fixed-cutoff figure. For the 75% models, the [5,598, 8,222) band shows +0.001 and the [8,222, 12,087) band +0.150.

Within the rare-containing group, the per-target penalty falls with retention, and not only because the story sets shrink (they are nested: rare at 12,087 is a subset of rare at 8,222, which is a subset of rare at 5,598). On the same 1,817 stories it is +0.324 (50%), +0.163 (75%), +0.109 (90%); on the same 5,031 stories +0.301, +0.155, +0.041. Lower-retention models also miss more of the tokens in those stories.

Off-own cutoffs are in `own_k.csv`. Evaluating a model above its own cutoff counts stories with tokens it never saw as common, so common-only rises there: 50% models +0.067 at 8,222 and +0.106 at 12,087; 75% models +0.024 [0.021, 0.027] at 12,087 (inside the ±0.03 bound, but positive). That follows from the grouping and is not a separate finding.

## W2b: story bootstrap

The story bootstrap resamples the 21,990 validation stories with the five trained models fixed (10,000 draws, RNG seed 661; one shared weight vector per draw for all contrasts). The two-stage version also resamples the five training seeds with replacement (RNG seed 662). All 10,000 draws were defined in every row. Selected rows from `bootstrap.csv` (95% intervals):

| Contrast | Point | Story SD | Seed SE | Story bootstrap | Two-stage | Paired t |
|---|---|---|---|---|---|---|
| 50% overall | +0.127 | 0.0015 | 0.0014 | [0.124, 0.129] | [0.123, 0.130] | [0.123, 0.130] |
| 50% common-only (5,598) | -0.008 | 0.0003 | 0.0013 | [-0.008, -0.007] | [-0.010, -0.005] | [-0.011, -0.004] |
| 50% rare-containing (5,598) | +0.248 | 0.0023 | 0.0015 | [0.244, 0.252] | [0.243, 0.253] | [0.244, 0.252] |
| 75% overall | +0.037 | 0.0007 | 0.0012 | [0.036, 0.038] | [0.034, 0.039] | [0.034, 0.040] |
| 90% overall | +0.008 | 0.0004 | 0.0012 | [0.007, 0.009] | [0.006, 0.010] | [0.005, 0.012] |
| 90% common-only (12,087, own) | -0.002 | 0.0002 | 0.0011 | [-0.0026, -0.0019] | [-0.0044, -0.0003] | [-0.0054, +0.0009] |
| 50% random minus full data | +0.009 | 0.0003 | 0.0005 | [0.009, 0.010] | [0.008, 0.010] | [0.008, 0.011] |

Seed SE is the paired-t half-width divided by 2.776. The paired-t intervals in the report hold the validation set fixed, so they leave out story-sampling noise. For the 50% overall and rare-containing contrasts that noise is about as large as the seed noise (story SD 0.0015 and 0.0023 against seed SE 0.0014 and 0.0015), so there the paired-t intervals understate total uncertainty; a rough combined interval is about 1.5x (overall) and 1.8x (rare-containing) as wide, which still leaves both far above 0.03. For every common-only row, story SD is 0.15-0.36 of the seed SE, so story sampling does not threaten the equivalence labels. The two-stage percentile interval over only five seeds is narrower than a t interval by construction (about 0.63x when story noise is negligible), so it is a lower bound on width, not a check on the t interval. At the 90% own cutoff, the common-only bootstrap intervals exclude zero while the paired-t interval does not (p = 0.12); the point estimate is -0.002 and the label stays practically equivalent. No practical label changes among the 16 bootstrap rows: `bootstrap.csv` holds only 95% intervals, so this was checked by widening each row's 90% paired-t interval with the combined SE rather than read off the table (closest case: 90% rare-containing at 5,598 becomes about [0.015, 0.023], still inside ±0.03). Off-own rows such as the 75% common-only +0.024 at 12,087 were not bootstrapped.

## W2c: initialization pairing

`init_hash_summary.csv`: within each seed, the six top-K and random runs at 50/75/90% record one identical `init_weight_sha256`; the five per-seed hashes (taken from the 50% random runs, which together with within-seed equality covers all 30) are all distinct. The r75 and r90 records give `init_hash_source = observed`; the r50 records carry the hash without a source field (older run-record format). The five full-data runs have no recorded hash, so the seed pairing in the random-minus-full row rests on the configured seed, not on a recorded hash.

## Files

`reconciliation.csv`, `own_k.csv`, `bootstrap.csv`, `init_hash.csv`, `init_hash_summary.csv`, `summary.json`. SHA-256 of each file matches the Duke copy in `runs/eval-20261206-work-checks/aggregate/`:

```
a6ed8f0af85b6e77c87389e946e80235f38eaeeffc5315c9883ed4da96f8e3b3  bootstrap.csv
e6bf513df44695f6c3ed27a7963e60ece0ef0c355c48af9193a5a7831a7c021d  init_hash.csv
b5e8e788acc456998357a4c86407eaca631b13ba6931804b1f7f51da91bd39c3  init_hash_summary.csv
dbdf1c9a527a685d7c8aeb357ccb30901eebd3166cab6d78cce30cef86956784  own_k.csv
701a3841d8435a17a9d7c24ef17c061a75105f6bfe7795ca6469459eb96f273c  reconciliation.csv
49b8ad984a37f73c5a19259b9e02a9e7a7fe17d7615ab07964dbf61ad0aaf1e0  summary.json
```

Reproduce (on Duke, from the project root, with the 6809749 snapshot):

```bash
TS_GIT_SHA=6809749e3fa30aa9d603b3ddf46eb338146a786c TS_CODE_DIR=code/6809749 bash code/6809749/code/main/jobs/submit_work_checks.sh "$PWD/runs/<new-run-root>" --apply
```
