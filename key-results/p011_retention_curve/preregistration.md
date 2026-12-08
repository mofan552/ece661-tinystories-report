# Retention-curve follow-up

Designed on 2026-11-16 after the first 35 runs had been analysed. This is a
follow-up, not part of the original prespecified design.

The two targets are 75% and 90% of raw training stories. For each target r,
choose the smallest K retaining at least ceil(raw story count × r) stories
from the cleaned pool, where every non-EOS token has zero-based rank < K.
Ranks use the existing full cleaned-training occurrence counts. Report K,
achieved raw and cleaned retention, and matching residuals. Both targets are
frozen together and both will be reported whatever the result.

Run the unchanged main_ref.yaml configuration for filtered and independently
matched-random data at each target, with seeds 661–665: 2 × 2 × 5 = 20 runs.
Each run ends at 1,000,079,360 tokens (the unchanged 1B nominal budget rounded
to complete batches). Initialization is identical within seed. Controls are
new draws from the full cleaned pool. Family-size and length cells use the same
algorithm as the original subsets, with length edges recomputed for each
cutoff's filtered families. The control random stream is tag-specific, using a
stable SHA-256-derived tag component alongside seed and attempt. The 1% token
tolerance and 20-attempt limit are unchanged; no P007 subset is reused.

The primary contrast at each target is filtered minus matched random in overall
validation NLL (E3 all-story, all-target, all-length marginal), paired by seed.
Use the same independent-story validation targets and context policy as the
original runs. Secondary contrasts use common-only and rare-containing stories
defined by the original K = 5,598, and adjacent paired differences
Δ(r75) − Δ(r50) and Δ(r90) − Δ(r75) for all three NLL measures. Excluded-type
accounting also retains the original rank/count/K definitions.

Report per-seed differences, means, 95% paired-t confidence intervals and 90%
paired-t intervals. Carry over the ±0.03-nat tolerance unchanged: equivalence
requires the entire 90% interval to lie strictly inside it. Apply Holm adjustment
to exactly the two new overall two-sided tests (r75 and r90); equivalence remains
a pointwise TOST decision. Report both outcomes, including inconclusive ones.
There is no new judge-scored generation.

If a run fails, report its run ID, seed, failure and completed token count;
rerun that same configuration and seed once from scratch. Preserve both attempt
records. Never silently drop a seed; unresolved pairs remain pending, without
five-seed inference or an equivalence claim.

The commit that adds this file is recorded as the code version in every run record of this follow-up; no training job is submitted from an earlier commit.
