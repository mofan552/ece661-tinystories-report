# P012 judged cohort

> Compare grades only within that cohort, including paper/new-prompt breakdowns, never against historical judge versions.

Estimator: Dual-judge primary. Contrasts are descriptive, within-cohort only, not registered as a decision.

Reference completions matched byte-for-byte: E1 270; C9 750.
The same reference text was graded in the first grading session and the second grading session.
The comparison records labels and scores; it does not attribute a cause.
C9 session comparisons use jointly scored matched items; per-session five-seed means retain the published replicate-to-prompt-to-run estimator.
Overlap train in Table 2 is train_original_v1; train_cleaned is reported separately.
Published reference checks: passed for E1, C9, overlap and absent n-grams.

First grading session: resolved reference successes paper 7, new 7; adjudicated items 56.
Second grading session: resolved reference successes paper 14, new 13; adjudicated items 57.

## cohort_e1_per_run

Full table: [cohort_e1_per_run.csv](cohort_e1_per_run.csv).

| model | configuration | panel | category | metric | estimator | condition | seed | family | task | value | successes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| exp-20261109-ref-s661 | 8x256 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | ref | 661 | ours | e1 | 0 | 0 |
| exp-20261109-ref-s661 | 8x256 | new | factual | e1/new/factual/success_rate | Dual-judge primary | ref | 661 | ours | e1 | 0.1 | 1 |
| exp-20261109-ref-s661 | 8x256 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | ref | 661 | ours | e1 | 0 | 0 |
| exp-20261109-ref-s661 | 8x256 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | ref | 661 | ours | e1 | 0.16666667 | 1 |
| exp-20261109-ref-s661 | 8x256 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | ref | 661 | ours | e1 | 0.22222222 | 2 |
| exp-20261109-ref-s661 | 8x256 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | ref | 661 | ours | e1 | 0 | 0 |
| exp-20261109-ref-s662 | 8x256 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | ref | 662 | ours | e1 | 0.1 | 1 |
| exp-20261109-ref-s662 | 8x256 | new | factual | e1/new/factual/success_rate | Dual-judge primary | ref | 662 | ours | e1 | 0 | 0 |
| exp-20261109-ref-s662 | 8x256 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | ref | 662 | ours | e1 | 0.1 | 1 |
| exp-20261109-ref-s662 | 8x256 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | ref | 662 | ours | e1 | 0 | 0 |
| exp-20261109-ref-s662 | 8x256 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | ref | 662 | ours | e1 | 0.11111111 | 1 |
| exp-20261109-ref-s662 | 8x256 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | ref | 662 | ours | e1 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | ref | 663 | ours | e1 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | new | factual | e1/new/factual/success_rate | Dual-judge primary | ref | 663 | ours | e1 | 0.1 | 1 |
| exp-20261109-ref-s663 | 8x256 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | ref | 663 | ours | e1 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | ref | 663 | ours | e1 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | ref | 663 | ours | e1 | 0.22222222 | 2 |
| exp-20261109-ref-s663 | 8x256 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | ref | 663 | ours | e1 | 0.11111111 | 1 |
| exp-20261109-ref-s664 | 8x256 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | ref | 664 | ours | e1 | 0 | 0 |
| exp-20261109-ref-s664 | 8x256 | new | factual | e1/new/factual/success_rate | Dual-judge primary | ref | 664 | ours | e1 | 0.3 | 3 |
| exp-20261109-ref-s664 | 8x256 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | ref | 664 | ours | e1 | 0.1 | 1 |
| exp-20261109-ref-s664 | 8x256 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | ref | 664 | ours | e1 | 0.16666667 | 1 |
| exp-20261109-ref-s664 | 8x256 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | ref | 664 | ours | e1 | 0.22222222 | 2 |
| exp-20261109-ref-s664 | 8x256 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | ref | 664 | ours | e1 | 0.11111111 | 1 |
| exp-20261109-ref-s665 | 8x256 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | ref | 665 | ours | e1 | 0.2 | 2 |
| exp-20261109-ref-s665 | 8x256 | new | factual | e1/new/factual/success_rate | Dual-judge primary | ref | 665 | ours | e1 | 0.2 | 2 |
| exp-20261109-ref-s665 | 8x256 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | ref | 665 | ours | e1 | 0.1 | 1 |
| exp-20261109-ref-s665 | 8x256 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | ref | 665 | ours | e1 | 0 | 0 |
| exp-20261109-ref-s665 | 8x256 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | ref | 665 | ours | e1 | 0.33333333 | 3 |
| exp-20261109-ref-s665 | 8x256 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | ref | 665 | ours | e1 | 0 | 0 |
| exp-20261116-deep_backbone-s661 | 14x192 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | deep_backbone | 661 | ours | e1 | 0.1 | 1 |
| exp-20261116-deep_backbone-s661 | 14x192 | new | factual | e1/new/factual/success_rate | Dual-judge primary | deep_backbone | 661 | ours | e1 | 0.2 | 2 |
| exp-20261116-deep_backbone-s661 | 14x192 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | deep_backbone | 661 | ours | e1 | 0 | 0 |
| exp-20261116-deep_backbone-s661 | 14x192 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | deep_backbone | 661 | ours | e1 | 0.16666667 | 1 |
| exp-20261116-deep_backbone-s661 | 14x192 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | deep_backbone | 661 | ours | e1 | 0.33333333 | 3 |
| exp-20261116-deep_backbone-s661 | 14x192 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | deep_backbone | 661 | ours | e1 | 0.11111111 | 1 |
| exp-20261116-deep_backbone-s662 | 14x192 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | deep_backbone | 662 | ours | e1 | 0 | 0 |
| exp-20261116-deep_backbone-s662 | 14x192 | new | factual | e1/new/factual/success_rate | Dual-judge primary | deep_backbone | 662 | ours | e1 | 0 | 0 |
| exp-20261116-deep_backbone-s662 | 14x192 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | deep_backbone | 662 | ours | e1 | 0.1 | 1 |
| exp-20261116-deep_backbone-s662 | 14x192 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | deep_backbone | 662 | ours | e1 | 0 | 0 |
| exp-20261116-deep_backbone-s662 | 14x192 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | deep_backbone | 662 | ours | e1 | 0.11111111 | 1 |
| exp-20261116-deep_backbone-s662 | 14x192 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | deep_backbone | 662 | ours | e1 | 0 | 0 |
| exp-20261116-deep_backbone-s663 | 14x192 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | deep_backbone | 663 | ours | e1 | 0.2 | 2 |
| exp-20261116-deep_backbone-s663 | 14x192 | new | factual | e1/new/factual/success_rate | Dual-judge primary | deep_backbone | 663 | ours | e1 | 0.2 | 2 |
| exp-20261116-deep_backbone-s663 | 14x192 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | deep_backbone | 663 | ours | e1 | 0 | 0 |
| exp-20261116-deep_backbone-s663 | 14x192 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | deep_backbone | 663 | ours | e1 | 0 | 0 |
| exp-20261116-deep_backbone-s663 | 14x192 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | deep_backbone | 663 | ours | e1 | 0.11111111 | 1 |
| exp-20261116-deep_backbone-s663 | 14x192 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | deep_backbone | 663 | ours | e1 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | deep_backbone | 664 | ours | e1 | 0.2 | 2 |
| exp-20261116-deep_backbone-s664 | 14x192 | new | factual | e1/new/factual/success_rate | Dual-judge primary | deep_backbone | 664 | ours | e1 | 0.1 | 1 |
| exp-20261116-deep_backbone-s664 | 14x192 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | deep_backbone | 664 | ours | e1 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | deep_backbone | 664 | ours | e1 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | deep_backbone | 664 | ours | e1 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | deep_backbone | 664 | ours | e1 | 0 | 0 |
| exp-20261116-deep_backbone-s665 | 14x192 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | deep_backbone | 665 | ours | e1 | 0.1 | 1 |
| exp-20261116-deep_backbone-s665 | 14x192 | new | factual | e1/new/factual/success_rate | Dual-judge primary | deep_backbone | 665 | ours | e1 | 0.2 | 2 |
| exp-20261116-deep_backbone-s665 | 14x192 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | deep_backbone | 665 | ours | e1 | 0 | 0 |
| exp-20261116-deep_backbone-s665 | 14x192 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | deep_backbone | 665 | ours | e1 | 0 | 0 |
| exp-20261116-deep_backbone-s665 | 14x192 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | deep_backbone | 665 | ours | e1 | 0.11111111 | 1 |
| exp-20261116-deep_backbone-s665 | 14x192 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | deep_backbone | 665 | ours | e1 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | shallow_backbone | 661 | ours | e1 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | new | factual | e1/new/factual/success_rate | Dual-judge primary | shallow_backbone | 661 | ours | e1 | 0.3 | 3 |
| exp-20261116-shallow_backbone-s661 | 4x368 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | shallow_backbone | 661 | ours | e1 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | shallow_backbone | 661 | ours | e1 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | shallow_backbone | 661 | ours | e1 | 0.22222222 | 2 |
| exp-20261116-shallow_backbone-s661 | 4x368 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | shallow_backbone | 661 | ours | e1 | 0.11111111 | 1 |
| exp-20261116-shallow_backbone-s662 | 4x368 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | shallow_backbone | 662 | ours | e1 | 0.1 | 1 |
| exp-20261116-shallow_backbone-s662 | 4x368 | new | factual | e1/new/factual/success_rate | Dual-judge primary | shallow_backbone | 662 | ours | e1 | 0.2 | 2 |
| exp-20261116-shallow_backbone-s662 | 4x368 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | shallow_backbone | 662 | ours | e1 | 0.1 | 1 |
| exp-20261116-shallow_backbone-s662 | 4x368 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | shallow_backbone | 662 | ours | e1 | 0 | 0 |
| exp-20261116-shallow_backbone-s662 | 4x368 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | shallow_backbone | 662 | ours | e1 | 0.22222222 | 2 |
| exp-20261116-shallow_backbone-s662 | 4x368 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | shallow_backbone | 662 | ours | e1 | 0.11111111 | 1 |
| exp-20261116-shallow_backbone-s663 | 4x368 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | shallow_backbone | 663 | ours | e1 | 0 | 0 |
| exp-20261116-shallow_backbone-s663 | 4x368 | new | factual | e1/new/factual/success_rate | Dual-judge primary | shallow_backbone | 663 | ours | e1 | 0.1 | 1 |
| exp-20261116-shallow_backbone-s663 | 4x368 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | shallow_backbone | 663 | ours | e1 | 0 | 0 |
| exp-20261116-shallow_backbone-s663 | 4x368 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | shallow_backbone | 663 | ours | e1 | 0 | 0 |
| exp-20261116-shallow_backbone-s663 | 4x368 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | shallow_backbone | 663 | ours | e1 | 0.33333333 | 3 |
| exp-20261116-shallow_backbone-s663 | 4x368 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | shallow_backbone | 663 | ours | e1 | 0 | 0 |
| exp-20261116-shallow_backbone-s664 | 4x368 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | shallow_backbone | 664 | ours | e1 | 0.1 | 1 |
| exp-20261116-shallow_backbone-s664 | 4x368 | new | factual | e1/new/factual/success_rate | Dual-judge primary | shallow_backbone | 664 | ours | e1 | 0.2 | 2 |
| exp-20261116-shallow_backbone-s664 | 4x368 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | shallow_backbone | 664 | ours | e1 | 0 | 0 |
| exp-20261116-shallow_backbone-s664 | 4x368 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | shallow_backbone | 664 | ours | e1 | 0 | 0 |
| exp-20261116-shallow_backbone-s664 | 4x368 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | shallow_backbone | 664 | ours | e1 | 0.22222222 | 2 |
| exp-20261116-shallow_backbone-s664 | 4x368 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | shallow_backbone | 664 | ours | e1 | 0.22222222 | 2 |
| exp-20261116-shallow_backbone-s665 | 4x368 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | shallow_backbone | 665 | ours | e1 | 0 | 0 |
| exp-20261116-shallow_backbone-s665 | 4x368 | new | factual | e1/new/factual/success_rate | Dual-judge primary | shallow_backbone | 665 | ours | e1 | 0.3 | 3 |
| exp-20261116-shallow_backbone-s665 | 4x368 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | shallow_backbone | 665 | ours | e1 | 0 | 0 |
| exp-20261116-shallow_backbone-s665 | 4x368 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | shallow_backbone | 665 | ours | e1 | 0.16666667 | 1 |
| exp-20261116-shallow_backbone-s665 | 4x368 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | shallow_backbone | 665 | ours | e1 | 0.22222222 | 2 |
| exp-20261116-shallow_backbone-s665 | 4x368 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | shallow_backbone | 665 | ours | e1 | 0.33333333 | 3 |

| model | configuration | panel | category | metric | estimator | scored_count | item_count | refused_count | prompt_count | n_checkpoints | truncation_rate |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| exp-20261109-ref-s661 | 8x256 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.8 |
| exp-20261109-ref-s661 | 8x256 | new | factual | e1/new/factual/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.6 |
| exp-20261109-ref-s661 | 8x256 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.6 |
| exp-20261109-ref-s661 | 8x256 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | 6 | 6 | 0 | 6 | 1 | 1 |
| exp-20261109-ref-s661 | 8x256 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | 9 | 9 | 0 | 9 | 1 | 0.66666667 |
| exp-20261109-ref-s661 | 8x256 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | 9 | 9 | 0 | 9 | 1 | 0.77777778 |
| exp-20261109-ref-s662 | 8x256 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.5 |
| exp-20261109-ref-s662 | 8x256 | new | factual | e1/new/factual/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.7 |
| exp-20261109-ref-s662 | 8x256 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.7 |
| exp-20261109-ref-s662 | 8x256 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | 6 | 6 | 0 | 6 | 1 | 0.83333333 |
| exp-20261109-ref-s662 | 8x256 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | 9 | 9 | 0 | 9 | 1 | 0.88888889 |
| exp-20261109-ref-s662 | 8x256 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | 9 | 9 | 0 | 9 | 1 | 0.88888889 |
| exp-20261109-ref-s663 | 8x256 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.7 |
| exp-20261109-ref-s663 | 8x256 | new | factual | e1/new/factual/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.6 |
| exp-20261109-ref-s663 | 8x256 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.5 |
| exp-20261109-ref-s663 | 8x256 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | 6 | 6 | 0 | 6 | 1 | 0.66666667 |
| exp-20261109-ref-s663 | 8x256 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | 9 | 9 | 0 | 9 | 1 | 1 |
| exp-20261109-ref-s663 | 8x256 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | 9 | 9 | 0 | 9 | 1 | 0.88888889 |
| exp-20261109-ref-s664 | 8x256 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.7 |
| exp-20261109-ref-s664 | 8x256 | new | factual | e1/new/factual/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.4 |
| exp-20261109-ref-s664 | 8x256 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.7 |
| exp-20261109-ref-s664 | 8x256 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | 6 | 6 | 0 | 6 | 1 | 0.66666667 |
| exp-20261109-ref-s664 | 8x256 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | 9 | 9 | 0 | 9 | 1 | 0.88888889 |
| exp-20261109-ref-s664 | 8x256 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | 9 | 9 | 0 | 9 | 1 | 0.66666667 |
| exp-20261109-ref-s665 | 8x256 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.5 |
| exp-20261109-ref-s665 | 8x256 | new | factual | e1/new/factual/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.4 |
| exp-20261109-ref-s665 | 8x256 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.6 |
| exp-20261109-ref-s665 | 8x256 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | 6 | 6 | 0 | 6 | 1 | 0.83333333 |
| exp-20261109-ref-s665 | 8x256 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | 9 | 9 | 0 | 9 | 1 | 0.77777778 |
| exp-20261109-ref-s665 | 8x256 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | 9 | 9 | 0 | 9 | 1 | 1 |
| exp-20261116-deep_backbone-s661 | 14x192 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.8 |
| exp-20261116-deep_backbone-s661 | 14x192 | new | factual | e1/new/factual/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.8 |
| exp-20261116-deep_backbone-s661 | 14x192 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.6 |
| exp-20261116-deep_backbone-s661 | 14x192 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | 6 | 6 | 0 | 6 | 1 | 0.66666667 |
| exp-20261116-deep_backbone-s661 | 14x192 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | 9 | 9 | 0 | 9 | 1 | 1 |
| exp-20261116-deep_backbone-s661 | 14x192 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | 9 | 9 | 0 | 9 | 1 | 0.77777778 |
| exp-20261116-deep_backbone-s662 | 14x192 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.5 |
| exp-20261116-deep_backbone-s662 | 14x192 | new | factual | e1/new/factual/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.5 |
| exp-20261116-deep_backbone-s662 | 14x192 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.9 |
| exp-20261116-deep_backbone-s662 | 14x192 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | 6 | 6 | 0 | 6 | 1 | 0.83333333 |
| exp-20261116-deep_backbone-s662 | 14x192 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | 9 | 9 | 0 | 9 | 1 | 0.66666667 |
| exp-20261116-deep_backbone-s662 | 14x192 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | 9 | 9 | 0 | 9 | 1 | 1 |
| exp-20261116-deep_backbone-s663 | 14x192 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.7 |
| exp-20261116-deep_backbone-s663 | 14x192 | new | factual | e1/new/factual/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.5 |
| exp-20261116-deep_backbone-s663 | 14x192 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.7 |
| exp-20261116-deep_backbone-s663 | 14x192 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | 6 | 6 | 0 | 6 | 1 | 0.83333333 |
| exp-20261116-deep_backbone-s663 | 14x192 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | 9 | 9 | 0 | 9 | 1 | 0.88888889 |
| exp-20261116-deep_backbone-s663 | 14x192 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | 9 | 9 | 0 | 9 | 1 | 0.88888889 |
| exp-20261116-deep_backbone-s664 | 14x192 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.8 |
| exp-20261116-deep_backbone-s664 | 14x192 | new | factual | e1/new/factual/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.4 |
| exp-20261116-deep_backbone-s664 | 14x192 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.8 |
| exp-20261116-deep_backbone-s664 | 14x192 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | 6 | 6 | 0 | 6 | 1 | 1 |
| exp-20261116-deep_backbone-s664 | 14x192 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | 9 | 9 | 0 | 9 | 1 | 1 |
| exp-20261116-deep_backbone-s664 | 14x192 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | 9 | 9 | 0 | 9 | 1 | 0.88888889 |
| exp-20261116-deep_backbone-s665 | 14x192 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.8 |
| exp-20261116-deep_backbone-s665 | 14x192 | new | factual | e1/new/factual/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.6 |
| exp-20261116-deep_backbone-s665 | 14x192 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.8 |
| exp-20261116-deep_backbone-s665 | 14x192 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | 6 | 6 | 0 | 6 | 1 | 0.83333333 |
| exp-20261116-deep_backbone-s665 | 14x192 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | 9 | 9 | 0 | 9 | 1 | 0.88888889 |
| exp-20261116-deep_backbone-s665 | 14x192 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | 9 | 9 | 0 | 9 | 1 | 0.88888889 |
| exp-20261116-shallow_backbone-s661 | 4x368 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.7 |
| exp-20261116-shallow_backbone-s661 | 4x368 | new | factual | e1/new/factual/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.2 |
| exp-20261116-shallow_backbone-s661 | 4x368 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.8 |
| exp-20261116-shallow_backbone-s661 | 4x368 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | 6 | 6 | 0 | 6 | 1 | 0.83333333 |
| exp-20261116-shallow_backbone-s661 | 4x368 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | 9 | 9 | 0 | 9 | 1 | 0.77777778 |
| exp-20261116-shallow_backbone-s661 | 4x368 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | 9 | 9 | 0 | 9 | 1 | 1 |
| exp-20261116-shallow_backbone-s662 | 4x368 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.8 |
| exp-20261116-shallow_backbone-s662 | 4x368 | new | factual | e1/new/factual/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.4 |
| exp-20261116-shallow_backbone-s662 | 4x368 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.6 |
| exp-20261116-shallow_backbone-s662 | 4x368 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | 6 | 6 | 0 | 6 | 1 | 0.5 |
| exp-20261116-shallow_backbone-s662 | 4x368 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | 9 | 9 | 0 | 9 | 1 | 0.66666667 |
| exp-20261116-shallow_backbone-s662 | 4x368 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | 9 | 9 | 0 | 9 | 1 | 0.88888889 |
| exp-20261116-shallow_backbone-s663 | 4x368 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.7 |
| exp-20261116-shallow_backbone-s663 | 4x368 | new | factual | e1/new/factual/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.3 |
| exp-20261116-shallow_backbone-s663 | 4x368 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.6 |
| exp-20261116-shallow_backbone-s663 | 4x368 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | 6 | 6 | 0 | 6 | 1 | 0.83333333 |
| exp-20261116-shallow_backbone-s663 | 4x368 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | 9 | 9 | 0 | 9 | 1 | 0.77777778 |
| exp-20261116-shallow_backbone-s663 | 4x368 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | 9 | 9 | 0 | 9 | 1 | 0.88888889 |
| exp-20261116-shallow_backbone-s664 | 4x368 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.7 |
| exp-20261116-shallow_backbone-s664 | 4x368 | new | factual | e1/new/factual/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.5 |
| exp-20261116-shallow_backbone-s664 | 4x368 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.7 |
| exp-20261116-shallow_backbone-s664 | 4x368 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | 6 | 6 | 0 | 6 | 1 | 0.66666667 |
| exp-20261116-shallow_backbone-s664 | 4x368 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | 9 | 9 | 0 | 9 | 1 | 0.66666667 |
| exp-20261116-shallow_backbone-s664 | 4x368 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | 9 | 9 | 0 | 9 | 1 | 1 |
| exp-20261116-shallow_backbone-s665 | 4x368 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.7 |
| exp-20261116-shallow_backbone-s665 | 4x368 | new | factual | e1/new/factual/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.5 |
| exp-20261116-shallow_backbone-s665 | 4x368 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | 10 | 10 | 0 | 10 | 1 | 0.7 |
| exp-20261116-shallow_backbone-s665 | 4x368 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | 6 | 6 | 0 | 6 | 1 | 0.83333333 |
| exp-20261116-shallow_backbone-s665 | 4x368 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | 9 | 9 | 0 | 9 | 1 | 0.88888889 |
| exp-20261116-shallow_backbone-s665 | 4x368 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | 9 | 9 | 0 | 9 | 1 | 0.77777778 |

| model | configuration | panel | category | metric | estimator | repetition_rate | one_judge_refused_count | both_judges_refused_count | adjudicator_refused_count | partial | failure |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| exp-20261109-ref-s661 | 8x256 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | 0.082216742 | 0 | 0 | 0 | 5 | 5 |
| exp-20261109-ref-s661 | 8x256 | new | factual | e1/new/factual/success_rate | Dual-judge primary | 0.0666165 | 0 | 0 | 0 | 5 | 4 |
| exp-20261109-ref-s661 | 8x256 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | 0.064902176 | 0 | 0 | 0 | 4 | 6 |
| exp-20261109-ref-s661 | 8x256 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | 0.055721076 | 0 | 0 | 0 | 1 | 4 |
| exp-20261109-ref-s661 | 8x256 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | 0.045067187 | 0 | 0 | 0 | 1 | 6 |
| exp-20261109-ref-s661 | 8x256 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | 0.087306836 | 0 | 0 | 0 | 4 | 5 |
| exp-20261109-ref-s662 | 8x256 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | 0.10635638 | 0 | 0 | 0 | 2 | 7 |
| exp-20261109-ref-s662 | 8x256 | new | factual | e1/new/factual/success_rate | Dual-judge primary | 0.04196045 | 0 | 0 | 0 | 5 | 5 |
| exp-20261109-ref-s662 | 8x256 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | 0.030359572 | 0 | 0 | 0 | 4 | 5 |
| exp-20261109-ref-s662 | 8x256 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | 0.037246079 | 0 | 0 | 0 | 0 | 6 |
| exp-20261109-ref-s662 | 8x256 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | 0.040194788 | 0 | 0 | 0 | 3 | 5 |
| exp-20261109-ref-s662 | 8x256 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | 0.086727263 | 0 | 0 | 0 | 1 | 8 |
| exp-20261109-ref-s663 | 8x256 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | 0.054509054 | 0 | 0 | 0 | 6 | 4 |
| exp-20261109-ref-s663 | 8x256 | new | factual | e1/new/factual/success_rate | Dual-judge primary | 0.037468272 | 0 | 0 | 0 | 4 | 5 |
| exp-20261109-ref-s663 | 8x256 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | 0.098614319 | 0 | 0 | 0 | 3 | 7 |
| exp-20261109-ref-s663 | 8x256 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | 0.018426943 | 0 | 0 | 0 | 1 | 5 |
| exp-20261109-ref-s663 | 8x256 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | 0.081016946 | 0 | 0 | 0 | 2 | 5 |
| exp-20261109-ref-s663 | 8x256 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | 0.13799619 | 0 | 0 | 0 | 2 | 6 |
| exp-20261109-ref-s664 | 8x256 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | 0.054569521 | 0 | 0 | 0 | 5 | 5 |
| exp-20261109-ref-s664 | 8x256 | new | factual | e1/new/factual/success_rate | Dual-judge primary | 0.021881595 | 0 | 0 | 0 | 3 | 4 |
| exp-20261109-ref-s664 | 8x256 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | 0.059720052 | 0 | 0 | 0 | 3 | 6 |
| exp-20261109-ref-s664 | 8x256 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | 0.033154122 | 0 | 0 | 0 | 1 | 4 |
| exp-20261109-ref-s664 | 8x256 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | 0.11452089 | 0 | 0 | 0 | 2 | 5 |
| exp-20261109-ref-s664 | 8x256 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | 0.067325461 | 0 | 0 | 0 | 2 | 6 |
| exp-20261109-ref-s665 | 8x256 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | 0.047512977 | 0 | 0 | 0 | 2 | 6 |
| exp-20261109-ref-s665 | 8x256 | new | factual | e1/new/factual/success_rate | Dual-judge primary | 0.03636493 | 0 | 0 | 0 | 1 | 7 |
| exp-20261109-ref-s665 | 8x256 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | 0.063193122 | 0 | 0 | 0 | 3 | 6 |
| exp-20261109-ref-s665 | 8x256 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | 0.10216312 | 0 | 0 | 0 | 2 | 4 |
| exp-20261109-ref-s665 | 8x256 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | 0.046296525 | 0 | 0 | 0 | 2 | 4 |
| exp-20261109-ref-s665 | 8x256 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | 0.0808741 | 0 | 0 | 0 | 3 | 6 |
| exp-20261116-deep_backbone-s661 | 14x192 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | 0.12120246 | 0 | 0 | 0 | 3 | 6 |
| exp-20261116-deep_backbone-s661 | 14x192 | new | factual | e1/new/factual/success_rate | Dual-judge primary | 0.13431999 | 0 | 0 | 0 | 3 | 5 |
| exp-20261116-deep_backbone-s661 | 14x192 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | 0.050416667 | 0 | 0 | 0 | 5 | 5 |
| exp-20261116-deep_backbone-s661 | 14x192 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | 0.055442511 | 0 | 0 | 0 | 0 | 5 |
| exp-20261116-deep_backbone-s661 | 14x192 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | 0.047425331 | 0 | 0 | 0 | 1 | 5 |
| exp-20261116-deep_backbone-s661 | 14x192 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | 0.10507945 | 0 | 0 | 0 | 1 | 7 |
| exp-20261116-deep_backbone-s662 | 14x192 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | 0.035215333 | 0 | 0 | 0 | 3 | 7 |
| exp-20261116-deep_backbone-s662 | 14x192 | new | factual | e1/new/factual/success_rate | Dual-judge primary | 0.050656037 | 0 | 0 | 0 | 6 | 4 |
| exp-20261116-deep_backbone-s662 | 14x192 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | 0.077351879 | 0 | 0 | 0 | 3 | 6 |
| exp-20261116-deep_backbone-s662 | 14x192 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | 0.062377414 | 0 | 0 | 0 | 1 | 5 |
| exp-20261116-deep_backbone-s662 | 14x192 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | 0.029606336 | 0 | 0 | 0 | 1 | 7 |
| exp-20261116-deep_backbone-s662 | 14x192 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | 0.044394054 | 0 | 0 | 0 | 2 | 7 |
| exp-20261116-deep_backbone-s663 | 14x192 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | 0.11210165 | 0 | 0 | 0 | 3 | 5 |
| exp-20261116-deep_backbone-s663 | 14x192 | new | factual | e1/new/factual/success_rate | Dual-judge primary | 0.055676985 | 0 | 0 | 0 | 4 | 4 |
| exp-20261116-deep_backbone-s663 | 14x192 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | 0.039351119 | 0 | 0 | 0 | 4 | 6 |
| exp-20261116-deep_backbone-s663 | 14x192 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | 0.069503872 | 0 | 0 | 0 | 0 | 6 |
| exp-20261116-deep_backbone-s663 | 14x192 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | 0.11670106 | 0 | 0 | 0 | 3 | 5 |
| exp-20261116-deep_backbone-s663 | 14x192 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | 0.085125945 | 0 | 0 | 0 | 1 | 8 |
| exp-20261116-deep_backbone-s664 | 14x192 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | 0.042335344 | 0 | 0 | 0 | 5 | 3 |
| exp-20261116-deep_backbone-s664 | 14x192 | new | factual | e1/new/factual/success_rate | Dual-judge primary | 0.066827083 | 0 | 0 | 0 | 3 | 6 |
| exp-20261116-deep_backbone-s664 | 14x192 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | 0.11767207 | 0 | 0 | 0 | 4 | 6 |
| exp-20261116-deep_backbone-s664 | 14x192 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | 0.037496817 | 0 | 0 | 0 | 0 | 6 |
| exp-20261116-deep_backbone-s664 | 14x192 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | 0.13227002 | 0 | 0 | 0 | 1 | 8 |
| exp-20261116-deep_backbone-s664 | 14x192 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | 0.057188161 | 0 | 0 | 0 | 0 | 9 |
| exp-20261116-deep_backbone-s665 | 14x192 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | 0.13606483 | 0 | 0 | 0 | 5 | 4 |
| exp-20261116-deep_backbone-s665 | 14x192 | new | factual | e1/new/factual/success_rate | Dual-judge primary | 0.092957731 | 0 | 0 | 0 | 3 | 5 |
| exp-20261116-deep_backbone-s665 | 14x192 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | 0.053869197 | 0 | 0 | 0 | 4 | 6 |
| exp-20261116-deep_backbone-s665 | 14x192 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | 0.039994696 | 0 | 0 | 0 | 1 | 5 |
| exp-20261116-deep_backbone-s665 | 14x192 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | 0.13527681 | 0 | 0 | 0 | 1 | 7 |
| exp-20261116-deep_backbone-s665 | 14x192 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | 0.12576734 | 0 | 0 | 0 | 2 | 7 |
| exp-20261116-shallow_backbone-s661 | 4x368 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | 0.069383896 | 0 | 0 | 0 | 4 | 6 |
| exp-20261116-shallow_backbone-s661 | 4x368 | new | factual | e1/new/factual/success_rate | Dual-judge primary | 0.053190019 | 0 | 0 | 0 | 2 | 5 |
| exp-20261116-shallow_backbone-s661 | 4x368 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | 0.075595942 | 0 | 0 | 0 | 4 | 6 |
| exp-20261116-shallow_backbone-s661 | 4x368 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | 0.044164981 | 0 | 0 | 0 | 1 | 5 |
| exp-20261116-shallow_backbone-s661 | 4x368 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | 0.034620971 | 0 | 0 | 0 | 0 | 7 |
| exp-20261116-shallow_backbone-s661 | 4x368 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | 0.084440797 | 0 | 0 | 0 | 2 | 6 |
| exp-20261116-shallow_backbone-s662 | 4x368 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | 0.020194743 | 0 | 0 | 0 | 5 | 4 |
| exp-20261116-shallow_backbone-s662 | 4x368 | new | factual | e1/new/factual/success_rate | Dual-judge primary | 0.13095669 | 0 | 0 | 0 | 5 | 3 |
| exp-20261116-shallow_backbone-s662 | 4x368 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | 0.066710145 | 0 | 0 | 0 | 4 | 5 |
| exp-20261116-shallow_backbone-s662 | 4x368 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | 0.02979798 | 0 | 0 | 0 | 1 | 5 |
| exp-20261116-shallow_backbone-s662 | 4x368 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | 0.065971683 | 0 | 0 | 0 | 2 | 5 |
| exp-20261116-shallow_backbone-s662 | 4x368 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | 0.0399492 | 0 | 0 | 0 | 2 | 6 |
| exp-20261116-shallow_backbone-s663 | 4x368 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | 0.10259944 | 0 | 0 | 0 | 5 | 5 |
| exp-20261116-shallow_backbone-s663 | 4x368 | new | factual | e1/new/factual/success_rate | Dual-judge primary | 0.046054483 | 0 | 0 | 0 | 4 | 5 |
| exp-20261116-shallow_backbone-s663 | 4x368 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | 0.047135621 | 0 | 0 | 0 | 5 | 5 |
| exp-20261116-shallow_backbone-s663 | 4x368 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | 0.022606707 | 0 | 0 | 0 | 0 | 6 |
| exp-20261116-shallow_backbone-s663 | 4x368 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | 0.022433405 | 0 | 0 | 0 | 2 | 4 |
| exp-20261116-shallow_backbone-s663 | 4x368 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | 0.10973165 | 0 | 0 | 0 | 1 | 8 |
| exp-20261116-shallow_backbone-s664 | 4x368 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | 0.092605822 | 0 | 0 | 0 | 4 | 5 |
| exp-20261116-shallow_backbone-s664 | 4x368 | new | factual | e1/new/factual/success_rate | Dual-judge primary | 0.013599738 | 0 | 0 | 0 | 4 | 4 |
| exp-20261116-shallow_backbone-s664 | 4x368 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | 0.067841079 | 0 | 0 | 0 | 4 | 6 |
| exp-20261116-shallow_backbone-s664 | 4x368 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | 0.02535497 | 0 | 0 | 0 | 1 | 5 |
| exp-20261116-shallow_backbone-s664 | 4x368 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | 0.04872416 | 0 | 0 | 0 | 0 | 7 |
| exp-20261116-shallow_backbone-s664 | 4x368 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | 0.065522491 | 0 | 0 | 0 | 2 | 5 |
| exp-20261116-shallow_backbone-s665 | 4x368 | new | context_tracking | e1/new/context_tracking/success_rate | Dual-judge primary | 0.073675547 | 0 | 0 | 0 | 4 | 6 |
| exp-20261116-shallow_backbone-s665 | 4x368 | new | factual | e1/new/factual/success_rate | Dual-judge primary | 0.028072671 | 0 | 0 | 0 | 4 | 3 |
| exp-20261116-shallow_backbone-s665 | 4x368 | new | reasoning | e1/new/reasoning/success_rate | Dual-judge primary | 0.068920793 | 0 | 0 | 0 | 3 | 7 |
| exp-20261116-shallow_backbone-s665 | 4x368 | paper | context_tracking | e1/paper/context_tracking/success_rate | Dual-judge primary | 0.01923919 | 0 | 0 | 0 | 2 | 3 |
| exp-20261116-shallow_backbone-s665 | 4x368 | paper | factual | e1/paper/factual/success_rate | Dual-judge primary | 0.035883697 | 0 | 0 | 0 | 2 | 5 |
| exp-20261116-shallow_backbone-s665 | 4x368 | paper | reasoning | e1/paper/reasoning/success_rate | Dual-judge primary | 0.089259286 | 0 | 0 | 0 | 0 | 6 |


## cohort_e1_summary

Full table: [cohort_e1_summary.csv](cohort_e1_summary.csv).

| configuration | panel | metric | denominator | n | expected_n | seed_661 | seed_662 | seed_663 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 14x192 | all | successes | 54 | 5 | 5 | 8 | 2 | 5 |
| 14x192 | new | successes | 30 | 5 | 5 | 3 | 1 | 4 |
| 14x192 | paper | successes | 24 | 5 | 5 | 5 | 1 | 1 |
| 4x368 | all | successes | 54 | 5 | 5 | 6 | 7 | 4 |
| 4x368 | new | successes | 30 | 5 | 5 | 3 | 4 | 1 |
| 4x368 | paper | successes | 24 | 5 | 5 | 3 | 3 | 3 |
| 8x256 | all | successes | 54 | 5 | 5 | 4 | 3 | 4 |
| 8x256 | new | successes | 30 | 5 | 5 | 1 | 2 | 1 |
| 8x256 | paper | successes | 24 | 5 | 5 | 3 | 1 | 3 |

| configuration | panel | metric | seed_664 | seed_665 | status | mean | sd | min |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 14x192 | all | successes | 3 | 4 | complete | 4.4 | 2.3021729 | 2 |
| 14x192 | new | successes | 3 | 3 | complete | 2.8 | 1.0954451 | 1 |
| 14x192 | paper | successes | 0 | 1 | complete | 1.6 | 1.9493589 | 0 |
| 4x368 | all | successes | 7 | 9 | complete | 6.6 | 1.8165902 | 4 |
| 4x368 | new | successes | 3 | 3 | complete | 2.8 | 1.0954451 | 1 |
| 4x368 | paper | successes | 4 | 6 | complete | 3.8 | 1.3038405 | 3 |
| 8x256 | all | successes | 8 | 8 | complete | 5.4 | 2.4083189 | 3 |
| 8x256 | new | successes | 4 | 5 | complete | 2.6 | 1.8165902 | 1 |
| 8x256 | paper | successes | 4 | 3 | complete | 2.8 | 1.0954451 | 1 |

| configuration | panel | metric | max | range |
| --- | --- | --- | --- | --- |
| 14x192 | all | successes | 8 | 6 |
| 14x192 | new | successes | 4 | 3 |
| 14x192 | paper | successes | 5 | 5 |
| 4x368 | all | successes | 9 | 5 |
| 4x368 | new | successes | 4 | 3 |
| 4x368 | paper | successes | 6 | 3 |
| 8x256 | all | successes | 8 | 5 |
| 8x256 | new | successes | 5 | 4 |
| 8x256 | paper | successes | 4 | 3 |


## cohort_c9_per_run

Full table: [cohort_c9_per_run.csv](cohort_c9_per_run.csv).

| model | configuration | panel | category | metric | estimator | condition | seed | family | task | value | prompt_count |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| exp-20261109-ref-s661 | 8x256 | all | all | c9/all/all/grammar | Dual-judge primary | ref | 661 | ours | c9 | 5.1533333 | 50 |
| exp-20261109-ref-s661 | 8x256 | all | all | c9/all/all/creativity | Dual-judge primary | ref | 661 | ours | c9 | 3.7533333 | 50 |
| exp-20261109-ref-s661 | 8x256 | all | all | c9/all/all/consistency | Dual-judge primary | ref | 661 | ours | c9 | 3.76 | 50 |
| exp-20261109-ref-s661 | 8x256 | all | all | c9/all/all/plot_coherence | Dual-judge primary | ref | 661 | ours | c9 | 2.87 | 50 |
| exp-20261109-ref-s662 | 8x256 | all | all | c9/all/all/grammar | Dual-judge primary | ref | 662 | ours | c9 | 5.0366667 | 50 |
| exp-20261109-ref-s662 | 8x256 | all | all | c9/all/all/creativity | Dual-judge primary | ref | 662 | ours | c9 | 3.6366667 | 50 |
| exp-20261109-ref-s662 | 8x256 | all | all | c9/all/all/consistency | Dual-judge primary | ref | 662 | ours | c9 | 3.6833333 | 50 |
| exp-20261109-ref-s662 | 8x256 | all | all | c9/all/all/plot_coherence | Dual-judge primary | ref | 662 | ours | c9 | 2.79 | 50 |
| exp-20261109-ref-s663 | 8x256 | all | all | c9/all/all/grammar | Dual-judge primary | ref | 663 | ours | c9 | 5.1366667 | 50 |
| exp-20261109-ref-s663 | 8x256 | all | all | c9/all/all/creativity | Dual-judge primary | ref | 663 | ours | c9 | 3.6 | 50 |
| exp-20261109-ref-s663 | 8x256 | all | all | c9/all/all/consistency | Dual-judge primary | ref | 663 | ours | c9 | 3.7833333 | 50 |
| exp-20261109-ref-s663 | 8x256 | all | all | c9/all/all/plot_coherence | Dual-judge primary | ref | 663 | ours | c9 | 2.9066667 | 50 |
| exp-20261109-ref-s664 | 8x256 | all | all | c9/all/all/grammar | Dual-judge primary | ref | 664 | ours | c9 | 5.1833333 | 50 |
| exp-20261109-ref-s664 | 8x256 | all | all | c9/all/all/creativity | Dual-judge primary | ref | 664 | ours | c9 | 3.6866667 | 50 |
| exp-20261109-ref-s664 | 8x256 | all | all | c9/all/all/consistency | Dual-judge primary | ref | 664 | ours | c9 | 3.84 | 50 |
| exp-20261109-ref-s664 | 8x256 | all | all | c9/all/all/plot_coherence | Dual-judge primary | ref | 664 | ours | c9 | 2.9366667 | 50 |
| exp-20261109-ref-s665 | 8x256 | all | all | c9/all/all/grammar | Dual-judge primary | ref | 665 | ours | c9 | 5.3 | 50 |
| exp-20261109-ref-s665 | 8x256 | all | all | c9/all/all/creativity | Dual-judge primary | ref | 665 | ours | c9 | 3.7066667 | 50 |
| exp-20261109-ref-s665 | 8x256 | all | all | c9/all/all/consistency | Dual-judge primary | ref | 665 | ours | c9 | 3.7966667 | 50 |
| exp-20261109-ref-s665 | 8x256 | all | all | c9/all/all/plot_coherence | Dual-judge primary | ref | 665 | ours | c9 | 2.9266667 | 50 |
| exp-20261116-deep_backbone-s661 | 14x192 | all | all | c9/all/all/grammar | Dual-judge primary | deep_backbone | 661 | ours | c9 | 5.07 | 50 |
| exp-20261116-deep_backbone-s661 | 14x192 | all | all | c9/all/all/creativity | Dual-judge primary | deep_backbone | 661 | ours | c9 | 3.6166667 | 50 |
| exp-20261116-deep_backbone-s661 | 14x192 | all | all | c9/all/all/consistency | Dual-judge primary | deep_backbone | 661 | ours | c9 | 3.6 | 50 |
| exp-20261116-deep_backbone-s661 | 14x192 | all | all | c9/all/all/plot_coherence | Dual-judge primary | deep_backbone | 661 | ours | c9 | 2.7533333 | 50 |
| exp-20261116-deep_backbone-s662 | 14x192 | all | all | c9/all/all/grammar | Dual-judge primary | deep_backbone | 662 | ours | c9 | 4.96 | 50 |
| exp-20261116-deep_backbone-s662 | 14x192 | all | all | c9/all/all/creativity | Dual-judge primary | deep_backbone | 662 | ours | c9 | 3.62 | 50 |
| exp-20261116-deep_backbone-s662 | 14x192 | all | all | c9/all/all/consistency | Dual-judge primary | deep_backbone | 662 | ours | c9 | 3.55 | 50 |
| exp-20261116-deep_backbone-s662 | 14x192 | all | all | c9/all/all/plot_coherence | Dual-judge primary | deep_backbone | 662 | ours | c9 | 2.7133333 | 50 |
| exp-20261116-deep_backbone-s663 | 14x192 | all | all | c9/all/all/grammar | Dual-judge primary | deep_backbone | 663 | ours | c9 | 4.9233333 | 50 |
| exp-20261116-deep_backbone-s663 | 14x192 | all | all | c9/all/all/creativity | Dual-judge primary | deep_backbone | 663 | ours | c9 | 3.53 | 50 |
| exp-20261116-deep_backbone-s663 | 14x192 | all | all | c9/all/all/consistency | Dual-judge primary | deep_backbone | 663 | ours | c9 | 3.43 | 50 |
| exp-20261116-deep_backbone-s663 | 14x192 | all | all | c9/all/all/plot_coherence | Dual-judge primary | deep_backbone | 663 | ours | c9 | 2.5633333 | 50 |
| exp-20261116-deep_backbone-s664 | 14x192 | all | all | c9/all/all/grammar | Dual-judge primary | deep_backbone | 664 | ours | c9 | 4.9333333 | 50 |
| exp-20261116-deep_backbone-s664 | 14x192 | all | all | c9/all/all/creativity | Dual-judge primary | deep_backbone | 664 | ours | c9 | 3.6 | 50 |
| exp-20261116-deep_backbone-s664 | 14x192 | all | all | c9/all/all/consistency | Dual-judge primary | deep_backbone | 664 | ours | c9 | 3.5633333 | 50 |
| exp-20261116-deep_backbone-s664 | 14x192 | all | all | c9/all/all/plot_coherence | Dual-judge primary | deep_backbone | 664 | ours | c9 | 2.7033333 | 50 |
| exp-20261116-deep_backbone-s665 | 14x192 | all | all | c9/all/all/grammar | Dual-judge primary | deep_backbone | 665 | ours | c9 | 5.0266667 | 50 |
| exp-20261116-deep_backbone-s665 | 14x192 | all | all | c9/all/all/creativity | Dual-judge primary | deep_backbone | 665 | ours | c9 | 3.6166667 | 50 |
| exp-20261116-deep_backbone-s665 | 14x192 | all | all | c9/all/all/consistency | Dual-judge primary | deep_backbone | 665 | ours | c9 | 3.5766667 | 50 |
| exp-20261116-deep_backbone-s665 | 14x192 | all | all | c9/all/all/plot_coherence | Dual-judge primary | deep_backbone | 665 | ours | c9 | 2.76 | 50 |
| exp-20261116-shallow_backbone-s661 | 4x368 | all | all | c9/all/all/grammar | Dual-judge primary | shallow_backbone | 661 | ours | c9 | 5.3966667 | 50 |
| exp-20261116-shallow_backbone-s661 | 4x368 | all | all | c9/all/all/creativity | Dual-judge primary | shallow_backbone | 661 | ours | c9 | 3.7633333 | 50 |
| exp-20261116-shallow_backbone-s661 | 4x368 | all | all | c9/all/all/consistency | Dual-judge primary | shallow_backbone | 661 | ours | c9 | 3.86 | 50 |
| exp-20261116-shallow_backbone-s661 | 4x368 | all | all | c9/all/all/plot_coherence | Dual-judge primary | shallow_backbone | 661 | ours | c9 | 2.9833333 | 50 |
| exp-20261116-shallow_backbone-s662 | 4x368 | all | all | c9/all/all/grammar | Dual-judge primary | shallow_backbone | 662 | ours | c9 | 5.1833333 | 50 |
| exp-20261116-shallow_backbone-s662 | 4x368 | all | all | c9/all/all/creativity | Dual-judge primary | shallow_backbone | 662 | ours | c9 | 3.75 | 50 |
| exp-20261116-shallow_backbone-s662 | 4x368 | all | all | c9/all/all/consistency | Dual-judge primary | shallow_backbone | 662 | ours | c9 | 3.8166667 | 50 |
| exp-20261116-shallow_backbone-s662 | 4x368 | all | all | c9/all/all/plot_coherence | Dual-judge primary | shallow_backbone | 662 | ours | c9 | 2.9333333 | 50 |
| exp-20261116-shallow_backbone-s663 | 4x368 | all | all | c9/all/all/grammar | Dual-judge primary | shallow_backbone | 663 | ours | c9 | 5.49 | 50 |
| exp-20261116-shallow_backbone-s663 | 4x368 | all | all | c9/all/all/creativity | Dual-judge primary | shallow_backbone | 663 | ours | c9 | 3.6966667 | 50 |
| exp-20261116-shallow_backbone-s663 | 4x368 | all | all | c9/all/all/consistency | Dual-judge primary | shallow_backbone | 663 | ours | c9 | 3.8933333 | 50 |
| exp-20261116-shallow_backbone-s663 | 4x368 | all | all | c9/all/all/plot_coherence | Dual-judge primary | shallow_backbone | 663 | ours | c9 | 3.0233333 | 50 |
| exp-20261116-shallow_backbone-s664 | 4x368 | all | all | c9/all/all/grammar | Dual-judge primary | shallow_backbone | 664 | ours | c9 | 5.4466667 | 50 |
| exp-20261116-shallow_backbone-s664 | 4x368 | all | all | c9/all/all/creativity | Dual-judge primary | shallow_backbone | 664 | ours | c9 | 3.76 | 50 |
| exp-20261116-shallow_backbone-s664 | 4x368 | all | all | c9/all/all/consistency | Dual-judge primary | shallow_backbone | 664 | ours | c9 | 3.8533333 | 50 |
| exp-20261116-shallow_backbone-s664 | 4x368 | all | all | c9/all/all/plot_coherence | Dual-judge primary | shallow_backbone | 664 | ours | c9 | 3.0433333 | 50 |
| exp-20261116-shallow_backbone-s665 | 4x368 | all | all | c9/all/all/grammar | Dual-judge primary | shallow_backbone | 665 | ours | c9 | 5.1233333 | 50 |
| exp-20261116-shallow_backbone-s665 | 4x368 | all | all | c9/all/all/creativity | Dual-judge primary | shallow_backbone | 665 | ours | c9 | 3.62 | 50 |
| exp-20261116-shallow_backbone-s665 | 4x368 | all | all | c9/all/all/consistency | Dual-judge primary | shallow_backbone | 665 | ours | c9 | 3.8133333 | 50 |
| exp-20261116-shallow_backbone-s665 | 4x368 | all | all | c9/all/all/plot_coherence | Dual-judge primary | shallow_backbone | 665 | ours | c9 | 2.8866667 | 50 |

| model | configuration | panel | category | metric | estimator | scored_count | item_count | refused_count | n_checkpoints | truncation_rate | repetition_rate |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| exp-20261109-ref-s661 | 8x256 | all | all | c9/all/all/grammar | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.0083705854 |
| exp-20261109-ref-s661 | 8x256 | all | all | c9/all/all/creativity | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.0083705854 |
| exp-20261109-ref-s661 | 8x256 | all | all | c9/all/all/consistency | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.0083705854 |
| exp-20261109-ref-s661 | 8x256 | all | all | c9/all/all/plot_coherence | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.0083705854 |
| exp-20261109-ref-s662 | 8x256 | all | all | c9/all/all/grammar | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.0095633828 |
| exp-20261109-ref-s662 | 8x256 | all | all | c9/all/all/creativity | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.0095633828 |
| exp-20261109-ref-s662 | 8x256 | all | all | c9/all/all/consistency | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.0095633828 |
| exp-20261109-ref-s662 | 8x256 | all | all | c9/all/all/plot_coherence | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.0095633828 |
| exp-20261109-ref-s663 | 8x256 | all | all | c9/all/all/grammar | Dual-judge primary | 150 | 150 | 0 | 1 | 0.0066666667 | 0.011454957 |
| exp-20261109-ref-s663 | 8x256 | all | all | c9/all/all/creativity | Dual-judge primary | 150 | 150 | 0 | 1 | 0.0066666667 | 0.011454957 |
| exp-20261109-ref-s663 | 8x256 | all | all | c9/all/all/consistency | Dual-judge primary | 150 | 150 | 0 | 1 | 0.0066666667 | 0.011454957 |
| exp-20261109-ref-s663 | 8x256 | all | all | c9/all/all/plot_coherence | Dual-judge primary | 150 | 150 | 0 | 1 | 0.0066666667 | 0.011454957 |
| exp-20261109-ref-s664 | 8x256 | all | all | c9/all/all/grammar | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.0098432497 |
| exp-20261109-ref-s664 | 8x256 | all | all | c9/all/all/creativity | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.0098432497 |
| exp-20261109-ref-s664 | 8x256 | all | all | c9/all/all/consistency | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.0098432497 |
| exp-20261109-ref-s664 | 8x256 | all | all | c9/all/all/plot_coherence | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.0098432497 |
| exp-20261109-ref-s665 | 8x256 | all | all | c9/all/all/grammar | Dual-judge primary | 150 | 150 | 0 | 1 | 0.013333333 | 0.0059094859 |
| exp-20261109-ref-s665 | 8x256 | all | all | c9/all/all/creativity | Dual-judge primary | 150 | 150 | 0 | 1 | 0.013333333 | 0.0059094859 |
| exp-20261109-ref-s665 | 8x256 | all | all | c9/all/all/consistency | Dual-judge primary | 150 | 150 | 0 | 1 | 0.013333333 | 0.0059094859 |
| exp-20261109-ref-s665 | 8x256 | all | all | c9/all/all/plot_coherence | Dual-judge primary | 150 | 150 | 0 | 1 | 0.013333333 | 0.0059094859 |
| exp-20261116-deep_backbone-s661 | 14x192 | all | all | c9/all/all/grammar | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.0087361636 |
| exp-20261116-deep_backbone-s661 | 14x192 | all | all | c9/all/all/creativity | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.0087361636 |
| exp-20261116-deep_backbone-s661 | 14x192 | all | all | c9/all/all/consistency | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.0087361636 |
| exp-20261116-deep_backbone-s661 | 14x192 | all | all | c9/all/all/plot_coherence | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.0087361636 |
| exp-20261116-deep_backbone-s662 | 14x192 | all | all | c9/all/all/grammar | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.0084952502 |
| exp-20261116-deep_backbone-s662 | 14x192 | all | all | c9/all/all/creativity | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.0084952502 |
| exp-20261116-deep_backbone-s662 | 14x192 | all | all | c9/all/all/consistency | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.0084952502 |
| exp-20261116-deep_backbone-s662 | 14x192 | all | all | c9/all/all/plot_coherence | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.0084952502 |
| exp-20261116-deep_backbone-s663 | 14x192 | all | all | c9/all/all/grammar | Dual-judge primary | 150 | 150 | 0 | 1 | 0.0066666667 | 0.0084995442 |
| exp-20261116-deep_backbone-s663 | 14x192 | all | all | c9/all/all/creativity | Dual-judge primary | 150 | 150 | 0 | 1 | 0.0066666667 | 0.0084995442 |
| exp-20261116-deep_backbone-s663 | 14x192 | all | all | c9/all/all/consistency | Dual-judge primary | 150 | 150 | 0 | 1 | 0.0066666667 | 0.0084995442 |
| exp-20261116-deep_backbone-s663 | 14x192 | all | all | c9/all/all/plot_coherence | Dual-judge primary | 150 | 150 | 0 | 1 | 0.0066666667 | 0.0084995442 |
| exp-20261116-deep_backbone-s664 | 14x192 | all | all | c9/all/all/grammar | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.0090490712 |
| exp-20261116-deep_backbone-s664 | 14x192 | all | all | c9/all/all/creativity | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.0090490712 |
| exp-20261116-deep_backbone-s664 | 14x192 | all | all | c9/all/all/consistency | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.0090490712 |
| exp-20261116-deep_backbone-s664 | 14x192 | all | all | c9/all/all/plot_coherence | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.0090490712 |
| exp-20261116-deep_backbone-s665 | 14x192 | all | all | c9/all/all/grammar | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.0074169935 |
| exp-20261116-deep_backbone-s665 | 14x192 | all | all | c9/all/all/creativity | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.0074169935 |
| exp-20261116-deep_backbone-s665 | 14x192 | all | all | c9/all/all/consistency | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.0074169935 |
| exp-20261116-deep_backbone-s665 | 14x192 | all | all | c9/all/all/plot_coherence | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.0074169935 |
| exp-20261116-shallow_backbone-s661 | 4x368 | all | all | c9/all/all/grammar | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.0096378687 |
| exp-20261116-shallow_backbone-s661 | 4x368 | all | all | c9/all/all/creativity | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.0096378687 |
| exp-20261116-shallow_backbone-s661 | 4x368 | all | all | c9/all/all/consistency | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.0096378687 |
| exp-20261116-shallow_backbone-s661 | 4x368 | all | all | c9/all/all/plot_coherence | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.0096378687 |
| exp-20261116-shallow_backbone-s662 | 4x368 | all | all | c9/all/all/grammar | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.0091695811 |
| exp-20261116-shallow_backbone-s662 | 4x368 | all | all | c9/all/all/creativity | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.0091695811 |
| exp-20261116-shallow_backbone-s662 | 4x368 | all | all | c9/all/all/consistency | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.0091695811 |
| exp-20261116-shallow_backbone-s662 | 4x368 | all | all | c9/all/all/plot_coherence | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.0091695811 |
| exp-20261116-shallow_backbone-s663 | 4x368 | all | all | c9/all/all/grammar | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.010940114 |
| exp-20261116-shallow_backbone-s663 | 4x368 | all | all | c9/all/all/creativity | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.010940114 |
| exp-20261116-shallow_backbone-s663 | 4x368 | all | all | c9/all/all/consistency | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.010940114 |
| exp-20261116-shallow_backbone-s663 | 4x368 | all | all | c9/all/all/plot_coherence | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.010940114 |
| exp-20261116-shallow_backbone-s664 | 4x368 | all | all | c9/all/all/grammar | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.0085200419 |
| exp-20261116-shallow_backbone-s664 | 4x368 | all | all | c9/all/all/creativity | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.0085200419 |
| exp-20261116-shallow_backbone-s664 | 4x368 | all | all | c9/all/all/consistency | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.0085200419 |
| exp-20261116-shallow_backbone-s664 | 4x368 | all | all | c9/all/all/plot_coherence | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.0085200419 |
| exp-20261116-shallow_backbone-s665 | 4x368 | all | all | c9/all/all/grammar | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.0073954368 |
| exp-20261116-shallow_backbone-s665 | 4x368 | all | all | c9/all/all/creativity | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.0073954368 |
| exp-20261116-shallow_backbone-s665 | 4x368 | all | all | c9/all/all/consistency | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.0073954368 |
| exp-20261116-shallow_backbone-s665 | 4x368 | all | all | c9/all/all/plot_coherence | Dual-judge primary | 150 | 150 | 0 | 1 | 0 | 0.0073954368 |

| model | configuration | panel | category | metric | estimator | one_judge_refused_count | both_judges_refused_count | adjudicator_refused_count |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| exp-20261109-ref-s661 | 8x256 | all | all | c9/all/all/grammar | Dual-judge primary | 3 | 0 | 0 |
| exp-20261109-ref-s661 | 8x256 | all | all | c9/all/all/creativity | Dual-judge primary | 3 | 0 | 0 |
| exp-20261109-ref-s661 | 8x256 | all | all | c9/all/all/consistency | Dual-judge primary | 3 | 0 | 0 |
| exp-20261109-ref-s661 | 8x256 | all | all | c9/all/all/plot_coherence | Dual-judge primary | 3 | 0 | 0 |
| exp-20261109-ref-s662 | 8x256 | all | all | c9/all/all/grammar | Dual-judge primary | 1 | 0 | 0 |
| exp-20261109-ref-s662 | 8x256 | all | all | c9/all/all/creativity | Dual-judge primary | 1 | 0 | 0 |
| exp-20261109-ref-s662 | 8x256 | all | all | c9/all/all/consistency | Dual-judge primary | 1 | 0 | 0 |
| exp-20261109-ref-s662 | 8x256 | all | all | c9/all/all/plot_coherence | Dual-judge primary | 1 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | all | all | c9/all/all/grammar | Dual-judge primary | 3 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | all | all | c9/all/all/creativity | Dual-judge primary | 3 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | all | all | c9/all/all/consistency | Dual-judge primary | 3 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | all | all | c9/all/all/plot_coherence | Dual-judge primary | 3 | 0 | 0 |
| exp-20261109-ref-s664 | 8x256 | all | all | c9/all/all/grammar | Dual-judge primary | 2 | 0 | 0 |
| exp-20261109-ref-s664 | 8x256 | all | all | c9/all/all/creativity | Dual-judge primary | 2 | 0 | 0 |
| exp-20261109-ref-s664 | 8x256 | all | all | c9/all/all/consistency | Dual-judge primary | 2 | 0 | 0 |
| exp-20261109-ref-s664 | 8x256 | all | all | c9/all/all/plot_coherence | Dual-judge primary | 2 | 0 | 0 |
| exp-20261109-ref-s665 | 8x256 | all | all | c9/all/all/grammar | Dual-judge primary | 1 | 0 | 0 |
| exp-20261109-ref-s665 | 8x256 | all | all | c9/all/all/creativity | Dual-judge primary | 1 | 0 | 0 |
| exp-20261109-ref-s665 | 8x256 | all | all | c9/all/all/consistency | Dual-judge primary | 1 | 0 | 0 |
| exp-20261109-ref-s665 | 8x256 | all | all | c9/all/all/plot_coherence | Dual-judge primary | 1 | 0 | 0 |
| exp-20261116-deep_backbone-s661 | 14x192 | all | all | c9/all/all/grammar | Dual-judge primary | 1 | 0 | 0 |
| exp-20261116-deep_backbone-s661 | 14x192 | all | all | c9/all/all/creativity | Dual-judge primary | 1 | 0 | 0 |
| exp-20261116-deep_backbone-s661 | 14x192 | all | all | c9/all/all/consistency | Dual-judge primary | 1 | 0 | 0 |
| exp-20261116-deep_backbone-s661 | 14x192 | all | all | c9/all/all/plot_coherence | Dual-judge primary | 1 | 0 | 0 |
| exp-20261116-deep_backbone-s662 | 14x192 | all | all | c9/all/all/grammar | Dual-judge primary | 3 | 0 | 0 |
| exp-20261116-deep_backbone-s662 | 14x192 | all | all | c9/all/all/creativity | Dual-judge primary | 3 | 0 | 0 |
| exp-20261116-deep_backbone-s662 | 14x192 | all | all | c9/all/all/consistency | Dual-judge primary | 3 | 0 | 0 |
| exp-20261116-deep_backbone-s662 | 14x192 | all | all | c9/all/all/plot_coherence | Dual-judge primary | 3 | 0 | 0 |
| exp-20261116-deep_backbone-s663 | 14x192 | all | all | c9/all/all/grammar | Dual-judge primary | 4 | 0 | 0 |
| exp-20261116-deep_backbone-s663 | 14x192 | all | all | c9/all/all/creativity | Dual-judge primary | 4 | 0 | 0 |
| exp-20261116-deep_backbone-s663 | 14x192 | all | all | c9/all/all/consistency | Dual-judge primary | 4 | 0 | 0 |
| exp-20261116-deep_backbone-s663 | 14x192 | all | all | c9/all/all/plot_coherence | Dual-judge primary | 4 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | all | all | c9/all/all/grammar | Dual-judge primary | 2 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | all | all | c9/all/all/creativity | Dual-judge primary | 2 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | all | all | c9/all/all/consistency | Dual-judge primary | 2 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | all | all | c9/all/all/plot_coherence | Dual-judge primary | 2 | 0 | 0 |
| exp-20261116-deep_backbone-s665 | 14x192 | all | all | c9/all/all/grammar | Dual-judge primary | 1 | 0 | 0 |
| exp-20261116-deep_backbone-s665 | 14x192 | all | all | c9/all/all/creativity | Dual-judge primary | 1 | 0 | 0 |
| exp-20261116-deep_backbone-s665 | 14x192 | all | all | c9/all/all/consistency | Dual-judge primary | 1 | 0 | 0 |
| exp-20261116-deep_backbone-s665 | 14x192 | all | all | c9/all/all/plot_coherence | Dual-judge primary | 1 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | all | all | c9/all/all/grammar | Dual-judge primary | 3 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | all | all | c9/all/all/creativity | Dual-judge primary | 3 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | all | all | c9/all/all/consistency | Dual-judge primary | 3 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | all | all | c9/all/all/plot_coherence | Dual-judge primary | 3 | 0 | 0 |
| exp-20261116-shallow_backbone-s662 | 4x368 | all | all | c9/all/all/grammar | Dual-judge primary | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s662 | 4x368 | all | all | c9/all/all/creativity | Dual-judge primary | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s662 | 4x368 | all | all | c9/all/all/consistency | Dual-judge primary | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s662 | 4x368 | all | all | c9/all/all/plot_coherence | Dual-judge primary | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s663 | 4x368 | all | all | c9/all/all/grammar | Dual-judge primary | 2 | 0 | 0 |
| exp-20261116-shallow_backbone-s663 | 4x368 | all | all | c9/all/all/creativity | Dual-judge primary | 2 | 0 | 0 |
| exp-20261116-shallow_backbone-s663 | 4x368 | all | all | c9/all/all/consistency | Dual-judge primary | 2 | 0 | 0 |
| exp-20261116-shallow_backbone-s663 | 4x368 | all | all | c9/all/all/plot_coherence | Dual-judge primary | 2 | 0 | 0 |
| exp-20261116-shallow_backbone-s664 | 4x368 | all | all | c9/all/all/grammar | Dual-judge primary | 4 | 0 | 0 |
| exp-20261116-shallow_backbone-s664 | 4x368 | all | all | c9/all/all/creativity | Dual-judge primary | 4 | 0 | 0 |
| exp-20261116-shallow_backbone-s664 | 4x368 | all | all | c9/all/all/consistency | Dual-judge primary | 4 | 0 | 0 |
| exp-20261116-shallow_backbone-s664 | 4x368 | all | all | c9/all/all/plot_coherence | Dual-judge primary | 4 | 0 | 0 |
| exp-20261116-shallow_backbone-s665 | 4x368 | all | all | c9/all/all/grammar | Dual-judge primary | 3 | 0 | 0 |
| exp-20261116-shallow_backbone-s665 | 4x368 | all | all | c9/all/all/creativity | Dual-judge primary | 3 | 0 | 0 |
| exp-20261116-shallow_backbone-s665 | 4x368 | all | all | c9/all/all/consistency | Dual-judge primary | 3 | 0 | 0 |
| exp-20261116-shallow_backbone-s665 | 4x368 | all | all | c9/all/all/plot_coherence | Dual-judge primary | 3 | 0 | 0 |


## cohort_c9_summary

Full table: [cohort_c9_summary.csv](cohort_c9_summary.csv).

| configuration | metric | n | expected_n | seed_661 | seed_662 | seed_663 | seed_664 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 14x192 | c9/all/all/consistency | 5 | 5 | 3.6 | 3.55 | 3.43 | 3.5633333 |
| 14x192 | c9/all/all/creativity | 5 | 5 | 3.6166667 | 3.62 | 3.53 | 3.6 |
| 14x192 | c9/all/all/grammar | 5 | 5 | 5.07 | 4.96 | 4.9233333 | 4.9333333 |
| 14x192 | c9/all/all/plot_coherence | 5 | 5 | 2.7533333 | 2.7133333 | 2.5633333 | 2.7033333 |
| 4x368 | c9/all/all/consistency | 5 | 5 | 3.86 | 3.8166667 | 3.8933333 | 3.8533333 |
| 4x368 | c9/all/all/creativity | 5 | 5 | 3.7633333 | 3.75 | 3.6966667 | 3.76 |
| 4x368 | c9/all/all/grammar | 5 | 5 | 5.3966667 | 5.1833333 | 5.49 | 5.4466667 |
| 4x368 | c9/all/all/plot_coherence | 5 | 5 | 2.9833333 | 2.9333333 | 3.0233333 | 3.0433333 |
| 8x256 | c9/all/all/consistency | 5 | 5 | 3.76 | 3.6833333 | 3.7833333 | 3.84 |
| 8x256 | c9/all/all/creativity | 5 | 5 | 3.7533333 | 3.6366667 | 3.6 | 3.6866667 |
| 8x256 | c9/all/all/grammar | 5 | 5 | 5.1533333 | 5.0366667 | 5.1366667 | 5.1833333 |
| 8x256 | c9/all/all/plot_coherence | 5 | 5 | 2.87 | 2.79 | 2.9066667 | 2.9366667 |

| configuration | metric | seed_665 | status | mean | sd | min | max |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 14x192 | c9/all/all/consistency | 3.5766667 | complete | 3.544 | 0.066349244 | 3.43 | 3.6 |
| 14x192 | c9/all/all/creativity | 3.6166667 | complete | 3.5966667 | 0.038078866 | 3.53 | 3.62 |
| 14x192 | c9/all/all/grammar | 5.0266667 | complete | 4.9826667 | 0.063307012 | 4.9233333 | 5.07 |
| 14x192 | c9/all/all/plot_coherence | 2.76 | complete | 2.6986667 | 0.079533361 | 2.5633333 | 2.76 |
| 4x368 | c9/all/all/consistency | 3.8133333 | complete | 3.8473333 | 0.033199732 | 3.8133333 | 3.8933333 |
| 4x368 | c9/all/all/creativity | 3.62 | complete | 3.718 | 0.061037329 | 3.62 | 3.7633333 |
| 4x368 | c9/all/all/grammar | 5.1233333 | complete | 5.328 | 0.16420854 | 5.1233333 | 5.49 |
| 4x368 | c9/all/all/plot_coherence | 2.8866667 | complete | 2.974 | 0.064437739 | 2.8866667 | 3.0433333 |
| 8x256 | c9/all/all/consistency | 3.7966667 | complete | 3.7726667 | 0.057802345 | 3.6833333 | 3.84 |
| 8x256 | c9/all/all/creativity | 3.7066667 | complete | 3.6766667 | 0.059907336 | 3.6 | 3.7533333 |
| 8x256 | c9/all/all/grammar | 5.3 | complete | 5.162 | 0.094768724 | 5.0366667 | 5.3 |
| 8x256 | c9/all/all/plot_coherence | 2.9266667 | complete | 2.886 | 0.059413803 | 2.79 | 2.9366667 |

| configuration | metric | range |
| --- | --- | --- |
| 14x192 | c9/all/all/consistency | 0.17 |
| 14x192 | c9/all/all/creativity | 0.09 |
| 14x192 | c9/all/all/grammar | 0.14666667 |
| 14x192 | c9/all/all/plot_coherence | 0.19666667 |
| 4x368 | c9/all/all/consistency | 0.08 |
| 4x368 | c9/all/all/creativity | 0.14333333 |
| 4x368 | c9/all/all/grammar | 0.36666667 |
| 4x368 | c9/all/all/plot_coherence | 0.15666667 |
| 8x256 | c9/all/all/consistency | 0.15666667 |
| 8x256 | c9/all/all/creativity | 0.15333333 |
| 8x256 | c9/all/all/grammar | 0.26333333 |
| 8x256 | c9/all/all/plot_coherence | 0.14666667 |


## cohort_contrasts

Full table: [cohort_contrasts.csv](cohort_contrasts.csv).

| configuration | panel | metric | reference | n | expected_n | seed_661 | seed_662 | seed_663 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 14x192 | all | c9/all/all/consistency | 8x256 | 5 | 5 | -0.16 | -0.13333333 | -0.35333333 |
| 14x192 | all | c9/all/all/creativity | 8x256 | 5 | 5 | -0.13666667 | -0.016666667 | -0.07 |
| 14x192 | all | c9/all/all/grammar | 8x256 | 5 | 5 | -0.083333333 | -0.076666667 | -0.21333333 |
| 14x192 | all | c9/all/all/plot_coherence | 8x256 | 5 | 5 | -0.11666667 | -0.076666667 | -0.34333333 |
| 14x192 | all | successes | 8x256 | 5 | 5 | 4 | -1 | 1 |
| 14x192 | new | successes | 8x256 | 5 | 5 | 2 | -1 | 3 |
| 14x192 | paper | successes | 8x256 | 5 | 5 | 2 | 0 | -2 |
| 4x368 | all | c9/all/all/consistency | 8x256 | 5 | 5 | 0.1 | 0.13333333 | 0.11 |
| 4x368 | all | c9/all/all/creativity | 8x256 | 5 | 5 | 0.01 | 0.11333333 | 0.096666667 |
| 4x368 | all | c9/all/all/grammar | 8x256 | 5 | 5 | 0.24333333 | 0.14666667 | 0.35333333 |
| 4x368 | all | c9/all/all/plot_coherence | 8x256 | 5 | 5 | 0.11333333 | 0.14333333 | 0.11666667 |
| 4x368 | all | successes | 8x256 | 5 | 5 | 2 | 4 | 0 |
| 4x368 | new | successes | 8x256 | 5 | 5 | 2 | 2 | 0 |
| 4x368 | paper | successes | 8x256 | 5 | 5 | 0 | 2 | 0 |

| configuration | panel | metric | seed_664 | seed_665 | status | mean | sd | min |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 14x192 | all | c9/all/all/consistency | -0.27666667 | -0.22 | descriptive, within-cohort only, not registered as a decision | -0.22866667 | 0.089056786 | -0.35333333 |
| 14x192 | all | c9/all/all/creativity | -0.086666667 | -0.09 | descriptive, within-cohort only, not registered as a decision | -0.08 | 0.043204938 | -0.13666667 |
| 14x192 | all | c9/all/all/grammar | -0.25 | -0.27333333 | descriptive, within-cohort only, not registered as a decision | -0.17933333 | 0.093196328 | -0.27333333 |
| 14x192 | all | c9/all/all/plot_coherence | -0.23333333 | -0.16666667 | descriptive, within-cohort only, not registered as a decision | -0.18733333 | 0.10502381 | -0.34333333 |
| 14x192 | all | successes | -5 | -4 | descriptive, within-cohort only, not registered as a decision | -1 | 3.6742346 | -5 |
| 14x192 | new | successes | -1 | -2 | descriptive, within-cohort only, not registered as a decision | 0.2 | 2.1679483 | -2 |
| 14x192 | paper | successes | -4 | -2 | descriptive, within-cohort only, not registered as a decision | -1.2 | 2.2803509 | -4 |
| 4x368 | all | c9/all/all/consistency | 0.013333333 | 0.016666667 | descriptive, within-cohort only, not registered as a decision | 0.074666667 | 0.055807208 | 0.013333333 |
| 4x368 | all | c9/all/all/creativity | 0.073333333 | -0.086666667 | descriptive, within-cohort only, not registered as a decision | 0.041333333 | 0.081602015 | -0.086666667 |
| 4x368 | all | c9/all/all/grammar | 0.26333333 | -0.17666667 | descriptive, within-cohort only, not registered as a decision | 0.166 | 0.20514764 | -0.17666667 |
| 4x368 | all | c9/all/all/plot_coherence | 0.10666667 | -0.04 | descriptive, within-cohort only, not registered as a decision | 0.088 | 0.072900236 | -0.04 |
| 4x368 | all | successes | -1 | 1 | descriptive, within-cohort only, not registered as a decision | 1.2 | 1.9235384 | -1 |
| 4x368 | new | successes | -1 | -2 | descriptive, within-cohort only, not registered as a decision | 0.2 | 1.7888544 | -2 |
| 4x368 | paper | successes | 0 | 3 | descriptive, within-cohort only, not registered as a decision | 1 | 1.4142136 | 0 |

| configuration | panel | metric | max | range | df | ci95_low | ci95_high |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 14x192 | all | c9/all/all/consistency | -0.13333333 | 0.22 | 4 | -0.33924527 | -0.11808806 |
| 14x192 | all | c9/all/all/creativity | -0.016666667 | 0.12 | 4 | -0.13364602 | -0.026353984 |
| 14x192 | all | c9/all/all/grammar | -0.076666667 | 0.19666667 | 4 | -0.29505186 | -0.063614808 |
| 14x192 | all | c9/all/all/plot_coherence | -0.076666667 | 0.26666667 | 4 | -0.31773761 | -0.056929053 |
| 14x192 | all | successes | 4 | 9 | 4 | -5.5621648 | 3.5621648 |
| 14x192 | new | successes | 3 | 5 | 4 | -2.4918634 | 2.8918634 |
| 14x192 | paper | successes | 2 | 6 | 4 | -4.0314296 | 1.6314296 |
| 4x368 | all | c9/all/all/consistency | 0.13333333 | 0.12 | 4 | 0.0053728659 | 0.14396047 |
| 4x368 | all | c9/all/all/creativity | 0.11333333 | 0.2 | 4 | -0.059988951 | 0.14265562 |
| 4x368 | all | c9/all/all/grammar | 0.35333333 | 0.53 | 4 | -0.088724443 | 0.42072444 |
| 4x368 | all | c9/all/all/plot_coherence | 0.14333333 | 0.18333333 | 4 | -0.0025175988 | 0.1785176 |
| 4x368 | all | successes | 4 | 5 | 4 | -1.1883884 | 3.5883884 |
| 4x368 | new | successes | 2 | 4 | 4 | -2.0211561 | 2.4211561 |
| 4x368 | paper | successes | 3 | 3 | 4 | -0.75597807 | 2.7559781 |


## cohort_reliability

Full table: [cohort_reliability.csv](cohort_reliability.csv).

| dimension | pool | count | raw_agreement | weighted_kappa | item_count | adjudication_trigger_count |
| --- | --- | --- | --- | --- | --- | --- |
| label | e1 | 810 | 0.77901235 | 0.66932661 | 810 | 179 |
| grammar | c9 | 2217 | 0.42895805 | 0.55644621 | 2250 | 70 |
| creativity | c9 | 2217 | 0.36175011 | 0.18090639 | 2250 | 70 |
| consistency | c9 | 2217 | 0.43752819 | 0.48530192 | 2250 | 70 |
| plot_coherence | c9 | 2217 | 0.56833559 | 0.50057768 | 2250 | 70 |

| dimension | adjudication_trigger_rate | refused_count | one_judge_refused_count | both_judges_refused_count | adjudicator_refused_count |
| --- | --- | --- | --- | --- | --- |
| label | 0.22098765 | 0 | 0 | 0 | 0 |
| grammar | 0.031111111 | 0 | 33 | 0 | 0 |
| creativity | 0.031111111 | 0 | 33 | 0 | 0 |
| consistency | 0.031111111 | 0 | 33 | 0 | 0 |
| plot_coherence | 0.031111111 | 0 | 33 | 0 | 0 |


## regrade_e1_transitions

Full table: [regrade_e1_transitions.csv](regrade_e1_transitions.csv).

| stage | first_session_label | second_session_label | count | matched_count | reference_matched_count |
| --- | --- | --- | --- | --- | --- |
| primary | success | success | 12 | 270 | 270 |
| primary | success | partial | 3 | 270 | 270 |
| primary | success | failure | 0 | 270 | 270 |
| primary | success | judge_refused | 0 | 270 | 270 |
| primary | success | total | 15 | 270 | 270 |
| primary | partial | success | 0 | 270 | 270 |
| primary | partial | partial | 84 | 270 | 270 |
| primary | partial | failure | 4 | 270 | 270 |
| primary | partial | judge_refused | 0 | 270 | 270 |
| primary | partial | total | 88 | 270 | 270 |
| primary | failure | success | 0 | 270 | 270 |
| primary | failure | partial | 4 | 270 | 270 |
| primary | failure | failure | 163 | 270 | 270 |
| primary | failure | judge_refused | 0 | 270 | 270 |
| primary | failure | total | 167 | 270 | 270 |
| primary | judge_refused | success | 0 | 270 | 270 |
| primary | judge_refused | partial | 0 | 270 | 270 |
| primary | judge_refused | failure | 0 | 270 | 270 |
| primary | judge_refused | judge_refused | 0 | 270 | 270 |
| primary | judge_refused | total | 0 | 270 | 270 |
| primary | total | success | 12 | 270 | 270 |
| primary | total | partial | 91 | 270 | 270 |
| primary | total | failure | 167 | 270 | 270 |
| primary | total | judge_refused | 0 | 270 | 270 |
| primary | total | total | 270 | 270 | 270 |
| secondary | success | success | 32 | 270 | 270 |
| secondary | success | partial | 7 | 270 | 270 |
| secondary | success | failure | 0 | 270 | 270 |
| secondary | success | judge_refused | 0 | 270 | 270 |
| secondary | success | total | 39 | 270 | 270 |
| secondary | partial | success | 8 | 270 | 270 |
| secondary | partial | partial | 67 | 270 | 270 |
| secondary | partial | failure | 4 | 270 | 270 |
| secondary | partial | judge_refused | 0 | 270 | 270 |
| secondary | partial | total | 79 | 270 | 270 |
| secondary | failure | success | 0 | 270 | 270 |
| secondary | failure | partial | 5 | 270 | 270 |
| secondary | failure | failure | 147 | 270 | 270 |
| secondary | failure | judge_refused | 0 | 270 | 270 |
| secondary | failure | total | 152 | 270 | 270 |
| secondary | judge_refused | success | 0 | 270 | 270 |
| secondary | judge_refused | partial | 0 | 270 | 270 |
| secondary | judge_refused | failure | 0 | 270 | 270 |
| secondary | judge_refused | judge_refused | 0 | 270 | 270 |
| secondary | judge_refused | total | 0 | 270 | 270 |
| secondary | total | success | 40 | 270 | 270 |
| secondary | total | partial | 79 | 270 | 270 |
| secondary | total | failure | 151 | 270 | 270 |
| secondary | total | judge_refused | 0 | 270 | 270 |
| secondary | total | total | 270 | 270 | 270 |
| adjudicator | success | success | 4 | 40 | 270 |
| adjudicator | success | partial | 0 | 40 | 270 |
| adjudicator | success | failure | 0 | 40 | 270 |
| adjudicator | success | judge_refused | 0 | 40 | 270 |
| adjudicator | success | total | 4 | 40 | 270 |
| adjudicator | partial | success | 12 | 40 | 270 |
| adjudicator | partial | partial | 11 | 40 | 270 |
| adjudicator | partial | failure | 0 | 40 | 270 |
| adjudicator | partial | judge_refused | 0 | 40 | 270 |
| adjudicator | partial | total | 23 | 40 | 270 |
| adjudicator | failure | success | 0 | 40 | 270 |
| adjudicator | failure | partial | 5 | 40 | 270 |
| adjudicator | failure | failure | 8 | 40 | 270 |
| adjudicator | failure | judge_refused | 0 | 40 | 270 |
| adjudicator | failure | total | 13 | 40 | 270 |
| adjudicator | judge_refused | success | 0 | 40 | 270 |
| adjudicator | judge_refused | partial | 0 | 40 | 270 |
| adjudicator | judge_refused | failure | 0 | 40 | 270 |
| adjudicator | judge_refused | judge_refused | 0 | 40 | 270 |
| adjudicator | judge_refused | total | 0 | 40 | 270 |
| adjudicator | total | success | 16 | 40 | 270 |
| adjudicator | total | partial | 16 | 40 | 270 |
| adjudicator | total | failure | 8 | 40 | 270 |
| adjudicator | total | judge_refused | 0 | 40 | 270 |
| adjudicator | total | total | 40 | 40 | 270 |
| resolved | success | success | 13 | 270 | 270 |
| resolved | success | partial | 1 | 270 | 270 |
| resolved | success | failure | 0 | 270 | 270 |
| resolved | success | judge_refused | 0 | 270 | 270 |
| resolved | success | total | 14 | 270 | 270 |
| resolved | partial | success | 14 | 270 | 270 |
| resolved | partial | partial | 70 | 270 | 270 |
| resolved | partial | failure | 1 | 270 | 270 |
| resolved | partial | judge_refused | 0 | 270 | 270 |
| resolved | partial | total | 85 | 270 | 270 |
| resolved | failure | success | 0 | 270 | 270 |
| resolved | failure | partial | 11 | 270 | 270 |
| resolved | failure | failure | 160 | 270 | 270 |
| resolved | failure | judge_refused | 0 | 270 | 270 |
| resolved | failure | total | 171 | 270 | 270 |
| resolved | judge_refused | success | 0 | 270 | 270 |
| resolved | judge_refused | partial | 0 | 270 | 270 |
| resolved | judge_refused | failure | 0 | 270 | 270 |
| resolved | judge_refused | judge_refused | 0 | 270 | 270 |
| resolved | judge_refused | total | 0 | 270 | 270 |
| resolved | total | success | 27 | 270 | 270 |
| resolved | total | partial | 82 | 270 | 270 |
| resolved | total | failure | 161 | 270 | 270 |
| resolved | total | judge_refused | 0 | 270 | 270 |
| resolved | total | total | 270 | 270 | 270 |


## regrade_e1_summary

Full table: [regrade_e1_summary.csv](regrade_e1_summary.csv).

| field | first grading session | second grading session |
| --- | --- | --- |
| matched_count | 270 | 270 |
| primary_successes | 15 | 12 |
| primary_scored_count | 270 | 270 |
| primary_refused_count | 0 | 0 |
| secondary_successes | 39 | 40 |
| secondary_scored_count | 270 | 270 |
| secondary_refused_count | 0 | 0 |
| adjudicator_successes | 4 | 19 |
| adjudicator_scored_count | 56 | 57 |
| adjudicator_refused_count | 0 | 0 |
| resolved_successes | 14 | 27 |
| resolved_scored_count | 270 | 270 |
| resolved_refused_count | 0 | 0 |
| both_judges_success | 10 | 8 |
| adjudicated_count | 56 | 57 |
| success_partial_resolved_to_success | 4 | 19 |
| success_partial_total | 33 | 35 |
| resolved_between_sessions_agreement | 0.9 | 0.9 |
| resolved_all_successes | 14 | 27 |
| resolved_all_denominator_per_seed | 54 | 54 |
| resolved_all_mean | 2.8 | 5.4 |
| resolved_all_sd | 1.3038405 | 2.4083189 |
| resolved_all_min | 1 | 3 |
| resolved_all_max | 4 | 8 |
| resolved_all_seed_661 | 2 | 4 |
| resolved_all_seed_662 | 4 | 3 |
| resolved_all_seed_663 | 1 | 4 |
| resolved_all_seed_664 | 3 | 8 |
| resolved_all_seed_665 | 4 | 8 |
| resolved_new_successes | 7 | 13 |
| resolved_new_denominator_per_seed | 30 | 30 |
| resolved_new_mean | 1.4 | 2.6 |
| resolved_new_sd | 1.3416408 | 1.8165902 |
| resolved_new_min | 0 | 1 |
| resolved_new_max | 3 | 5 |
| resolved_new_seed_661 | 0 | 1 |
| resolved_new_seed_662 | 3 | 2 |
| resolved_new_seed_663 | 0 | 1 |
| resolved_new_seed_664 | 2 | 4 |
| resolved_new_seed_665 | 2 | 5 |
| resolved_paper_successes | 7 | 14 |
| resolved_paper_denominator_per_seed | 24 | 24 |
| resolved_paper_mean | 1.4 | 2.8 |
| resolved_paper_sd | 0.54772256 | 1.0954451 |
| resolved_paper_min | 1 | 1 |
| resolved_paper_max | 2 | 4 |
| resolved_paper_seed_661 | 2 | 3 |
| resolved_paper_seed_662 | 1 | 1 |
| resolved_paper_seed_663 | 1 | 3 |
| resolved_paper_seed_664 | 1 | 4 |
| resolved_paper_seed_665 | 2 | 3 |
| primary_client_versions | 1.5.3 | 1.5.9 |
| secondary_client_versions | 2.1.321 (Claude Code) | 2.1.326 (Claude Code) |
| adjudicator_client_versions | 1.5.3; 1.5.4 | 1.5.9 |

## regrade_c9_summary

Full table: [regrade_c9_summary.csv](regrade_c9_summary.csv).

| stage | dimension | matched_count | jointly_scored_count | first_session_mean | second_session_mean | mean_signed_difference | mean_absolute_difference |
| --- | --- | --- | --- | --- | --- | --- | --- |
| primary | grammar | 750 | 740 | 5.4445946 | 5.4054054 | -0.039189189 | 0.36081081 |
| primary | creativity | 750 | 740 | 4.1554054 | 4.0554054 | -0.1 | 0.3972973 |
| primary | consistency | 750 | 740 | 3.8945946 | 3.7797297 | -0.11486486 | 0.41486486 |
| primary | plot_coherence | 750 | 740 | 3.0986486 | 3.0027027 | -0.095945946 | 0.30405405 |
| secondary | grammar | 750 | 750 | 4.948 | 4.9226667 | -0.025333333 | 0.212 |
| secondary | creativity | 750 | 750 | 3.3626667 | 3.3066667 | -0.056 | 0.17333333 |
| secondary | consistency | 750 | 750 | 3.6066667 | 3.7546667 | 0.148 | 0.252 |
| secondary | plot_coherence | 750 | 750 | 2.7093333 | 2.768 | 0.058666667 | 0.184 |
| resolved | grammar | 750 | 750 | 5.1953333 | 5.162 | -0.033333333 | 0.25733333 |
| resolved | creativity | 750 | 750 | 3.7526667 | 3.6766667 | -0.076 | 0.25866667 |
| resolved | consistency | 750 | 750 | 3.748 | 3.7726667 | 0.024666667 | 0.262 |
| resolved | plot_coherence | 750 | 750 | 2.9013333 | 2.886 | -0.015333333 | 0.22066667 |

| stage | dimension | identical_share | first_session_adjudication_trigger_count | second_session_adjudication_trigger_count | first_session_refused_count | second_session_refused_count | difference_direction |
| --- | --- | --- | --- | --- | --- | --- | --- |
| primary | grammar | 0.64459459 | 40 | 24 | 10 | 10 | second grading session minus first grading session |
| primary | creativity | 0.61756757 | 40 | 24 | 10 | 10 | second grading session minus first grading session |
| primary | consistency | 0.60675676 | 40 | 24 | 10 | 10 | second grading session minus first grading session |
| primary | plot_coherence | 0.7 | 40 | 24 | 10 | 10 | second grading session minus first grading session |
| secondary | grammar | 0.78933333 | 40 | 24 | 0 | 0 | second grading session minus first grading session |
| secondary | creativity | 0.82666667 | 40 | 24 | 0 | 0 | second grading session minus first grading session |
| secondary | consistency | 0.74933333 | 40 | 24 | 0 | 0 | second grading session minus first grading session |
| secondary | plot_coherence | 0.816 | 40 | 24 | 0 | 0 | second grading session minus first grading session |
| resolved | grammar | 0.55066667 | 40 | 24 | 0 | 0 | second grading session minus first grading session |
| resolved | creativity | 0.55866667 | 40 | 24 | 0 | 0 | second grading session minus first grading session |
| resolved | consistency | 0.548 | 40 | 24 | 0 | 0 | second grading session minus first grading session |
| resolved | plot_coherence | 0.59866667 | 40 | 24 | 0 | 0 | second grading session minus first grading session |

| stage | dimension | first_session_resolved_grammar_mean | first_session_resolved_grammar_sd | first_session_resolved_grammar_seed_661 | first_session_resolved_grammar_seed_662 | first_session_resolved_grammar_seed_663 | first_session_resolved_grammar_seed_664 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| primary | grammar | 5.1953333 | 0.09382608 | 5.1633333 | 5.0866667 | 5.1766667 | 5.2066667 |
| primary | creativity | 5.1953333 | 0.09382608 | 5.1633333 | 5.0866667 | 5.1766667 | 5.2066667 |
| primary | consistency | 5.1953333 | 0.09382608 | 5.1633333 | 5.0866667 | 5.1766667 | 5.2066667 |
| primary | plot_coherence | 5.1953333 | 0.09382608 | 5.1633333 | 5.0866667 | 5.1766667 | 5.2066667 |
| secondary | grammar | 5.1953333 | 0.09382608 | 5.1633333 | 5.0866667 | 5.1766667 | 5.2066667 |
| secondary | creativity | 5.1953333 | 0.09382608 | 5.1633333 | 5.0866667 | 5.1766667 | 5.2066667 |
| secondary | consistency | 5.1953333 | 0.09382608 | 5.1633333 | 5.0866667 | 5.1766667 | 5.2066667 |
| secondary | plot_coherence | 5.1953333 | 0.09382608 | 5.1633333 | 5.0866667 | 5.1766667 | 5.2066667 |
| resolved | grammar | 5.1953333 | 0.09382608 | 5.1633333 | 5.0866667 | 5.1766667 | 5.2066667 |
| resolved | creativity | 5.1953333 | 0.09382608 | 5.1633333 | 5.0866667 | 5.1766667 | 5.2066667 |
| resolved | consistency | 5.1953333 | 0.09382608 | 5.1633333 | 5.0866667 | 5.1766667 | 5.2066667 |
| resolved | plot_coherence | 5.1953333 | 0.09382608 | 5.1633333 | 5.0866667 | 5.1766667 | 5.2066667 |

| stage | dimension | first_session_resolved_grammar_seed_665 | first_session_resolved_consistency_mean | first_session_resolved_consistency_sd | first_session_resolved_consistency_seed_661 | first_session_resolved_consistency_seed_662 | first_session_resolved_consistency_seed_663 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| primary | grammar | 5.3433333 | 3.748 | 0.068378034 | 3.7066667 | 3.6533333 | 3.8 |
| primary | creativity | 5.3433333 | 3.748 | 0.068378034 | 3.7066667 | 3.6533333 | 3.8 |
| primary | consistency | 5.3433333 | 3.748 | 0.068378034 | 3.7066667 | 3.6533333 | 3.8 |
| primary | plot_coherence | 5.3433333 | 3.748 | 0.068378034 | 3.7066667 | 3.6533333 | 3.8 |
| secondary | grammar | 5.3433333 | 3.748 | 0.068378034 | 3.7066667 | 3.6533333 | 3.8 |
| secondary | creativity | 5.3433333 | 3.748 | 0.068378034 | 3.7066667 | 3.6533333 | 3.8 |
| secondary | consistency | 5.3433333 | 3.748 | 0.068378034 | 3.7066667 | 3.6533333 | 3.8 |
| secondary | plot_coherence | 5.3433333 | 3.748 | 0.068378034 | 3.7066667 | 3.6533333 | 3.8 |
| resolved | grammar | 5.3433333 | 3.748 | 0.068378034 | 3.7066667 | 3.6533333 | 3.8 |
| resolved | creativity | 5.3433333 | 3.748 | 0.068378034 | 3.7066667 | 3.6533333 | 3.8 |
| resolved | consistency | 5.3433333 | 3.748 | 0.068378034 | 3.7066667 | 3.6533333 | 3.8 |
| resolved | plot_coherence | 5.3433333 | 3.748 | 0.068378034 | 3.7066667 | 3.6533333 | 3.8 |

| stage | dimension | first_session_resolved_consistency_seed_664 | first_session_resolved_consistency_seed_665 | second_session_resolved_grammar_mean | second_session_resolved_grammar_sd | second_session_resolved_grammar_seed_661 | second_session_resolved_grammar_seed_662 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| primary | grammar | 3.82 | 3.76 | 5.162 | 0.094768724 | 5.1533333 | 5.0366667 |
| primary | creativity | 3.82 | 3.76 | 5.162 | 0.094768724 | 5.1533333 | 5.0366667 |
| primary | consistency | 3.82 | 3.76 | 5.162 | 0.094768724 | 5.1533333 | 5.0366667 |
| primary | plot_coherence | 3.82 | 3.76 | 5.162 | 0.094768724 | 5.1533333 | 5.0366667 |
| secondary | grammar | 3.82 | 3.76 | 5.162 | 0.094768724 | 5.1533333 | 5.0366667 |
| secondary | creativity | 3.82 | 3.76 | 5.162 | 0.094768724 | 5.1533333 | 5.0366667 |
| secondary | consistency | 3.82 | 3.76 | 5.162 | 0.094768724 | 5.1533333 | 5.0366667 |
| secondary | plot_coherence | 3.82 | 3.76 | 5.162 | 0.094768724 | 5.1533333 | 5.0366667 |
| resolved | grammar | 3.82 | 3.76 | 5.162 | 0.094768724 | 5.1533333 | 5.0366667 |
| resolved | creativity | 3.82 | 3.76 | 5.162 | 0.094768724 | 5.1533333 | 5.0366667 |
| resolved | consistency | 3.82 | 3.76 | 5.162 | 0.094768724 | 5.1533333 | 5.0366667 |
| resolved | plot_coherence | 3.82 | 3.76 | 5.162 | 0.094768724 | 5.1533333 | 5.0366667 |

| stage | dimension | second_session_resolved_grammar_seed_663 | second_session_resolved_grammar_seed_664 | second_session_resolved_grammar_seed_665 | second_session_resolved_consistency_mean | second_session_resolved_consistency_sd | second_session_resolved_consistency_seed_661 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| primary | grammar | 5.1366667 | 5.1833333 | 5.3 | 3.7726667 | 0.057802345 | 3.76 |
| primary | creativity | 5.1366667 | 5.1833333 | 5.3 | 3.7726667 | 0.057802345 | 3.76 |
| primary | consistency | 5.1366667 | 5.1833333 | 5.3 | 3.7726667 | 0.057802345 | 3.76 |
| primary | plot_coherence | 5.1366667 | 5.1833333 | 5.3 | 3.7726667 | 0.057802345 | 3.76 |
| secondary | grammar | 5.1366667 | 5.1833333 | 5.3 | 3.7726667 | 0.057802345 | 3.76 |
| secondary | creativity | 5.1366667 | 5.1833333 | 5.3 | 3.7726667 | 0.057802345 | 3.76 |
| secondary | consistency | 5.1366667 | 5.1833333 | 5.3 | 3.7726667 | 0.057802345 | 3.76 |
| secondary | plot_coherence | 5.1366667 | 5.1833333 | 5.3 | 3.7726667 | 0.057802345 | 3.76 |
| resolved | grammar | 5.1366667 | 5.1833333 | 5.3 | 3.7726667 | 0.057802345 | 3.76 |
| resolved | creativity | 5.1366667 | 5.1833333 | 5.3 | 3.7726667 | 0.057802345 | 3.76 |
| resolved | consistency | 5.1366667 | 5.1833333 | 5.3 | 3.7726667 | 0.057802345 | 3.76 |
| resolved | plot_coherence | 5.1366667 | 5.1833333 | 5.3 | 3.7726667 | 0.057802345 | 3.76 |

| stage | dimension | second_session_resolved_consistency_seed_662 | second_session_resolved_consistency_seed_663 | second_session_resolved_consistency_seed_664 | second_session_resolved_consistency_seed_665 |
| --- | --- | --- | --- | --- | --- |
| primary | grammar | 3.6833333 | 3.7833333 | 3.84 | 3.7966667 |
| primary | creativity | 3.6833333 | 3.7833333 | 3.84 | 3.7966667 |
| primary | consistency | 3.6833333 | 3.7833333 | 3.84 | 3.7966667 |
| primary | plot_coherence | 3.6833333 | 3.7833333 | 3.84 | 3.7966667 |
| secondary | grammar | 3.6833333 | 3.7833333 | 3.84 | 3.7966667 |
| secondary | creativity | 3.6833333 | 3.7833333 | 3.84 | 3.7966667 |
| secondary | consistency | 3.6833333 | 3.7833333 | 3.84 | 3.7966667 |
| secondary | plot_coherence | 3.6833333 | 3.7833333 | 3.84 | 3.7966667 |
| resolved | grammar | 3.6833333 | 3.7833333 | 3.84 | 3.7966667 |
| resolved | creativity | 3.6833333 | 3.7833333 | 3.84 | 3.7966667 |
| resolved | consistency | 3.6833333 | 3.7833333 | 3.84 | 3.7966667 |
| resolved | plot_coherence | 3.6833333 | 3.7833333 | 3.84 | 3.7966667 |


## cohort_overlap_per_run

Full table: [cohort_overlap_per_run.csv](cohort_overlap_per_run.csv).

| model | configuration | metric | decoding | role | k | condition | seed | family | sample_set | figure | form |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| exp-20261109-ref-s661 | 8x256 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | ref | 661 | ours | train_original_v1 | 14 | membership |
| exp-20261109-ref-s661 | 8x256 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | ref | 661 | ours | train_original_v1 | 15 | membership |
| exp-20261109-ref-s661 | 8x256 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | ref | 661 | ours | train_original_v1 | 16 | occurrence_frequency |
| exp-20261109-ref-s661 | 8x256 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | ref | 661 | ours | train_original_v1 | 17 | membership |
| exp-20261109-ref-s661 | 8x256 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | ref | 661 | ours | train_original_v1 | 14 | membership |
| exp-20261109-ref-s661 | 8x256 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | ref | 661 | ours | train_original_v1 | 15 | membership |
| exp-20261109-ref-s661 | 8x256 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | ref | 661 | ours | train_original_v1 | 16 | occurrence_frequency |
| exp-20261109-ref-s661 | 8x256 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | ref | 661 | ours | train_original_v1 | 17 | membership |
| exp-20261109-ref-s661 | 8x256 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | ref | 661 | ours | train_cleaned | 14 | membership |
| exp-20261109-ref-s661 | 8x256 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | ref | 661 | ours | train_cleaned | 15 | membership |
| exp-20261109-ref-s661 | 8x256 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | ref | 661 | ours | train_cleaned | 16 | occurrence_frequency |
| exp-20261109-ref-s661 | 8x256 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | ref | 661 | ours | train_cleaned | 17 | membership |
| exp-20261109-ref-s661 | 8x256 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | ref | 661 | ours | train_cleaned | 14 | membership |
| exp-20261109-ref-s661 | 8x256 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | ref | 661 | ours | train_cleaned | 15 | membership |
| exp-20261109-ref-s661 | 8x256 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | ref | 661 | ours | train_cleaned | 16 | occurrence_frequency |
| exp-20261109-ref-s661 | 8x256 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | ref | 661 | ours | train_cleaned | 17 | membership |
| exp-20261109-ref-s661 | 8x256 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | ref | 661 | ours | val | 14 | membership |
| exp-20261109-ref-s661 | 8x256 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | ref | 661 | ours | val | 15 | membership |
| exp-20261109-ref-s661 | 8x256 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | ref | 661 | ours | val | 16 | occurrence_frequency |
| exp-20261109-ref-s661 | 8x256 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | ref | 661 | ours | val | 17 | membership |
| exp-20261109-ref-s661 | 8x256 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | ref | 661 | ours | val | 14 | membership |
| exp-20261109-ref-s661 | 8x256 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | ref | 661 | ours | val | 15 | membership |
| exp-20261109-ref-s661 | 8x256 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | ref | 661 | ours | val | 16 | occurrence_frequency |
| exp-20261109-ref-s661 | 8x256 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | ref | 661 | ours | val | 17 | membership |
| exp-20261109-ref-s662 | 8x256 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | ref | 662 | ours | train_original_v1 | 14 | membership |
| exp-20261109-ref-s662 | 8x256 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | ref | 662 | ours | train_original_v1 | 15 | membership |
| exp-20261109-ref-s662 | 8x256 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | ref | 662 | ours | train_original_v1 | 16 | occurrence_frequency |
| exp-20261109-ref-s662 | 8x256 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | ref | 662 | ours | train_original_v1 | 17 | membership |
| exp-20261109-ref-s662 | 8x256 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | ref | 662 | ours | train_original_v1 | 14 | membership |
| exp-20261109-ref-s662 | 8x256 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | ref | 662 | ours | train_original_v1 | 15 | membership |
| exp-20261109-ref-s662 | 8x256 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | ref | 662 | ours | train_original_v1 | 16 | occurrence_frequency |
| exp-20261109-ref-s662 | 8x256 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | ref | 662 | ours | train_original_v1 | 17 | membership |
| exp-20261109-ref-s662 | 8x256 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | ref | 662 | ours | train_cleaned | 14 | membership |
| exp-20261109-ref-s662 | 8x256 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | ref | 662 | ours | train_cleaned | 15 | membership |
| exp-20261109-ref-s662 | 8x256 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | ref | 662 | ours | train_cleaned | 16 | occurrence_frequency |
| exp-20261109-ref-s662 | 8x256 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | ref | 662 | ours | train_cleaned | 17 | membership |
| exp-20261109-ref-s662 | 8x256 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | ref | 662 | ours | train_cleaned | 14 | membership |
| exp-20261109-ref-s662 | 8x256 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | ref | 662 | ours | train_cleaned | 15 | membership |
| exp-20261109-ref-s662 | 8x256 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | ref | 662 | ours | train_cleaned | 16 | occurrence_frequency |
| exp-20261109-ref-s662 | 8x256 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | ref | 662 | ours | train_cleaned | 17 | membership |
| exp-20261109-ref-s662 | 8x256 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | ref | 662 | ours | val | 14 | membership |
| exp-20261109-ref-s662 | 8x256 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | ref | 662 | ours | val | 15 | membership |
| exp-20261109-ref-s662 | 8x256 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | ref | 662 | ours | val | 16 | occurrence_frequency |
| exp-20261109-ref-s662 | 8x256 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | ref | 662 | ours | val | 17 | membership |
| exp-20261109-ref-s662 | 8x256 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | ref | 662 | ours | val | 14 | membership |
| exp-20261109-ref-s662 | 8x256 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | ref | 662 | ours | val | 15 | membership |
| exp-20261109-ref-s662 | 8x256 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | ref | 662 | ours | val | 16 | occurrence_frequency |
| exp-20261109-ref-s662 | 8x256 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | ref | 662 | ours | val | 17 | membership |
| exp-20261109-ref-s663 | 8x256 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | ref | 663 | ours | train_original_v1 | 14 | membership |
| exp-20261109-ref-s663 | 8x256 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | ref | 663 | ours | train_original_v1 | 15 | membership |
| exp-20261109-ref-s663 | 8x256 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | ref | 663 | ours | train_original_v1 | 16 | occurrence_frequency |
| exp-20261109-ref-s663 | 8x256 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | ref | 663 | ours | train_original_v1 | 17 | membership |
| exp-20261109-ref-s663 | 8x256 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | ref | 663 | ours | train_original_v1 | 14 | membership |
| exp-20261109-ref-s663 | 8x256 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | ref | 663 | ours | train_original_v1 | 15 | membership |
| exp-20261109-ref-s663 | 8x256 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | ref | 663 | ours | train_original_v1 | 16 | occurrence_frequency |
| exp-20261109-ref-s663 | 8x256 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | ref | 663 | ours | train_original_v1 | 17 | membership |
| exp-20261109-ref-s663 | 8x256 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | ref | 663 | ours | train_cleaned | 14 | membership |
| exp-20261109-ref-s663 | 8x256 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | ref | 663 | ours | train_cleaned | 15 | membership |
| exp-20261109-ref-s663 | 8x256 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | ref | 663 | ours | train_cleaned | 16 | occurrence_frequency |
| exp-20261109-ref-s663 | 8x256 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | ref | 663 | ours | train_cleaned | 17 | membership |
| exp-20261109-ref-s663 | 8x256 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | ref | 663 | ours | train_cleaned | 14 | membership |
| exp-20261109-ref-s663 | 8x256 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | ref | 663 | ours | train_cleaned | 15 | membership |
| exp-20261109-ref-s663 | 8x256 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | ref | 663 | ours | train_cleaned | 16 | occurrence_frequency |
| exp-20261109-ref-s663 | 8x256 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | ref | 663 | ours | train_cleaned | 17 | membership |
| exp-20261109-ref-s663 | 8x256 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | ref | 663 | ours | val | 14 | membership |
| exp-20261109-ref-s663 | 8x256 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | ref | 663 | ours | val | 15 | membership |
| exp-20261109-ref-s663 | 8x256 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | ref | 663 | ours | val | 16 | occurrence_frequency |
| exp-20261109-ref-s663 | 8x256 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | ref | 663 | ours | val | 17 | membership |
| exp-20261109-ref-s663 | 8x256 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | ref | 663 | ours | val | 14 | membership |
| exp-20261109-ref-s663 | 8x256 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | ref | 663 | ours | val | 15 | membership |
| exp-20261109-ref-s663 | 8x256 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | ref | 663 | ours | val | 16 | occurrence_frequency |
| exp-20261109-ref-s663 | 8x256 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | ref | 663 | ours | val | 17 | membership |
| exp-20261109-ref-s664 | 8x256 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | ref | 664 | ours | train_original_v1 | 14 | membership |
| exp-20261109-ref-s664 | 8x256 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | ref | 664 | ours | train_original_v1 | 15 | membership |
| exp-20261109-ref-s664 | 8x256 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | ref | 664 | ours | train_original_v1 | 16 | occurrence_frequency |
| exp-20261109-ref-s664 | 8x256 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | ref | 664 | ours | train_original_v1 | 17 | membership |
| exp-20261109-ref-s664 | 8x256 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | ref | 664 | ours | train_original_v1 | 14 | membership |
| exp-20261109-ref-s664 | 8x256 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | ref | 664 | ours | train_original_v1 | 15 | membership |
| exp-20261109-ref-s664 | 8x256 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | ref | 664 | ours | train_original_v1 | 16 | occurrence_frequency |
| exp-20261109-ref-s664 | 8x256 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | ref | 664 | ours | train_original_v1 | 17 | membership |
| exp-20261109-ref-s664 | 8x256 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | ref | 664 | ours | train_cleaned | 14 | membership |
| exp-20261109-ref-s664 | 8x256 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | ref | 664 | ours | train_cleaned | 15 | membership |
| exp-20261109-ref-s664 | 8x256 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | ref | 664 | ours | train_cleaned | 16 | occurrence_frequency |
| exp-20261109-ref-s664 | 8x256 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | ref | 664 | ours | train_cleaned | 17 | membership |
| exp-20261109-ref-s664 | 8x256 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | ref | 664 | ours | train_cleaned | 14 | membership |
| exp-20261109-ref-s664 | 8x256 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | ref | 664 | ours | train_cleaned | 15 | membership |
| exp-20261109-ref-s664 | 8x256 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | ref | 664 | ours | train_cleaned | 16 | occurrence_frequency |
| exp-20261109-ref-s664 | 8x256 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | ref | 664 | ours | train_cleaned | 17 | membership |
| exp-20261109-ref-s664 | 8x256 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | ref | 664 | ours | val | 14 | membership |
| exp-20261109-ref-s664 | 8x256 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | ref | 664 | ours | val | 15 | membership |
| exp-20261109-ref-s664 | 8x256 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | ref | 664 | ours | val | 16 | occurrence_frequency |
| exp-20261109-ref-s664 | 8x256 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | ref | 664 | ours | val | 17 | membership |
| exp-20261109-ref-s664 | 8x256 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | ref | 664 | ours | val | 14 | membership |
| exp-20261109-ref-s664 | 8x256 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | ref | 664 | ours | val | 15 | membership |
| exp-20261109-ref-s664 | 8x256 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | ref | 664 | ours | val | 16 | occurrence_frequency |
| exp-20261109-ref-s664 | 8x256 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | ref | 664 | ours | val | 17 | membership |
| exp-20261109-ref-s665 | 8x256 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | ref | 665 | ours | train_original_v1 | 14 | membership |
| exp-20261109-ref-s665 | 8x256 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | ref | 665 | ours | train_original_v1 | 15 | membership |
| exp-20261109-ref-s665 | 8x256 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | ref | 665 | ours | train_original_v1 | 16 | occurrence_frequency |
| exp-20261109-ref-s665 | 8x256 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | ref | 665 | ours | train_original_v1 | 17 | membership |
| exp-20261109-ref-s665 | 8x256 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | ref | 665 | ours | train_original_v1 | 14 | membership |
| exp-20261109-ref-s665 | 8x256 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | ref | 665 | ours | train_original_v1 | 15 | membership |
| exp-20261109-ref-s665 | 8x256 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | ref | 665 | ours | train_original_v1 | 16 | occurrence_frequency |
| exp-20261109-ref-s665 | 8x256 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | ref | 665 | ours | train_original_v1 | 17 | membership |
| exp-20261109-ref-s665 | 8x256 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | ref | 665 | ours | train_cleaned | 14 | membership |
| exp-20261109-ref-s665 | 8x256 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | ref | 665 | ours | train_cleaned | 15 | membership |
| exp-20261109-ref-s665 | 8x256 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | ref | 665 | ours | train_cleaned | 16 | occurrence_frequency |
| exp-20261109-ref-s665 | 8x256 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | ref | 665 | ours | train_cleaned | 17 | membership |
| exp-20261109-ref-s665 | 8x256 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | ref | 665 | ours | train_cleaned | 14 | membership |
| exp-20261109-ref-s665 | 8x256 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | ref | 665 | ours | train_cleaned | 15 | membership |
| exp-20261109-ref-s665 | 8x256 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | ref | 665 | ours | train_cleaned | 16 | occurrence_frequency |
| exp-20261109-ref-s665 | 8x256 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | ref | 665 | ours | train_cleaned | 17 | membership |
| exp-20261109-ref-s665 | 8x256 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | ref | 665 | ours | val | 14 | membership |
| exp-20261109-ref-s665 | 8x256 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | ref | 665 | ours | val | 15 | membership |
| exp-20261109-ref-s665 | 8x256 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | ref | 665 | ours | val | 16 | occurrence_frequency |
| exp-20261109-ref-s665 | 8x256 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | ref | 665 | ours | val | 17 | membership |
| exp-20261109-ref-s665 | 8x256 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | ref | 665 | ours | val | 14 | membership |
| exp-20261109-ref-s665 | 8x256 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | ref | 665 | ours | val | 15 | membership |
| exp-20261109-ref-s665 | 8x256 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | ref | 665 | ours | val | 16 | occurrence_frequency |
| exp-20261109-ref-s665 | 8x256 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | ref | 665 | ours | val | 17 | membership |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | deep_backbone | 661 | ours | train_original_v1 | 14 | membership |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | deep_backbone | 661 | ours | train_original_v1 | 15 | membership |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | deep_backbone | 661 | ours | train_original_v1 | 16 | occurrence_frequency |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | deep_backbone | 661 | ours | train_original_v1 | 17 | membership |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | deep_backbone | 661 | ours | train_original_v1 | 14 | membership |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | deep_backbone | 661 | ours | train_original_v1 | 15 | membership |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | deep_backbone | 661 | ours | train_original_v1 | 16 | occurrence_frequency |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | deep_backbone | 661 | ours | train_original_v1 | 17 | membership |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | deep_backbone | 661 | ours | train_cleaned | 14 | membership |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | deep_backbone | 661 | ours | train_cleaned | 15 | membership |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | deep_backbone | 661 | ours | train_cleaned | 16 | occurrence_frequency |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | deep_backbone | 661 | ours | train_cleaned | 17 | membership |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | deep_backbone | 661 | ours | train_cleaned | 14 | membership |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | deep_backbone | 661 | ours | train_cleaned | 15 | membership |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | deep_backbone | 661 | ours | train_cleaned | 16 | occurrence_frequency |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | deep_backbone | 661 | ours | train_cleaned | 17 | membership |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | deep_backbone | 661 | ours | val | 14 | membership |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | deep_backbone | 661 | ours | val | 15 | membership |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | deep_backbone | 661 | ours | val | 16 | occurrence_frequency |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | deep_backbone | 661 | ours | val | 17 | membership |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | deep_backbone | 661 | ours | val | 14 | membership |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | deep_backbone | 661 | ours | val | 15 | membership |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | deep_backbone | 661 | ours | val | 16 | occurrence_frequency |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | deep_backbone | 661 | ours | val | 17 | membership |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | deep_backbone | 662 | ours | train_original_v1 | 14 | membership |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | deep_backbone | 662 | ours | train_original_v1 | 15 | membership |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | deep_backbone | 662 | ours | train_original_v1 | 16 | occurrence_frequency |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | deep_backbone | 662 | ours | train_original_v1 | 17 | membership |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | deep_backbone | 662 | ours | train_original_v1 | 14 | membership |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | deep_backbone | 662 | ours | train_original_v1 | 15 | membership |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | deep_backbone | 662 | ours | train_original_v1 | 16 | occurrence_frequency |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | deep_backbone | 662 | ours | train_original_v1 | 17 | membership |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | deep_backbone | 662 | ours | train_cleaned | 14 | membership |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | deep_backbone | 662 | ours | train_cleaned | 15 | membership |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | deep_backbone | 662 | ours | train_cleaned | 16 | occurrence_frequency |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | deep_backbone | 662 | ours | train_cleaned | 17 | membership |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | deep_backbone | 662 | ours | train_cleaned | 14 | membership |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | deep_backbone | 662 | ours | train_cleaned | 15 | membership |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | deep_backbone | 662 | ours | train_cleaned | 16 | occurrence_frequency |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | deep_backbone | 662 | ours | train_cleaned | 17 | membership |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | deep_backbone | 662 | ours | val | 14 | membership |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | deep_backbone | 662 | ours | val | 15 | membership |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | deep_backbone | 662 | ours | val | 16 | occurrence_frequency |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | deep_backbone | 662 | ours | val | 17 | membership |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | deep_backbone | 662 | ours | val | 14 | membership |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | deep_backbone | 662 | ours | val | 15 | membership |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | deep_backbone | 662 | ours | val | 16 | occurrence_frequency |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | deep_backbone | 662 | ours | val | 17 | membership |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | deep_backbone | 663 | ours | train_original_v1 | 14 | membership |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | deep_backbone | 663 | ours | train_original_v1 | 15 | membership |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | deep_backbone | 663 | ours | train_original_v1 | 16 | occurrence_frequency |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | deep_backbone | 663 | ours | train_original_v1 | 17 | membership |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | deep_backbone | 663 | ours | train_original_v1 | 14 | membership |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | deep_backbone | 663 | ours | train_original_v1 | 15 | membership |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | deep_backbone | 663 | ours | train_original_v1 | 16 | occurrence_frequency |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | deep_backbone | 663 | ours | train_original_v1 | 17 | membership |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | deep_backbone | 663 | ours | train_cleaned | 14 | membership |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | deep_backbone | 663 | ours | train_cleaned | 15 | membership |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | deep_backbone | 663 | ours | train_cleaned | 16 | occurrence_frequency |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | deep_backbone | 663 | ours | train_cleaned | 17 | membership |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | deep_backbone | 663 | ours | train_cleaned | 14 | membership |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | deep_backbone | 663 | ours | train_cleaned | 15 | membership |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | deep_backbone | 663 | ours | train_cleaned | 16 | occurrence_frequency |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | deep_backbone | 663 | ours | train_cleaned | 17 | membership |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | deep_backbone | 663 | ours | val | 14 | membership |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | deep_backbone | 663 | ours | val | 15 | membership |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | deep_backbone | 663 | ours | val | 16 | occurrence_frequency |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | deep_backbone | 663 | ours | val | 17 | membership |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | deep_backbone | 663 | ours | val | 14 | membership |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | deep_backbone | 663 | ours | val | 15 | membership |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | deep_backbone | 663 | ours | val | 16 | occurrence_frequency |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | deep_backbone | 663 | ours | val | 17 | membership |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | deep_backbone | 664 | ours | train_original_v1 | 14 | membership |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | deep_backbone | 664 | ours | train_original_v1 | 15 | membership |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | deep_backbone | 664 | ours | train_original_v1 | 16 | occurrence_frequency |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | deep_backbone | 664 | ours | train_original_v1 | 17 | membership |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | deep_backbone | 664 | ours | train_original_v1 | 14 | membership |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | deep_backbone | 664 | ours | train_original_v1 | 15 | membership |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | deep_backbone | 664 | ours | train_original_v1 | 16 | occurrence_frequency |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | deep_backbone | 664 | ours | train_original_v1 | 17 | membership |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | deep_backbone | 664 | ours | train_cleaned | 14 | membership |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | deep_backbone | 664 | ours | train_cleaned | 15 | membership |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | deep_backbone | 664 | ours | train_cleaned | 16 | occurrence_frequency |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | deep_backbone | 664 | ours | train_cleaned | 17 | membership |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | deep_backbone | 664 | ours | train_cleaned | 14 | membership |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | deep_backbone | 664 | ours | train_cleaned | 15 | membership |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | deep_backbone | 664 | ours | train_cleaned | 16 | occurrence_frequency |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | deep_backbone | 664 | ours | train_cleaned | 17 | membership |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | deep_backbone | 664 | ours | val | 14 | membership |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | deep_backbone | 664 | ours | val | 15 | membership |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | deep_backbone | 664 | ours | val | 16 | occurrence_frequency |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | deep_backbone | 664 | ours | val | 17 | membership |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | deep_backbone | 664 | ours | val | 14 | membership |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | deep_backbone | 664 | ours | val | 15 | membership |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | deep_backbone | 664 | ours | val | 16 | occurrence_frequency |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | deep_backbone | 664 | ours | val | 17 | membership |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | deep_backbone | 665 | ours | train_original_v1 | 14 | membership |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | deep_backbone | 665 | ours | train_original_v1 | 15 | membership |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | deep_backbone | 665 | ours | train_original_v1 | 16 | occurrence_frequency |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | deep_backbone | 665 | ours | train_original_v1 | 17 | membership |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | deep_backbone | 665 | ours | train_original_v1 | 14 | membership |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | deep_backbone | 665 | ours | train_original_v1 | 15 | membership |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | deep_backbone | 665 | ours | train_original_v1 | 16 | occurrence_frequency |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | deep_backbone | 665 | ours | train_original_v1 | 17 | membership |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | deep_backbone | 665 | ours | train_cleaned | 14 | membership |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | deep_backbone | 665 | ours | train_cleaned | 15 | membership |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | deep_backbone | 665 | ours | train_cleaned | 16 | occurrence_frequency |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | deep_backbone | 665 | ours | train_cleaned | 17 | membership |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | deep_backbone | 665 | ours | train_cleaned | 14 | membership |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | deep_backbone | 665 | ours | train_cleaned | 15 | membership |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | deep_backbone | 665 | ours | train_cleaned | 16 | occurrence_frequency |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | deep_backbone | 665 | ours | train_cleaned | 17 | membership |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | deep_backbone | 665 | ours | val | 14 | membership |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | deep_backbone | 665 | ours | val | 15 | membership |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | deep_backbone | 665 | ours | val | 16 | occurrence_frequency |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | deep_backbone | 665 | ours | val | 17 | membership |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | deep_backbone | 665 | ours | val | 14 | membership |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | deep_backbone | 665 | ours | val | 15 | membership |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | deep_backbone | 665 | ours | val | 16 | occurrence_frequency |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | deep_backbone | 665 | ours | val | 17 | membership |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | shallow_backbone | 661 | ours | train_original_v1 | 14 | membership |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | shallow_backbone | 661 | ours | train_original_v1 | 15 | membership |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | shallow_backbone | 661 | ours | train_original_v1 | 16 | occurrence_frequency |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | shallow_backbone | 661 | ours | train_original_v1 | 17 | membership |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | shallow_backbone | 661 | ours | train_original_v1 | 14 | membership |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | shallow_backbone | 661 | ours | train_original_v1 | 15 | membership |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | shallow_backbone | 661 | ours | train_original_v1 | 16 | occurrence_frequency |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | shallow_backbone | 661 | ours | train_original_v1 | 17 | membership |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | shallow_backbone | 661 | ours | train_cleaned | 14 | membership |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | shallow_backbone | 661 | ours | train_cleaned | 15 | membership |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | shallow_backbone | 661 | ours | train_cleaned | 16 | occurrence_frequency |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | shallow_backbone | 661 | ours | train_cleaned | 17 | membership |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | shallow_backbone | 661 | ours | train_cleaned | 14 | membership |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | shallow_backbone | 661 | ours | train_cleaned | 15 | membership |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | shallow_backbone | 661 | ours | train_cleaned | 16 | occurrence_frequency |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | shallow_backbone | 661 | ours | train_cleaned | 17 | membership |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | shallow_backbone | 661 | ours | val | 14 | membership |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | shallow_backbone | 661 | ours | val | 15 | membership |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | shallow_backbone | 661 | ours | val | 16 | occurrence_frequency |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | shallow_backbone | 661 | ours | val | 17 | membership |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | shallow_backbone | 661 | ours | val | 14 | membership |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | shallow_backbone | 661 | ours | val | 15 | membership |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | shallow_backbone | 661 | ours | val | 16 | occurrence_frequency |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | shallow_backbone | 661 | ours | val | 17 | membership |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | shallow_backbone | 662 | ours | train_original_v1 | 14 | membership |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | shallow_backbone | 662 | ours | train_original_v1 | 15 | membership |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | shallow_backbone | 662 | ours | train_original_v1 | 16 | occurrence_frequency |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | shallow_backbone | 662 | ours | train_original_v1 | 17 | membership |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | shallow_backbone | 662 | ours | train_original_v1 | 14 | membership |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | shallow_backbone | 662 | ours | train_original_v1 | 15 | membership |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | shallow_backbone | 662 | ours | train_original_v1 | 16 | occurrence_frequency |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | shallow_backbone | 662 | ours | train_original_v1 | 17 | membership |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | shallow_backbone | 662 | ours | train_cleaned | 14 | membership |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | shallow_backbone | 662 | ours | train_cleaned | 15 | membership |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | shallow_backbone | 662 | ours | train_cleaned | 16 | occurrence_frequency |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | shallow_backbone | 662 | ours | train_cleaned | 17 | membership |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | shallow_backbone | 662 | ours | train_cleaned | 14 | membership |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | shallow_backbone | 662 | ours | train_cleaned | 15 | membership |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | shallow_backbone | 662 | ours | train_cleaned | 16 | occurrence_frequency |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | shallow_backbone | 662 | ours | train_cleaned | 17 | membership |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | shallow_backbone | 662 | ours | val | 14 | membership |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | shallow_backbone | 662 | ours | val | 15 | membership |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | shallow_backbone | 662 | ours | val | 16 | occurrence_frequency |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | shallow_backbone | 662 | ours | val | 17 | membership |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | shallow_backbone | 662 | ours | val | 14 | membership |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | shallow_backbone | 662 | ours | val | 15 | membership |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | shallow_backbone | 662 | ours | val | 16 | occurrence_frequency |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | shallow_backbone | 662 | ours | val | 17 | membership |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | shallow_backbone | 663 | ours | train_original_v1 | 14 | membership |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | shallow_backbone | 663 | ours | train_original_v1 | 15 | membership |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | shallow_backbone | 663 | ours | train_original_v1 | 16 | occurrence_frequency |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | shallow_backbone | 663 | ours | train_original_v1 | 17 | membership |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | shallow_backbone | 663 | ours | train_original_v1 | 14 | membership |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | shallow_backbone | 663 | ours | train_original_v1 | 15 | membership |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | shallow_backbone | 663 | ours | train_original_v1 | 16 | occurrence_frequency |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | shallow_backbone | 663 | ours | train_original_v1 | 17 | membership |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | shallow_backbone | 663 | ours | train_cleaned | 14 | membership |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | shallow_backbone | 663 | ours | train_cleaned | 15 | membership |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | shallow_backbone | 663 | ours | train_cleaned | 16 | occurrence_frequency |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | shallow_backbone | 663 | ours | train_cleaned | 17 | membership |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | shallow_backbone | 663 | ours | train_cleaned | 14 | membership |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | shallow_backbone | 663 | ours | train_cleaned | 15 | membership |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | shallow_backbone | 663 | ours | train_cleaned | 16 | occurrence_frequency |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | shallow_backbone | 663 | ours | train_cleaned | 17 | membership |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | shallow_backbone | 663 | ours | val | 14 | membership |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | shallow_backbone | 663 | ours | val | 15 | membership |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | shallow_backbone | 663 | ours | val | 16 | occurrence_frequency |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | shallow_backbone | 663 | ours | val | 17 | membership |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | shallow_backbone | 663 | ours | val | 14 | membership |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | shallow_backbone | 663 | ours | val | 15 | membership |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | shallow_backbone | 663 | ours | val | 16 | occurrence_frequency |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | shallow_backbone | 663 | ours | val | 17 | membership |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | shallow_backbone | 664 | ours | train_original_v1 | 14 | membership |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | shallow_backbone | 664 | ours | train_original_v1 | 15 | membership |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | shallow_backbone | 664 | ours | train_original_v1 | 16 | occurrence_frequency |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | shallow_backbone | 664 | ours | train_original_v1 | 17 | membership |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | shallow_backbone | 664 | ours | train_original_v1 | 14 | membership |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | shallow_backbone | 664 | ours | train_original_v1 | 15 | membership |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | shallow_backbone | 664 | ours | train_original_v1 | 16 | occurrence_frequency |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | shallow_backbone | 664 | ours | train_original_v1 | 17 | membership |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | shallow_backbone | 664 | ours | train_cleaned | 14 | membership |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | shallow_backbone | 664 | ours | train_cleaned | 15 | membership |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | shallow_backbone | 664 | ours | train_cleaned | 16 | occurrence_frequency |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | shallow_backbone | 664 | ours | train_cleaned | 17 | membership |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | shallow_backbone | 664 | ours | train_cleaned | 14 | membership |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | shallow_backbone | 664 | ours | train_cleaned | 15 | membership |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | shallow_backbone | 664 | ours | train_cleaned | 16 | occurrence_frequency |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | shallow_backbone | 664 | ours | train_cleaned | 17 | membership |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | shallow_backbone | 664 | ours | val | 14 | membership |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | shallow_backbone | 664 | ours | val | 15 | membership |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | shallow_backbone | 664 | ours | val | 16 | occurrence_frequency |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | shallow_backbone | 664 | ours | val | 17 | membership |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | shallow_backbone | 664 | ours | val | 14 | membership |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | shallow_backbone | 664 | ours | val | 15 | membership |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | shallow_backbone | 664 | ours | val | 16 | occurrence_frequency |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | shallow_backbone | 664 | ours | val | 17 | membership |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | shallow_backbone | 665 | ours | train_original_v1 | 14 | membership |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | shallow_backbone | 665 | ours | train_original_v1 | 15 | membership |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | shallow_backbone | 665 | ours | train_original_v1 | 16 | occurrence_frequency |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | shallow_backbone | 665 | ours | train_original_v1 | 17 | membership |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | shallow_backbone | 665 | ours | train_original_v1 | 14 | membership |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | shallow_backbone | 665 | ours | train_original_v1 | 15 | membership |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | shallow_backbone | 665 | ours | train_original_v1 | 16 | occurrence_frequency |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | shallow_backbone | 665 | ours | train_original_v1 | 17 | membership |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | shallow_backbone | 665 | ours | train_cleaned | 14 | membership |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | shallow_backbone | 665 | ours | train_cleaned | 15 | membership |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | shallow_backbone | 665 | ours | train_cleaned | 16 | occurrence_frequency |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | shallow_backbone | 665 | ours | train_cleaned | 17 | membership |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | shallow_backbone | 665 | ours | train_cleaned | 14 | membership |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | shallow_backbone | 665 | ours | train_cleaned | 15 | membership |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | shallow_backbone | 665 | ours | train_cleaned | 16 | occurrence_frequency |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | shallow_backbone | 665 | ours | train_cleaned | 17 | membership |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | shallow_backbone | 665 | ours | val | 14 | membership |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | shallow_backbone | 665 | ours | val | 15 | membership |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | shallow_backbone | 665 | ours | val | 16 | occurrence_frequency |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | shallow_backbone | 665 | ours | val | 17 | membership |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | shallow_backbone | 665 | ours | val | 14 | membership |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | shallow_backbone | 665 | ours | val | 15 | membership |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | shallow_backbone | 665 | ours | val | 16 | occurrence_frequency |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | shallow_backbone | 665 | ours | val | 17 | membership |

| model | configuration | metric | decoding | role | k | corpus | value | mean_zero_filled | undefined_count | excluded_items | genuine_empty_items |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| exp-20261109-ref-s661 | 8x256 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.162743 | 0.162743 | 0 | 0 | 0 |
| exp-20261109-ref-s661 | 8x256 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.18371943 | 0.18371943 | 0 | 0 | 0 |
| exp-20261109-ref-s661 | 8x256 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.080013391 | 0.080013391 | 0 | 0 | 0 |
| exp-20261109-ref-s661 | 8x256 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.41131667 | 0.41131667 | 0 | 0 | 0 |
| exp-20261109-ref-s661 | 8x256 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.077985375 | 0.077985375 | 0 | 0 | 0 |
| exp-20261109-ref-s661 | 8x256 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.087047742 | 0.087047742 | 0 | 0 | 0 |
| exp-20261109-ref-s661 | 8x256 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.31190998 | 0.31190998 | 0 | 0 | 0 |
| exp-20261109-ref-s661 | 8x256 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.24631201 | 0.24631201 | 0 | 0 | 0 |
| exp-20261109-ref-s661 | 8x256 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.17211109 | 0.17211109 | 0 | 0 | 0 |
| exp-20261109-ref-s661 | 8x256 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.18727175 | 0.18727175 | 0 | 0 | 0 |
| exp-20261109-ref-s661 | 8x256 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.077726751 | 0.077726751 | 0 | 0 | 0 |
| exp-20261109-ref-s661 | 8x256 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.42344261 | 0.42344261 | 0 | 0 | 0 |
| exp-20261109-ref-s661 | 8x256 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.096231316 | 0.096231316 | 0 | 0 | 0 |
| exp-20261109-ref-s661 | 8x256 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.089061016 | 0.089061016 | 0 | 0 | 0 |
| exp-20261109-ref-s661 | 8x256 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.2906988 | 0.2906988 | 0 | 0 | 0 |
| exp-20261109-ref-s661 | 8x256 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.25933981 | 0.25933981 | 0 | 0 | 0 |
| exp-20261109-ref-s661 | 8x256 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.16345743 | 0.16345743 | 0 | 0 | 0 |
| exp-20261109-ref-s661 | 8x256 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.1877291 | 0.1877291 | 0 | 0 | 0 |
| exp-20261109-ref-s661 | 8x256 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.065253952 | 0.065253952 | 0 | 0 | 0 |
| exp-20261109-ref-s661 | 8x256 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.4261394 | 0.4261394 | 0 | 0 | 0 |
| exp-20261109-ref-s661 | 8x256 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.092083983 | 0.092083983 | 0 | 0 | 0 |
| exp-20261109-ref-s661 | 8x256 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.092130138 | 0.092130138 | 0 | 0 | 0 |
| exp-20261109-ref-s661 | 8x256 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.29621169 | 0.29621169 | 0 | 0 | 0 |
| exp-20261109-ref-s661 | 8x256 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.26559447 | 0.26559447 | 0 | 0 | 0 |
| exp-20261109-ref-s662 | 8x256 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.17434564 | 0.17434564 | 0 | 0 | 0 |
| exp-20261109-ref-s662 | 8x256 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.19116637 | 0.19116637 | 0 | 0 | 0 |
| exp-20261109-ref-s662 | 8x256 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.095759833 | 0.095759833 | 0 | 0 | 0 |
| exp-20261109-ref-s662 | 8x256 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.42063485 | 0.42063485 | 0 | 0 | 0 |
| exp-20261109-ref-s662 | 8x256 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.088100805 | 0.088100805 | 0 | 0 | 0 |
| exp-20261109-ref-s662 | 8x256 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.084127954 | 0.084127954 | 0 | 0 | 0 |
| exp-20261109-ref-s662 | 8x256 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.32152785 | 0.32152785 | 0 | 0 | 0 |
| exp-20261109-ref-s662 | 8x256 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.2581945 | 0.2581945 | 0 | 0 | 0 |
| exp-20261109-ref-s662 | 8x256 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.16830774 | 0.16830774 | 0 | 0 | 0 |
| exp-20261109-ref-s662 | 8x256 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.17718585 | 0.17718585 | 0 | 0 | 0 |
| exp-20261109-ref-s662 | 8x256 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.10043369 | 0.10043369 | 0 | 0 | 0 |
| exp-20261109-ref-s662 | 8x256 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.42723647 | 0.42723647 | 0 | 0 | 0 |
| exp-20261109-ref-s662 | 8x256 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.082354006 | 0.082354006 | 0 | 0 | 0 |
| exp-20261109-ref-s662 | 8x256 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.083746888 | 0.083746888 | 0 | 0 | 0 |
| exp-20261109-ref-s662 | 8x256 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.32324731 | 0.32324731 | 0 | 0 | 0 |
| exp-20261109-ref-s662 | 8x256 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.25851676 | 0.25851676 | 0 | 0 | 0 |
| exp-20261109-ref-s662 | 8x256 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.17147477 | 0.17147477 | 0 | 0 | 0 |
| exp-20261109-ref-s662 | 8x256 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.18759402 | 0.18759402 | 0 | 0 | 0 |
| exp-20261109-ref-s662 | 8x256 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.087454565 | 0.087454565 | 0 | 0 | 0 |
| exp-20261109-ref-s662 | 8x256 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.42191123 | 0.42191123 | 0 | 0 | 0 |
| exp-20261109-ref-s662 | 8x256 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.084510947 | 0.084510947 | 0 | 0 | 0 |
| exp-20261109-ref-s662 | 8x256 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.090955577 | 0.090955577 | 0 | 0 | 0 |
| exp-20261109-ref-s662 | 8x256 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.31176174 | 0.31176174 | 0 | 0 | 0 |
| exp-20261109-ref-s662 | 8x256 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.25625202 | 0.25625202 | 0 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.17336594 | 0.17336594 | 0 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.1850065 | 0.1850065 | 0 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.08 | 0.08 | 0 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.43565496 | 0.43565496 | 0 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.092251632 | 0.092251632 | 0 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.0864149 | 0.0864149 | 0 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.31428871 | 0.31428871 | 0 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.26877172 | 0.26877172 | 0 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.16977908 | 0.16977908 | 0 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.19162053 | 0.19162053 | 0 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.07843356 | 0.07843356 | 0 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.4281976 | 0.4281976 | 0 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.091645466 | 0.091645466 | 0 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.093052193 | 0.093052193 | 0 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.30609935 | 0.30609935 | 0 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.2692595 | 0.2692595 | 0 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.16298031 | 0.16298031 | 0 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.18689019 | 0.18689019 | 0 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.071081478 | 0.071081478 | 0 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.42490207 | 0.42490207 | 0 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.092992087 | 0.092992087 | 0 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.097927347 | 0.097927347 | 0 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.29493892 | 0.29493892 | 0 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.2687778 | 0.2687778 | 0 | 0 | 0 |
| exp-20261109-ref-s664 | 8x256 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.16901398 | 0.16901398 | 0 | 0 | 0 |
| exp-20261109-ref-s664 | 8x256 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.17293804 | 0.17293804 | 0 | 0 | 0 |
| exp-20261109-ref-s664 | 8x256 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.098512558 | 0.098512558 | 0 | 0 | 0 |
| exp-20261109-ref-s664 | 8x256 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.43012195 | 0.43012195 | 0 | 0 | 0 |
| exp-20261109-ref-s664 | 8x256 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.096099317 | 0.096099317 | 0 | 0 | 0 |
| exp-20261109-ref-s664 | 8x256 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.078599579 | 0.078599579 | 0 | 0 | 0 |
| exp-20261109-ref-s664 | 8x256 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.30920259 | 0.30920259 | 0 | 0 | 0 |
| exp-20261109-ref-s664 | 8x256 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.27227521 | 0.27227521 | 0 | 0 | 0 |
| exp-20261109-ref-s664 | 8x256 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.17226753 | 0.17226753 | 0 | 0 | 0 |
| exp-20261109-ref-s664 | 8x256 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.18601513 | 0.18601513 | 0 | 0 | 0 |
| exp-20261109-ref-s664 | 8x256 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.08953806 | 0.08953806 | 0 | 0 | 0 |
| exp-20261109-ref-s664 | 8x256 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.42708434 | 0.42708434 | 0 | 0 | 0 |
| exp-20261109-ref-s664 | 8x256 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.096945548 | 0.096945548 | 0 | 0 | 0 |
| exp-20261109-ref-s664 | 8x256 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.088931951 | 0.088931951 | 0 | 0 | 0 |
| exp-20261109-ref-s664 | 8x256 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.29708631 | 0.29708631 | 0 | 0 | 0 |
| exp-20261109-ref-s664 | 8x256 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.27303438 | 0.27303438 | 0 | 0 | 0 |
| exp-20261109-ref-s664 | 8x256 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.17198524 | 0.17198524 | 0 | 0 | 0 |
| exp-20261109-ref-s664 | 8x256 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.1843588 | 0.1843588 | 0 | 0 | 0 |
| exp-20261109-ref-s664 | 8x256 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.075360958 | 0.075360958 | 0 | 0 | 0 |
| exp-20261109-ref-s664 | 8x256 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.41955152 | 0.41955152 | 0 | 0 | 0 |
| exp-20261109-ref-s664 | 8x256 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.092535467 | 0.092535467 | 0 | 0 | 0 |
| exp-20261109-ref-s664 | 8x256 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.091672122 | 0.091672122 | 0 | 0 | 0 |
| exp-20261109-ref-s664 | 8x256 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.3051982 | 0.3051982 | 0 | 0 | 0 |
| exp-20261109-ref-s664 | 8x256 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.27095946 | 0.27095946 | 0 | 0 | 0 |
| exp-20261109-ref-s665 | 8x256 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.17877086 | 0.17877086 | 0 | 0 | 0 |
| exp-20261109-ref-s665 | 8x256 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.19668922 | 0.19668922 | 0 | 0 | 0 |
| exp-20261109-ref-s665 | 8x256 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.082832412 | 0.082832412 | 0 | 0 | 0 |
| exp-20261109-ref-s665 | 8x256 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.42510033 | 0.42510033 | 0 | 0 | 0 |
| exp-20261109-ref-s665 | 8x256 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.087364402 | 0.087364402 | 0 | 0 | 0 |
| exp-20261109-ref-s665 | 8x256 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.082971247 | 0.082971247 | 0 | 0 | 0 |
| exp-20261109-ref-s665 | 8x256 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.29891125 | 0.29891125 | 0 | 0 | 0 |
| exp-20261109-ref-s665 | 8x256 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.27676358 | 0.27676358 | 0 | 0 | 0 |
| exp-20261109-ref-s665 | 8x256 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.15578422 | 0.15578422 | 0 | 0 | 0 |
| exp-20261109-ref-s665 | 8x256 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.17897406 | 0.17897406 | 0 | 0 | 0 |
| exp-20261109-ref-s665 | 8x256 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.081460023 | 0.081460023 | 0 | 0 | 0 |
| exp-20261109-ref-s665 | 8x256 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.41986662 | 0.41986662 | 0 | 0 | 0 |
| exp-20261109-ref-s665 | 8x256 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.091035454 | 0.091035454 | 0 | 0 | 0 |
| exp-20261109-ref-s665 | 8x256 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.083411299 | 0.083411299 | 0 | 0 | 0 |
| exp-20261109-ref-s665 | 8x256 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.3126726 | 0.3126726 | 0 | 0 | 0 |
| exp-20261109-ref-s665 | 8x256 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.26424702 | 0.26424702 | 0 | 0 | 0 |
| exp-20261109-ref-s665 | 8x256 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.1595222 | 0.1595222 | 0 | 0 | 0 |
| exp-20261109-ref-s665 | 8x256 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.17641906 | 0.17641906 | 0 | 0 | 0 |
| exp-20261109-ref-s665 | 8x256 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.093512142 | 0.093512142 | 0 | 0 | 0 |
| exp-20261109-ref-s665 | 8x256 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.42776595 | 0.42776595 | 0 | 0 | 0 |
| exp-20261109-ref-s665 | 8x256 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.089229482 | 0.089229482 | 0 | 0 | 0 |
| exp-20261109-ref-s665 | 8x256 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.092958325 | 0.092958325 | 0 | 0 | 0 |
| exp-20261109-ref-s665 | 8x256 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.29356061 | 0.29356061 | 0 | 0 | 0 |
| exp-20261109-ref-s665 | 8x256 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.27087086 | 0.27087086 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.1769071 | 0.1769071 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.19986072 | 0.19986072 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.080291055 | 0.080291055 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.43726803 | 0.43726803 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.088835506 | 0.088835506 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.091278528 | 0.091278528 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.31873083 | 0.31873083 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.25599969 | 0.25599969 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.1600906 | 0.1600906 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.18600272 | 0.18600272 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.075640595 | 0.075640595 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.42231812 | 0.42231812 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.082580582 | 0.082580582 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.085531252 | 0.085531252 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.32342221 | 0.32342221 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.25027633 | 0.25027633 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.15778903 | 0.15778903 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.18336873 | 0.18336873 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.079538769 | 0.079538769 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.43433796 | 0.43433796 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.086373098 | 0.086373098 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.090520245 | 0.090520245 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.30842105 | 0.30842105 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.25975612 | 0.25975612 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.15887245 | 0.15887245 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.18464185 | 0.18464185 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.077369215 | 0.077369215 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.43126681 | 0.43126681 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.080798271 | 0.080798271 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.082131607 | 0.082131607 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.33714228 | 0.33714228 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.25830049 | 0.25830049 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.17818141 | 0.17818141 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.1780703 | 0.1780703 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.08741737 | 0.08741737 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.43849677 | 0.43849677 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.092136021 | 0.092136021 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.085558194 | 0.085558194 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.33882729 | 0.33882729 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.25517198 | 0.25517198 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.17130846 | 0.17130846 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.19260893 | 0.19260893 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.069381599 | 0.069381599 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.42013317 | 0.42013317 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.082749052 | 0.082749052 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.089478248 | 0.089478248 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.31510821 | 0.31510821 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.25931052 | 0.25931052 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.16693513 | 0.16693513 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.18025865 | 0.18025865 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.079540282 | 0.079540282 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.43083354 | 0.43083354 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.081106202 | 0.081106202 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.085112336 | 0.085112336 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.32335215 | 0.32335215 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.25493702 | 0.25493702 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.16478369 | 0.16478369 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.18761187 | 0.18761187 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.07275321 | 0.07275321 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.43408394 | 0.43408394 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.088488796 | 0.088488796 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.089205221 | 0.089205221 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.32605459 | 0.32605459 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.25857499 | 0.25857499 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.15478992 | 0.15478992 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.18928231 | 0.18928231 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.082406584 | 0.082406584 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.42395449 | 0.42395449 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.084079263 | 0.084079263 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.09053059 | 0.09053059 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.3058346 | 0.3058346 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.25704576 | 0.25704576 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.16221746 | 0.16221746 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.21248874 | 0.21248874 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.085440181 | 0.085440181 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.42949548 | 0.42949548 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.077249783 | 0.077249783 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.084598133 | 0.084598133 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.3313447 | 0.3313447 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.24513459 | 0.24513459 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.15732362 | 0.15732362 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.18511336 | 0.18511336 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.064818024 | 0.064818024 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.44078892 | 0.44078892 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.08224784 | 0.08224784 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.08212602 | 0.08212602 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.32880738 | 0.32880738 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.25591007 | 0.25591007 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.16201338 | 0.16201338 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.18974725 | 0.18974725 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.075123707 | 0.075123707 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.4288863 | 0.4288863 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.076503299 | 0.076503299 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.089362225 | 0.089362225 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.30585106 | 0.30585106 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.26367443 | 0.26367443 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.15893897 | 0.15893897 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.20086469 | 0.20086469 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.075488455 | 0.075488455 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.41814824 | 0.41814824 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.093876115 | 0.093876115 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.086623063 | 0.086623063 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.31402471 | 0.31402471 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.25888825 | 0.25888825 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.16417792 | 0.16417792 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.19006152 | 0.19006152 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.071577561 | 0.071577561 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.4352876 | 0.4352876 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.088667597 | 0.088667597 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.085659556 | 0.085659556 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.31393158 | 0.31393158 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.26148916 | 0.26148916 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.15443302 | 0.15443302 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.17706687 | 0.17706687 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.077416451 | 0.077416451 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.43084473 | 0.43084473 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.083312573 | 0.083312573 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.090809648 | 0.090809648 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.3051648 | 0.3051648 | 0 | 0 | 0 |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.26137255 | 0.26137255 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.16830257 | 0.16830257 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.18581223 | 0.18581223 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.075932049 | 0.075932049 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.42564028 | 0.42564028 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.096342717 | 0.096342717 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.089058422 | 0.089058422 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.29437823 | 0.29437823 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.27880274 | 0.27880274 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.16934349 | 0.16934349 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.17893515 | 0.17893515 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.087608261 | 0.087608261 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.42263254 | 0.42263254 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.087997616 | 0.087997616 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.092692291 | 0.092692291 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.30047195 | 0.30047195 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.26692977 | 0.26692977 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.15764596 | 0.15764596 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.17252144 | 0.17252144 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.076864618 | 0.076864618 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.41162238 | 0.41162238 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.093006822 | 0.093006822 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.088978302 | 0.088978302 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.29387595 | 0.29387595 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.25997628 | 0.25997628 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.1768267 | 0.1768267 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.16318038 | 0.16318038 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.090469525 | 0.090469525 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.42883821 | 0.42883821 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.086143064 | 0.086143064 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.086402835 | 0.086402835 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.32260287 | 0.32260287 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.25530775 | 0.25530775 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.17026559 | 0.17026559 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.17348839 | 0.17348839 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.091469566 | 0.091469566 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.4226315 | 0.4226315 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.089828947 | 0.089828947 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.083396427 | 0.083396427 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.30470465 | 0.30470465 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.25972138 | 0.25972138 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.16513724 | 0.16513724 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.18163011 | 0.18163011 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.085692836 | 0.085692836 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.40701388 | 0.40701388 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.086724073 | 0.086724073 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.088734836 | 0.088734836 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.31679624 | 0.31679624 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.26399095 | 0.26399095 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.16434596 | 0.16434596 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.1853057 | 0.1853057 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.07996158 | 0.07996158 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.4356134 | 0.4356134 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.093091184 | 0.093091184 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.093735623 | 0.093735623 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.30905512 | 0.30905512 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.2691114 | 0.2691114 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.16949066 | 0.16949066 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.17764222 | 0.17764222 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.069876336 | 0.069876336 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.41459537 | 0.41459537 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.098576178 | 0.098576178 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.097068435 | 0.097068435 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.2808691 | 0.2808691 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.27843927 | 0.27843927 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.16127525 | 0.16127525 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.18168859 | 0.18168859 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.070470588 | 0.070470588 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.42226025 | 0.42226025 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.090668178 | 0.090668178 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.095910611 | 0.095910611 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.27712946 | 0.27712946 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.2754521 | 0.2754521 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.1713501 | 0.1713501 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.19500855 | 0.19500855 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.097014925 | 0.097014925 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.41855161 | 0.41855161 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.092453772 | 0.092453772 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.08444323 | 0.08444323 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.30709227 | 0.30709227 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.26728868 | 0.26728868 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.16476032 | 0.16476032 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.17864985 | 0.17864985 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.070776974 | 0.070776974 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.41290886 | 0.41290886 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.096036827 | 0.096036827 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.088922312 | 0.088922312 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.30077922 | 0.30077922 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.26410906 | 0.26410906 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.17781159 | 0.17781159 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.1701795 | 0.1701795 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.079358196 | 0.079358196 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.41637079 | 0.41637079 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.096242845 | 0.096242845 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.08594245 | 0.08594245 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.28619966 | 0.28619966 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.26162294 | 0.26162294 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.17184479 | 0.17184479 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.1768574 | 0.1768574 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.078150117 | 0.078150117 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.42201802 | 0.42201802 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.091597202 | 0.091597202 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.087411073 | 0.087411073 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.31855129 | 0.31855129 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.27231618 | 0.27231618 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.17899133 | 0.17899133 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.17073773 | 0.17073773 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.085190804 | 0.085190804 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.43041341 | 0.43041341 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.086243869 | 0.086243869 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.087542543 | 0.087542543 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.32538737 | 0.32538737 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.25563453 | 0.25563453 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | own_original | 0.15991767 | 0.15991767 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | same_run_neighbours | 0.17644016 | 0.17644016 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | original_v1_train | 0.075851219 | 0.075851219 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | original_v1_train | 0.41518668 | 0.41518668 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | own_original | 0.089233385 | 0.089233385 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | same_run_neighbours | 0.091450698 | 0.091450698 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | original_v1_train | 0.31470429 | 0.31470429 | 0 | 0 | 0 |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | original_v1_train | 0.26955153 | 0.26955153 | 0 | 0 | 0 |

| model | configuration | metric | decoding | role | k | eligible_items | measure | bin_left | bin_right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| exp-20261109-ref-s661 | 8x256 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261109-ref-s661 | 8x256 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261109-ref-s661 | 8x256 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261109-ref-s661 | 8x256 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261109-ref-s661 | 8x256 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261109-ref-s661 | 8x256 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261109-ref-s661 | 8x256 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261109-ref-s662 | 8x256 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261109-ref-s662 | 8x256 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261109-ref-s662 | 8x256 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261109-ref-s662 | 8x256 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261109-ref-s662 | 8x256 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261109-ref-s662 | 8x256 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261109-ref-s663 | 8x256 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261109-ref-s663 | 8x256 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261109-ref-s663 | 8x256 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261109-ref-s663 | 8x256 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261109-ref-s663 | 8x256 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261109-ref-s663 | 8x256 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261109-ref-s664 | 8x256 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261109-ref-s664 | 8x256 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261109-ref-s664 | 8x256 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261109-ref-s664 | 8x256 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261109-ref-s664 | 8x256 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261109-ref-s664 | 8x256 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261109-ref-s665 | 8x256 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261109-ref-s665 | 8x256 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261109-ref-s665 | 8x256 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261109-ref-s665 | 8x256 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261109-ref-s665 | 8x256 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261109-ref-s665 | 8x256 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-deep_backbone-s661 | 14x192 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-deep_backbone-s662 | 14x192 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-deep_backbone-s663 | 14x192 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-deep_backbone-s664 | 14x192 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-deep_backbone-s665 | 14x192 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-shallow_backbone-s661 | 4x368 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-shallow_backbone-s662 | 4x368 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-shallow_backbone-s663 | 4x368 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-shallow_backbone-s664 | 4x368 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 100 | Nearest-story precision | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 100 | Ending precision | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 100 | Neighbor similarity | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 100 | Absent 4-grams | -10 | -9.6666667 |
| exp-20261116-shallow_backbone-s665 | 4x368 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 100 | Nearest-story precision | undefined | undefined |


## cohort_overlap_summary

Full table: [cohort_overlap_summary.csv](cohort_overlap_summary.csv).

| configuration | metric | decoding | role | k | condition | n | expected_n | seed_661 | seed_662 | seed_663 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 14x192 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | deep_backbone | 5 | 5 | 0.1600906 | 0.17818141 | 0.16478369 |
| 8x256 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | ref | 5 | 5 | 0.17211109 | 0.16830774 | 0.16977908 |
| 4x368 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | shallow_backbone | 5 | 5 | 0.16934349 | 0.17026559 | 0.16949066 |
| 14x192 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | deep_backbone | 5 | 5 | 0.18600272 | 0.1780703 | 0.18761187 |
| 8x256 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | ref | 5 | 5 | 0.18727175 | 0.17718585 | 0.19162053 |
| 4x368 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | shallow_backbone | 5 | 5 | 0.17893515 | 0.17348839 | 0.17764222 |
| 14x192 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | deep_backbone | 5 | 5 | 0.075640595 | 0.08741737 | 0.07275321 |
| 8x256 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | ref | 5 | 5 | 0.077726751 | 0.10043369 | 0.07843356 |
| 4x368 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | shallow_backbone | 5 | 5 | 0.087608261 | 0.091469566 | 0.069876336 |
| 14x192 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | deep_backbone | 5 | 5 | 0.42231812 | 0.43849677 | 0.43408394 |
| 8x256 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | ref | 5 | 5 | 0.42344261 | 0.42723647 | 0.4281976 |
| 4x368 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | shallow_backbone | 5 | 5 | 0.42263254 | 0.4226315 | 0.41459537 |
| 14x192 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | deep_backbone | 5 | 5 | 0.082580582 | 0.092136021 | 0.088488796 |
| 8x256 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | ref | 5 | 5 | 0.096231316 | 0.082354006 | 0.091645466 |
| 4x368 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | shallow_backbone | 5 | 5 | 0.087997616 | 0.089828947 | 0.098576178 |
| 14x192 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | deep_backbone | 5 | 5 | 0.085531252 | 0.085558194 | 0.089205221 |
| 8x256 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | ref | 5 | 5 | 0.089061016 | 0.083746888 | 0.093052193 |
| 4x368 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | shallow_backbone | 5 | 5 | 0.092692291 | 0.083396427 | 0.097068435 |
| 14x192 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | deep_backbone | 5 | 5 | 0.32342221 | 0.33882729 | 0.32605459 |
| 8x256 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | ref | 5 | 5 | 0.2906988 | 0.32324731 | 0.30609935 |
| 4x368 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | shallow_backbone | 5 | 5 | 0.30047195 | 0.30470465 | 0.2808691 |
| 14x192 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | deep_backbone | 5 | 5 | 0.25027633 | 0.25517198 | 0.25857499 |
| 8x256 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | ref | 5 | 5 | 0.25933981 | 0.25851676 | 0.2692595 |
| 4x368 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | shallow_backbone | 5 | 5 | 0.26692977 | 0.25972138 | 0.27843927 |
| 14x192 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | deep_backbone | 5 | 5 | 0.1769071 | 0.15887245 | 0.16693513 |
| 8x256 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | ref | 5 | 5 | 0.162743 | 0.17434564 | 0.17336594 |
| 4x368 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | shallow_backbone | 5 | 5 | 0.16830257 | 0.1768267 | 0.16434596 |
| 14x192 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | deep_backbone | 5 | 5 | 0.19986072 | 0.18464185 | 0.18025865 |
| 8x256 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | ref | 5 | 5 | 0.18371943 | 0.19116637 | 0.1850065 |
| 4x368 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | shallow_backbone | 5 | 5 | 0.18581223 | 0.16318038 | 0.1853057 |
| 14x192 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | deep_backbone | 5 | 5 | 0.080291055 | 0.077369215 | 0.079540282 |
| 8x256 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | ref | 5 | 5 | 0.080013391 | 0.095759833 | 0.08 |
| 4x368 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | shallow_backbone | 5 | 5 | 0.075932049 | 0.090469525 | 0.07996158 |
| 14x192 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | deep_backbone | 5 | 5 | 0.43726803 | 0.43126681 | 0.43083354 |
| 8x256 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | ref | 5 | 5 | 0.41131667 | 0.42063485 | 0.43565496 |
| 4x368 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | shallow_backbone | 5 | 5 | 0.42564028 | 0.42883821 | 0.4356134 |
| 14x192 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | deep_backbone | 5 | 5 | 0.088835506 | 0.080798271 | 0.081106202 |
| 8x256 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | ref | 5 | 5 | 0.077985375 | 0.088100805 | 0.092251632 |
| 4x368 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | shallow_backbone | 5 | 5 | 0.096342717 | 0.086143064 | 0.093091184 |
| 14x192 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | deep_backbone | 5 | 5 | 0.091278528 | 0.082131607 | 0.085112336 |
| 8x256 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | ref | 5 | 5 | 0.087047742 | 0.084127954 | 0.0864149 |
| 4x368 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | shallow_backbone | 5 | 5 | 0.089058422 | 0.086402835 | 0.093735623 |
| 14x192 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | deep_backbone | 5 | 5 | 0.31873083 | 0.33714228 | 0.32335215 |
| 8x256 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | ref | 5 | 5 | 0.31190998 | 0.32152785 | 0.31428871 |
| 4x368 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | shallow_backbone | 5 | 5 | 0.29437823 | 0.32260287 | 0.30905512 |
| 14x192 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | deep_backbone | 5 | 5 | 0.25599969 | 0.25830049 | 0.25493702 |
| 8x256 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | ref | 5 | 5 | 0.24631201 | 0.2581945 | 0.26877172 |
| 4x368 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | shallow_backbone | 5 | 5 | 0.27880274 | 0.25530775 | 0.2691114 |
| 14x192 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | deep_backbone | 5 | 5 | 0.15778903 | 0.17130846 | 0.15478992 |
| 8x256 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | ref | 5 | 5 | 0.16345743 | 0.17147477 | 0.16298031 |
| 4x368 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | shallow_backbone | 5 | 5 | 0.15764596 | 0.16513724 | 0.16127525 |
| 14x192 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | deep_backbone | 5 | 5 | 0.18336873 | 0.19260893 | 0.18928231 |
| 8x256 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | ref | 5 | 5 | 0.1877291 | 0.18759402 | 0.18689019 |
| 4x368 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | shallow_backbone | 5 | 5 | 0.17252144 | 0.18163011 | 0.18168859 |
| 14x192 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | deep_backbone | 5 | 5 | 0.079538769 | 0.069381599 | 0.082406584 |
| 8x256 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | ref | 5 | 5 | 0.065253952 | 0.087454565 | 0.071081478 |
| 4x368 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | shallow_backbone | 5 | 5 | 0.076864618 | 0.085692836 | 0.070470588 |
| 14x192 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | deep_backbone | 5 | 5 | 0.43433796 | 0.42013317 | 0.42395449 |
| 8x256 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | ref | 5 | 5 | 0.4261394 | 0.42191123 | 0.42490207 |
| 4x368 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | shallow_backbone | 5 | 5 | 0.41162238 | 0.40701388 | 0.42226025 |
| 14x192 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | deep_backbone | 5 | 5 | 0.086373098 | 0.082749052 | 0.084079263 |
| 8x256 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | ref | 5 | 5 | 0.092083983 | 0.084510947 | 0.092992087 |
| 4x368 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | shallow_backbone | 5 | 5 | 0.093006822 | 0.086724073 | 0.090668178 |
| 14x192 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | deep_backbone | 5 | 5 | 0.090520245 | 0.089478248 | 0.09053059 |
| 8x256 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | ref | 5 | 5 | 0.092130138 | 0.090955577 | 0.097927347 |
| 4x368 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | shallow_backbone | 5 | 5 | 0.088978302 | 0.088734836 | 0.095910611 |
| 14x192 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | deep_backbone | 5 | 5 | 0.30842105 | 0.31510821 | 0.3058346 |
| 8x256 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | ref | 5 | 5 | 0.29621169 | 0.31176174 | 0.29493892 |
| 4x368 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | shallow_backbone | 5 | 5 | 0.29387595 | 0.31679624 | 0.27712946 |
| 14x192 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | deep_backbone | 5 | 5 | 0.25975612 | 0.25931052 | 0.25704576 |
| 8x256 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | ref | 5 | 5 | 0.26559447 | 0.25625202 | 0.2687778 |
| 4x368 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | shallow_backbone | 5 | 5 | 0.25997628 | 0.26399095 | 0.2754521 |

| configuration | metric | decoding | role | k | seed_664 | seed_665 | status | mean | sd | measure |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 14x192 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 0.15732362 | 0.16417792 | complete | 0.16491145 | 0.0080228115 | Ending precision |
| 8x256 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 0.17226753 | 0.15578422 | complete | 0.16764993 | 0.0068371281 | Ending precision |
| 4x368 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 0.16476032 | 0.17899133 | complete | 0.17057028 | 0.0051825003 | Ending precision |
| 14x192 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 0.18511336 | 0.19006152 | complete | 0.18537195 | 0.0044941097 | Neighbor similarity |
| 8x256 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 0.18601513 | 0.17897406 | complete | 0.18421346 | 0.0060063003 | Neighbor similarity |
| 4x368 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 0.17864985 | 0.17073773 | complete | 0.17589067 | 0.0036150255 | Neighbor similarity |
| 14x192 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 0.064818024 | 0.071577561 | complete | 0.074441352 | 0.0082685364 | Absent 4-grams |
| 8x256 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 0.08953806 | 0.081460023 | complete | 0.085518417 | 0.0095655468 | Absent 4-grams |
| 4x368 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 0.070776974 | 0.085190804 | complete | 0.080984388 | 0.0099886025 | Absent 4-grams |
| 14x192 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 0.44078892 | 0.4352876 | complete | 0.43419507 | 0.0071458266 | Nearest-story precision |
| 8x256 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 0.42708434 | 0.41986662 | complete | 0.42516553 | 0.0034717066 | Nearest-story precision |
| 4x368 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 0.41290886 | 0.43041341 | complete | 0.42063634 | 0.0070668927 | Nearest-story precision |
| 14x192 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 0.08224784 | 0.088667597 | complete | 0.086824167 | 0.0042818161 | Ending precision |
| 8x256 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 0.096945548 | 0.091035454 | complete | 0.091642358 | 0.0058271818 | Ending precision |
| 4x368 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 0.096036827 | 0.086243869 | complete | 0.091736687 | 0.0053165076 | Ending precision |
| 14x192 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 0.08212602 | 0.085659556 | complete | 0.085616048 | 0.0025037417 | Neighbor similarity |
| 8x256 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 0.088931951 | 0.083411299 | complete | 0.087640669 | 0.0040625879 | Neighbor similarity |
| 4x368 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 0.088922312 | 0.087542543 | complete | 0.089924402 | 0.0051959192 | Neighbor similarity |
| 14x192 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 0.32880738 | 0.31393158 | complete | 0.32620861 | 0.0090069116 | Absent 4-grams |
| 8x256 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 0.29708631 | 0.3126726 | complete | 0.30596087 | 0.01280211 | Absent 4-grams |
| 4x368 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 0.30077922 | 0.32538737 | complete | 0.30244246 | 0.01584018 | Absent 4-grams |
| 14x192 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 0.25591007 | 0.26148916 | complete | 0.25628451 | 0.0041776427 | Nearest-story precision |
| 8x256 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 0.27303438 | 0.26424702 | complete | 0.2648795 | 0.0062701507 | Nearest-story precision |
| 4x368 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 0.26410906 | 0.25563453 | complete | 0.2649668 | 0.0086703827 | Nearest-story precision |
| 14x192 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 0.16221746 | 0.15893897 | complete | 0.16477422 | 0.0075381416 | Ending precision |
| 8x256 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 0.16901398 | 0.17877086 | complete | 0.17164788 | 0.0060663174 | Ending precision |
| 4x368 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 0.1713501 | 0.17184479 | complete | 0.17053403 | 0.0046166387 | Ending precision |
| 14x192 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 0.21248874 | 0.20086469 | complete | 0.19562293 | 0.013100913 | Neighbor similarity |
| 8x256 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 0.17293804 | 0.19668922 | complete | 0.18590391 | 0.0089121752 | Neighbor similarity |
| 4x368 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 0.19500855 | 0.1768574 | complete | 0.18123285 | 0.011962073 | Neighbor similarity |
| 14x192 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 0.085440181 | 0.075488455 | complete | 0.079625837 | 0.0037572165 | Absent 4-grams |
| 8x256 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 0.098512558 | 0.082832412 | complete | 0.087423639 | 0.0089938565 | Absent 4-grams |
| 4x368 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 0.097014925 | 0.078150117 | complete | 0.084305639 | 0.0090332409 | Absent 4-grams |
| 14x192 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 0.42949548 | 0.41814824 | complete | 0.42940242 | 0.0069652184 | Nearest-story precision |
| 8x256 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 0.43012195 | 0.42510033 | complete | 0.42456575 | 0.0092886755 | Nearest-story precision |
| 4x368 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 0.41855161 | 0.42201802 | complete | 0.42613231 | 0.0065545703 | Nearest-story precision |
| 14x192 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 0.077249783 | 0.093876115 | complete | 0.084373175 | 0.0067899565 | Ending precision |
| 8x256 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 0.096099317 | 0.087364402 | complete | 0.088360306 | 0.0067774086 | Ending precision |
| 4x368 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 0.092453772 | 0.091597202 | complete | 0.091925588 | 0.0036977713 | Ending precision |
| 14x192 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 0.084598133 | 0.086623063 | complete | 0.085948733 | 0.0033895268 | Neighbor similarity |
| 8x256 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 0.078599579 | 0.082971247 | complete | 0.083832284 | 0.0033622569 | Neighbor similarity |
| 4x368 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 0.08444323 | 0.087411073 | complete | 0.088210237 | 0.0035123002 | Neighbor similarity |
| 14x192 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 0.3313447 | 0.31402471 | complete | 0.32491893 | 0.0093559107 | Absent 4-grams |
| 8x256 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 0.30920259 | 0.29891125 | complete | 0.31116808 | 0.0082417625 | Absent 4-grams |
| 4x368 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 0.30709227 | 0.31855129 | complete | 0.31033596 | 0.011008861 | Absent 4-grams |
| 14x192 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 0.24513459 | 0.25888825 | complete | 0.25465201 | 0.0055618328 | Nearest-story precision |
| 8x256 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 0.27227521 | 0.27676358 | complete | 0.2644634 | 0.012243902 | Nearest-story precision |
| 4x368 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 0.26728868 | 0.27231618 | complete | 0.26856535 | 0.0086105293 | Nearest-story precision |
| 14x192 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 0.16201338 | 0.15443302 | complete | 0.16006676 | 0.0069809981 | Ending precision |
| 8x256 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 0.17198524 | 0.1595222 | complete | 0.16588399 | 0.0055514396 | Ending precision |
| 4x368 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | 0.17781159 | 0.15991767 | complete | 0.16435754 | 0.0079980865 | Ending precision |
| 14x192 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 0.18974725 | 0.17706687 | complete | 0.18641482 | 0.0062120355 | Neighbor similarity |
| 8x256 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 0.1843588 | 0.17641906 | complete | 0.18459824 | 0.0047693375 | Neighbor similarity |
| 4x368 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | 0.1701795 | 0.17644016 | complete | 0.17649196 | 0.0052206437 | Neighbor similarity |
| 14x192 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 0.075123707 | 0.077416451 | complete | 0.076773422 | 0.0049283302 | Absent 4-grams |
| 8x256 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 0.075360958 | 0.093512142 | complete | 0.078532619 | 0.011682136 | Absent 4-grams |
| 4x368 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | 0.079358196 | 0.075851219 | complete | 0.077647492 | 0.005545302 | Absent 4-grams |
| 14x192 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 0.4288863 | 0.43084473 | complete | 0.42763133 | 0.005626308 | Nearest-story precision |
| 8x256 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 0.41955152 | 0.42776595 | complete | 0.42405403 | 0.0033056922 | Nearest-story precision |
| 4x368 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | 0.41637079 | 0.41518668 | complete | 0.4144908 | 0.0056682289 | Nearest-story precision |
| 14x192 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 0.076503299 | 0.083312573 | complete | 0.082603457 | 0.0036784561 | Ending precision |
| 8x256 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 0.092535467 | 0.089229482 | complete | 0.090270393 | 0.0035384316 | Ending precision |
| 4x368 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | 0.096242845 | 0.089233385 | complete | 0.09117506 | 0.0036357983 | Ending precision |
| 14x192 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 0.089362225 | 0.090809648 | complete | 0.090140191 | 0.00066866024 | Neighbor similarity |
| 8x256 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 0.091672122 | 0.092958325 | complete | 0.093128702 | 0.0027792649 | Neighbor similarity |
| 4x368 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | 0.08594245 | 0.091450698 | complete | 0.09020338 | 0.0037396941 | Neighbor similarity |
| 14x192 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 0.30585106 | 0.3051648 | complete | 0.30807595 | 0.0041237224 | Absent 4-grams |
| 8x256 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 0.3051982 | 0.29356061 | complete | 0.30033423 | 0.007845904 | Absent 4-grams |
| 4x368 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | 0.28619966 | 0.31470429 | complete | 0.29774112 | 0.017491654 | Absent 4-grams |
| 14x192 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 0.26367443 | 0.26137255 | complete | 0.26023188 | 0.0024687492 | Nearest-story precision |
| 8x256 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 0.27095946 | 0.27087086 | complete | 0.26649092 | 0.0061241383 | Nearest-story precision |
| 4x368 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | 0.26162294 | 0.26955153 | complete | 0.26611876 | 0.0063514813 | Nearest-story precision |

| configuration | metric | decoding | role | k | sample_set | figure | form | corpus | bin_left | bin_right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 14x192 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | train_cleaned | 14 | membership | own_original | undefined | undefined |
| 8x256 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | train_cleaned | 14 | membership | own_original | undefined | undefined |
| 4x368 | E2/train_cleaned/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | train_cleaned | 14 | membership | own_original | undefined | undefined |
| 14x192 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | train_cleaned | 15 | membership | same_run_neighbours | undefined | undefined |
| 8x256 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | train_cleaned | 15 | membership | same_run_neighbours | undefined | undefined |
| 4x368 | E2/train_cleaned/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | train_cleaned | 15 | membership | same_run_neighbours | undefined | undefined |
| 14x192 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | train_cleaned | 16 | occurrence_frequency | original_v1_train | -10 | -9.6666667 |
| 8x256 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | train_cleaned | 16 | occurrence_frequency | original_v1_train | -10 | -9.6666667 |
| 4x368 | E2/train_cleaned/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | train_cleaned | 16 | occurrence_frequency | original_v1_train | -10 | -9.6666667 |
| 14x192 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | train_cleaned | 17 | membership | original_v1_train | undefined | undefined |
| 8x256 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | train_cleaned | 17 | membership | original_v1_train | undefined | undefined |
| 4x368 | E2/train_cleaned/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | train_cleaned | 17 | membership | original_v1_train | undefined | undefined |
| 14x192 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | train_cleaned | 14 | membership | own_original | undefined | undefined |
| 8x256 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | train_cleaned | 14 | membership | own_original | undefined | undefined |
| 4x368 | E2/train_cleaned/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | train_cleaned | 14 | membership | own_original | undefined | undefined |
| 14x192 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | train_cleaned | 15 | membership | same_run_neighbours | undefined | undefined |
| 8x256 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | train_cleaned | 15 | membership | same_run_neighbours | undefined | undefined |
| 4x368 | E2/train_cleaned/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | train_cleaned | 15 | membership | same_run_neighbours | undefined | undefined |
| 14x192 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | train_cleaned | 16 | occurrence_frequency | original_v1_train | -10 | -9.6666667 |
| 8x256 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | train_cleaned | 16 | occurrence_frequency | original_v1_train | -10 | -9.6666667 |
| 4x368 | E2/train_cleaned/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | train_cleaned | 16 | occurrence_frequency | original_v1_train | -10 | -9.6666667 |
| 14x192 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | train_cleaned | 17 | membership | original_v1_train | undefined | undefined |
| 8x256 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | train_cleaned | 17 | membership | original_v1_train | undefined | undefined |
| 4x368 | E2/train_cleaned/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | train_cleaned | 17 | membership | original_v1_train | undefined | undefined |
| 14x192 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | train_original_v1 | 14 | membership | own_original | undefined | undefined |
| 8x256 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | train_original_v1 | 14 | membership | own_original | undefined | undefined |
| 4x368 | E2/train_original_v1/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | train_original_v1 | 14 | membership | own_original | undefined | undefined |
| 14x192 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | train_original_v1 | 15 | membership | same_run_neighbours | undefined | undefined |
| 8x256 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | train_original_v1 | 15 | membership | same_run_neighbours | undefined | undefined |
| 4x368 | E2/train_original_v1/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | train_original_v1 | 15 | membership | same_run_neighbours | undefined | undefined |
| 14x192 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | train_original_v1 | 16 | occurrence_frequency | original_v1_train | -10 | -9.6666667 |
| 8x256 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | train_original_v1 | 16 | occurrence_frequency | original_v1_train | -10 | -9.6666667 |
| 4x368 | E2/train_original_v1/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | train_original_v1 | 16 | occurrence_frequency | original_v1_train | -10 | -9.6666667 |
| 14x192 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | train_original_v1 | 17 | membership | original_v1_train | undefined | undefined |
| 8x256 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | train_original_v1 | 17 | membership | original_v1_train | undefined | undefined |
| 4x368 | E2/train_original_v1/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | train_original_v1 | 17 | membership | original_v1_train | undefined | undefined |
| 14x192 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | train_original_v1 | 14 | membership | own_original | undefined | undefined |
| 8x256 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | train_original_v1 | 14 | membership | own_original | undefined | undefined |
| 4x368 | E2/train_original_v1/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | train_original_v1 | 14 | membership | own_original | undefined | undefined |
| 14x192 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | train_original_v1 | 15 | membership | same_run_neighbours | undefined | undefined |
| 8x256 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | train_original_v1 | 15 | membership | same_run_neighbours | undefined | undefined |
| 4x368 | E2/train_original_v1/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | train_original_v1 | 15 | membership | same_run_neighbours | undefined | undefined |
| 14x192 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | train_original_v1 | 16 | occurrence_frequency | original_v1_train | -10 | -9.6666667 |
| 8x256 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | train_original_v1 | 16 | occurrence_frequency | original_v1_train | -10 | -9.6666667 |
| 4x368 | E2/train_original_v1/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | train_original_v1 | 16 | occurrence_frequency | original_v1_train | -10 | -9.6666667 |
| 14x192 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | train_original_v1 | 17 | membership | original_v1_train | undefined | undefined |
| 8x256 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | train_original_v1 | 17 | membership | original_v1_train | undefined | undefined |
| 4x368 | E2/train_original_v1/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | train_original_v1 | 17 | membership | original_v1_train | undefined | undefined |
| 14x192 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | val | 14 | membership | own_original | undefined | undefined |
| 8x256 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | val | 14 | membership | own_original | undefined | undefined |
| 4x368 | E2/val/greedy/14/membership/2/own_original/generation | greedy | generation | 2 | val | 14 | membership | own_original | undefined | undefined |
| 14x192 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | val | 15 | membership | same_run_neighbours | undefined | undefined |
| 8x256 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | val | 15 | membership | same_run_neighbours | undefined | undefined |
| 4x368 | E2/val/greedy/15/membership/2/same_run_neighbours/generation | greedy | generation | 2 | val | 15 | membership | same_run_neighbours | undefined | undefined |
| 14x192 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | val | 16 | occurrence_frequency | original_v1_train | -10 | -9.6666667 |
| 8x256 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | val | 16 | occurrence_frequency | original_v1_train | -10 | -9.6666667 |
| 4x368 | E2/val/greedy/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | greedy | generation | 4 | val | 16 | occurrence_frequency | original_v1_train | -10 | -9.6666667 |
| 14x192 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | val | 17 | membership | original_v1_train | undefined | undefined |
| 8x256 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | val | 17 | membership | original_v1_train | undefined | undefined |
| 4x368 | E2/val/greedy/17/membership/2/original_v1_train/generation | greedy | generation | 2 | val | 17 | membership | original_v1_train | undefined | undefined |
| 14x192 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | val | 14 | membership | own_original | undefined | undefined |
| 8x256 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | val | 14 | membership | own_original | undefined | undefined |
| 4x368 | E2/val/temp1/14/membership/2/own_original/generation | temp1 | generation | 2 | val | 14 | membership | own_original | undefined | undefined |
| 14x192 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | val | 15 | membership | same_run_neighbours | undefined | undefined |
| 8x256 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | val | 15 | membership | same_run_neighbours | undefined | undefined |
| 4x368 | E2/val/temp1/15/membership/2/same_run_neighbours/generation | temp1 | generation | 2 | val | 15 | membership | same_run_neighbours | undefined | undefined |
| 14x192 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | val | 16 | occurrence_frequency | original_v1_train | -10 | -9.6666667 |
| 8x256 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | val | 16 | occurrence_frequency | original_v1_train | -10 | -9.6666667 |
| 4x368 | E2/val/temp1/16/occurrence_frequency/4/original_v1_train/generation/sentinel_share | temp1 | generation | 4 | val | 16 | occurrence_frequency | original_v1_train | -10 | -9.6666667 |
| 14x192 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | val | 17 | membership | original_v1_train | undefined | undefined |
| 8x256 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | val | 17 | membership | original_v1_train | undefined | undefined |
| 4x368 | E2/val/temp1/17/membership/2/original_v1_train/generation | temp1 | generation | 2 | val | 17 | membership | original_v1_train | undefined | undefined |


## cohort_absent_per_run

Full table: [cohort_absent_per_run.csv](cohort_absent_per_run.csv).

| model | configuration | track | decoding | role | k | estimator | value | n_generations | n_occurrences | n_types | share_generations_over_half | median |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | generation | 2 | occurrence | 0.0017465342 | 100 | 9161 | 3877 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | generation | 2 | distinct_global | 0.0041269022 | 100 | 9161 | 3877 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | generation | 2 | distinct_per_story | 0.0024793846 | 100 | 9161 | 3877 | 0 | 0 |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | generation | 3 | occurrence | 0.020637899 | 100 | 9061 | 6162 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | generation | 3 | distinct_global | 0.028886725 | 100 | 9061 | 6162 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | generation | 3 | distinct_per_story | 0.024820798 | 100 | 9061 | 6162 | 0 | 0.018054652 |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | generation | 4 | occurrence | 0.080013391 | 100 | 8961 | 7223 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | generation | 4 | distinct_global | 0.093451474 | 100 | 8961 | 7223 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | generation | 4 | distinct_per_story | 0.088083825 | 100 | 8961 | 7223 | 0 | 0.085784314 |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | generation | 5 | occurrence | 0.19760749 | 100 | 8861 | 7720 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | generation | 5 | distinct_global | 0.21204663 | 100 | 8861 | 7720 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | generation | 5 | distinct_per_story | 0.20685196 | 100 | 8861 | 7720 | 0 | 0.20617253 |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | original | 2 | occurrence | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | original | 2 | distinct_global | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | original | 2 | distinct_per_story | 0 | 100 | 10408 | 6368 | 0 | 0 |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | original | 3 | occurrence | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | original | 3 | distinct_global | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | original | 3 | distinct_per_story | 0 | 100 | 10308 | 9235 | 0 | 0 |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | original | 4 | occurrence | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | original | 4 | distinct_global | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | original | 4 | distinct_per_story | 0 | 100 | 10208 | 9915 | 0 | 0 |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | original | 5 | occurrence | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | original | 5 | distinct_global | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | original | 5 | distinct_per_story | 0 | 100 | 10108 | 10015 | 0 | 0 |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | generation | 2 | occurrence | 0.015907177 | 100 | 10687 | 6724 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | generation | 2 | distinct_global | 0.025133849 | 100 | 10687 | 6724 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | generation | 2 | distinct_per_story | 0.01813648 | 100 | 10687 | 6724 | 0 | 0.015384615 |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | generation | 3 | occurrence | 0.10191745 | 100 | 10587 | 9572 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | generation | 3 | distinct_global | 0.11220226 | 100 | 10587 | 9572 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | generation | 3 | distinct_per_story | 0.10637876 | 100 | 10587 | 9572 | 0 | 0.1 |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | generation | 4 | occurrence | 0.31190998 | 100 | 10487 | 10259 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | generation | 4 | distinct_global | 0.31806219 | 100 | 10487 | 10259 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | generation | 4 | distinct_per_story | 0.32058975 | 100 | 10487 | 10259 | 0.04 | 0.31557675 |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | generation | 5 | occurrence | 0.55675363 | 100 | 10387 | 10315 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | generation | 5 | distinct_global | 0.56005817 | 100 | 10387 | 10315 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | generation | 5 | distinct_per_story | 0.56870143 | 100 | 10387 | 10315 | 0.75 | 0.57769343 |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | original | 2 | occurrence | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | original | 2 | distinct_global | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | original | 2 | distinct_per_story | 0 | 100 | 10408 | 6368 | 0 | 0 |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | original | 3 | occurrence | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | original | 3 | distinct_global | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | original | 3 | distinct_per_story | 0 | 100 | 10308 | 9235 | 0 | 0 |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | original | 4 | occurrence | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | original | 4 | distinct_global | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | original | 4 | distinct_per_story | 0 | 100 | 10208 | 9915 | 0 | 0 |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | original | 5 | occurrence | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | original | 5 | distinct_global | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | original | 5 | distinct_per_story | 0 | 100 | 10108 | 10015 | 0 | 0 |
| exp-20261109-ref-s661 | 8x256 | val | greedy | generation | 2 | occurrence | 0.0015352561 | 100 | 9119 | 3740 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | val | greedy | generation | 2 | distinct_global | 0.0034759358 | 100 | 9119 | 3740 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | val | greedy | generation | 2 | distinct_per_story | 0.0016200556 | 100 | 9119 | 3740 | 0 | 0 |
| exp-20261109-ref-s661 | 8x256 | val | greedy | generation | 3 | occurrence | 0.015301031 | 100 | 9019 | 5883 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | val | greedy | generation | 3 | distinct_global | 0.022267551 | 100 | 9019 | 5883 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | val | greedy | generation | 3 | distinct_per_story | 0.01784868 | 100 | 9019 | 5883 | 0 | 0 |
| exp-20261109-ref-s661 | 8x256 | val | greedy | generation | 4 | occurrence | 0.065253952 | 100 | 8919 | 6876 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | val | greedy | generation | 4 | distinct_global | 0.074898197 | 100 | 8919 | 6876 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | val | greedy | generation | 4 | distinct_per_story | 0.068029499 | 100 | 8919 | 6876 | 0 | 0.044610282 |
| exp-20261109-ref-s661 | 8x256 | val | greedy | generation | 5 | occurrence | 0.18414786 | 100 | 8819 | 7344 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | val | greedy | generation | 5 | distinct_global | 0.17606209 | 100 | 8819 | 7344 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | val | greedy | generation | 5 | distinct_per_story | 0.17075605 | 100 | 8819 | 7344 | 0.01 | 0.14005602 |
| exp-20261109-ref-s661 | 8x256 | val | greedy | original | 2 | occurrence | 0.00402955 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | val | greedy | original | 2 | distinct_global | 0.0065532844 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | val | greedy | original | 2 | distinct_per_story | 0.0047525622 | 100 | 10423 | 6409 | 0 | 0 |
| exp-20261109-ref-s661 | 8x256 | val | greedy | original | 3 | occurrence | 0.040782718 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | val | greedy | original | 3 | distinct_global | 0.045213629 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | val | greedy | original | 3 | distinct_per_story | 0.043566233 | 100 | 10323 | 9245 | 0 | 0.018621503 |
| exp-20261109-ref-s661 | 8x256 | val | greedy | original | 4 | occurrence | 0.14105448 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | val | greedy | original | 4 | distinct_global | 0.14504586 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | val | greedy | original | 4 | distinct_per_story | 0.14631691 | 100 | 10223 | 9921 | 0 | 0.1323508 |
| exp-20261109-ref-s661 | 8x256 | val | greedy | original | 5 | occurrence | 0.27946261 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | val | greedy | original | 5 | distinct_global | 0.28139002 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | val | greedy | original | 5 | distinct_per_story | 0.28888245 | 100 | 10123 | 10043 | 0.21 | 0.29586701 |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | generation | 2 | occurrence | 0.016999813 | 100 | 10706 | 6569 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | generation | 2 | distinct_global | 0.027401431 | 100 | 10706 | 6569 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | generation | 2 | distinct_per_story | 0.01743167 | 100 | 10706 | 6569 | 0 | 0.011766334 |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | generation | 3 | occurrence | 0.096643409 | 100 | 10606 | 9496 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | generation | 3 | distinct_global | 0.10751896 | 100 | 10606 | 9496 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | generation | 3 | distinct_per_story | 0.095585585 | 100 | 10606 | 9496 | 0 | 0.08065323 |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | generation | 4 | occurrence | 0.29621169 | 100 | 10506 | 10218 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | generation | 4 | distinct_global | 0.30407125 | 100 | 10506 | 10218 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | generation | 4 | distinct_per_story | 0.29141695 | 100 | 10506 | 10218 | 0.01 | 0.28239203 |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | generation | 5 | occurrence | 0.5359408 | 100 | 10406 | 10336 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | generation | 5 | distinct_global | 0.53937693 | 100 | 10406 | 10336 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | generation | 5 | distinct_per_story | 0.53052227 | 100 | 10406 | 10336 | 0.6 | 0.53073822 |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | original | 2 | occurrence | 0.00402955 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | original | 2 | distinct_global | 0.0065532844 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | original | 2 | distinct_per_story | 0.0047525622 | 100 | 10423 | 6409 | 0 | 0 |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | original | 3 | occurrence | 0.040782718 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | original | 3 | distinct_global | 0.045213629 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | original | 3 | distinct_per_story | 0.043566233 | 100 | 10323 | 9245 | 0 | 0.018621503 |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | original | 4 | occurrence | 0.14105448 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | original | 4 | distinct_global | 0.14504586 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | original | 4 | distinct_per_story | 0.14631691 | 100 | 10223 | 9921 | 0 | 0.1323508 |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | original | 5 | occurrence | 0.27946261 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | original | 5 | distinct_global | 0.28139002 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | original | 5 | distinct_per_story | 0.28888245 | 100 | 10123 | 10043 | 0.21 | 0.29586701 |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | generation | 2 | occurrence | 0.0010721561 | 100 | 9327 | 3916 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | generation | 2 | distinct_global | 0.0025536261 | 100 | 9327 | 3916 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | generation | 2 | distinct_per_story | 0.0015572814 | 100 | 9327 | 3916 | 0 | 0 |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | generation | 3 | occurrence | 0.022976049 | 100 | 9227 | 6215 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | generation | 3 | distinct_global | 0.02767498 | 100 | 9227 | 6215 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | generation | 3 | distinct_per_story | 0.025797206 | 100 | 9227 | 6215 | 0 | 0.016530055 |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | generation | 4 | occurrence | 0.095759833 | 100 | 9127 | 7296 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | generation | 4 | distinct_global | 0.095531798 | 100 | 9127 | 7296 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | generation | 4 | distinct_per_story | 0.095266053 | 100 | 9127 | 7296 | 0 | 0.079716626 |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | generation | 5 | occurrence | 0.21236291 | 100 | 9027 | 7778 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | generation | 5 | distinct_global | 0.21625096 | 100 | 9027 | 7778 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | generation | 5 | distinct_per_story | 0.21881057 | 100 | 9027 | 7778 | 0.02 | 0.20023573 |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | original | 2 | occurrence | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | original | 2 | distinct_global | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | original | 2 | distinct_per_story | 0 | 100 | 10408 | 6368 | 0 | 0 |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | original | 3 | occurrence | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | original | 3 | distinct_global | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | original | 3 | distinct_per_story | 0 | 100 | 10308 | 9235 | 0 | 0 |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | original | 4 | occurrence | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | original | 4 | distinct_global | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | original | 4 | distinct_per_story | 0 | 100 | 10208 | 9915 | 0 | 0 |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | original | 5 | occurrence | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | original | 5 | distinct_global | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | original | 5 | distinct_per_story | 0 | 100 | 10108 | 10015 | 0 | 0 |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | generation | 2 | occurrence | 0.017754464 | 100 | 9913 | 6391 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | generation | 2 | distinct_global | 0.027382256 | 100 | 9913 | 6391 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | generation | 2 | distinct_per_story | 0.02167861 | 100 | 9913 | 6391 | 0 | 0.011142148 |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | generation | 3 | occurrence | 0.10944665 | 100 | 9813 | 9027 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | generation | 3 | distinct_global | 0.11886563 | 100 | 9813 | 9027 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | generation | 3 | distinct_per_story | 0.1143799 | 100 | 9813 | 9027 | 0 | 0.10219523 |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | generation | 4 | occurrence | 0.32152785 | 100 | 9713 | 9540 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | generation | 4 | distinct_global | 0.3269392 | 100 | 9713 | 9540 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | generation | 4 | distinct_per_story | 0.32637432 | 100 | 9713 | 9540 | 0.1 | 0.31742958 |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | generation | 5 | occurrence | 0.56381983 | 100 | 9613 | 9567 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | generation | 5 | distinct_global | 0.56632173 | 100 | 9613 | 9567 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | generation | 5 | distinct_per_story | 0.56592438 | 100 | 9613 | 9567 | 0.68 | 0.58110632 |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | original | 2 | occurrence | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | original | 2 | distinct_global | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | original | 2 | distinct_per_story | 0 | 100 | 10408 | 6368 | 0 | 0 |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | original | 3 | occurrence | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | original | 3 | distinct_global | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | original | 3 | distinct_per_story | 0 | 100 | 10308 | 9235 | 0 | 0 |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | original | 4 | occurrence | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | original | 4 | distinct_global | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | original | 4 | distinct_per_story | 0 | 100 | 10208 | 9915 | 0 | 0 |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | original | 5 | occurrence | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | original | 5 | distinct_global | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | original | 5 | distinct_per_story | 0 | 100 | 10108 | 10015 | 0 | 0 |
| exp-20261109-ref-s662 | 8x256 | val | greedy | generation | 2 | occurrence | 0.0019398642 | 100 | 9279 | 3790 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | val | greedy | generation | 2 | distinct_global | 0.0047493404 | 100 | 9279 | 3790 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | val | greedy | generation | 2 | distinct_per_story | 0.0021755781 | 100 | 9279 | 3790 | 0 | 0 |
| exp-20261109-ref-s662 | 8x256 | val | greedy | generation | 3 | occurrence | 0.018193703 | 100 | 9179 | 6127 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | val | greedy | generation | 3 | distinct_global | 0.025297862 | 100 | 9179 | 6127 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | val | greedy | generation | 3 | distinct_per_story | 0.020464751 | 100 | 9179 | 6127 | 0 | 0.0029761905 |
| exp-20261109-ref-s662 | 8x256 | val | greedy | generation | 4 | occurrence | 0.087454565 | 100 | 9079 | 7201 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | val | greedy | generation | 4 | distinct_global | 0.09054298 | 100 | 9079 | 7201 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | val | greedy | generation | 4 | distinct_per_story | 0.081284876 | 100 | 9079 | 7201 | 0 | 0.067057942 |
| exp-20261109-ref-s662 | 8x256 | val | greedy | generation | 5 | occurrence | 0.21271857 | 100 | 8979 | 7701 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | val | greedy | generation | 5 | distinct_global | 0.2089339 | 100 | 8979 | 7701 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | val | greedy | generation | 5 | distinct_per_story | 0.19352223 | 100 | 8979 | 7701 | 0.02 | 0.18440644 |
| exp-20261109-ref-s662 | 8x256 | val | greedy | original | 2 | occurrence | 0.00402955 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | val | greedy | original | 2 | distinct_global | 0.0065532844 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | val | greedy | original | 2 | distinct_per_story | 0.0047525622 | 100 | 10423 | 6409 | 0 | 0 |
| exp-20261109-ref-s662 | 8x256 | val | greedy | original | 3 | occurrence | 0.040782718 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | val | greedy | original | 3 | distinct_global | 0.045213629 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | val | greedy | original | 3 | distinct_per_story | 0.043566233 | 100 | 10323 | 9245 | 0 | 0.018621503 |
| exp-20261109-ref-s662 | 8x256 | val | greedy | original | 4 | occurrence | 0.14105448 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | val | greedy | original | 4 | distinct_global | 0.14504586 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | val | greedy | original | 4 | distinct_per_story | 0.14631691 | 100 | 10223 | 9921 | 0 | 0.1323508 |
| exp-20261109-ref-s662 | 8x256 | val | greedy | original | 5 | occurrence | 0.27946261 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | val | greedy | original | 5 | distinct_global | 0.28139002 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | val | greedy | original | 5 | distinct_per_story | 0.28888245 | 100 | 10123 | 10043 | 0.21 | 0.29586701 |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | generation | 2 | occurrence | 0.019396338 | 100 | 10105 | 6389 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | generation | 2 | distinct_global | 0.030677727 | 100 | 10105 | 6389 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | generation | 2 | distinct_per_story | 0.021000445 | 100 | 10105 | 6389 | 0 | 0.012856207 |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | generation | 3 | occurrence | 0.11414293 | 100 | 10005 | 9014 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | generation | 3 | distinct_global | 0.12658087 | 100 | 10005 | 9014 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | generation | 3 | distinct_per_story | 0.11675247 | 100 | 10005 | 9014 | 0 | 0.10806302 |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | generation | 4 | occurrence | 0.31176174 | 100 | 9905 | 9638 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | generation | 4 | distinct_global | 0.32029467 | 100 | 9905 | 9638 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | generation | 4 | distinct_per_story | 0.31416569 | 100 | 9905 | 9638 | 0.05 | 0.30870871 |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | generation | 5 | occurrence | 0.54237634 | 100 | 9805 | 9726 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | generation | 5 | distinct_global | 0.54657619 | 100 | 9805 | 9726 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | generation | 5 | distinct_per_story | 0.54162867 | 100 | 9805 | 9726 | 0.67 | 0.55476476 |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | original | 2 | occurrence | 0.00402955 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | original | 2 | distinct_global | 0.0065532844 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | original | 2 | distinct_per_story | 0.0047525622 | 100 | 10423 | 6409 | 0 | 0 |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | original | 3 | occurrence | 0.040782718 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | original | 3 | distinct_global | 0.045213629 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | original | 3 | distinct_per_story | 0.043566233 | 100 | 10323 | 9245 | 0 | 0.018621503 |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | original | 4 | occurrence | 0.14105448 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | original | 4 | distinct_global | 0.14504586 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | original | 4 | distinct_per_story | 0.14631691 | 100 | 10223 | 9921 | 0 | 0.1323508 |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | original | 5 | occurrence | 0.27946261 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | original | 5 | distinct_global | 0.28139002 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | original | 5 | distinct_per_story | 0.28888245 | 100 | 10123 | 10043 | 0.21 | 0.29586701 |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | generation | 2 | occurrence | 0.0017445483 | 100 | 8025 | 3714 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | generation | 2 | distinct_global | 0.0037695207 | 100 | 8025 | 3714 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | generation | 2 | distinct_per_story | 0.0022390602 | 100 | 8025 | 3714 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | generation | 3 | occurrence | 0.017917981 | 100 | 7925 | 5660 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | generation | 3 | distinct_global | 0.024558304 | 100 | 7925 | 5660 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | generation | 3 | distinct_per_story | 0.021662273 | 100 | 7925 | 5660 | 0 | 0.014185111 |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | generation | 4 | occurrence | 0.08 | 100 | 7825 | 6550 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | generation | 4 | distinct_global | 0.090839695 | 100 | 7825 | 6550 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | generation | 4 | distinct_per_story | 0.084856018 | 100 | 7825 | 6550 | 0 | 0.078947368 |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | generation | 5 | occurrence | 0.19754045 | 100 | 7725 | 6931 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | generation | 5 | distinct_global | 0.20603088 | 100 | 7725 | 6931 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | generation | 5 | distinct_per_story | 0.2002799 | 100 | 7725 | 6931 | 0.01 | 0.19293337 |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | original | 2 | occurrence | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | original | 2 | distinct_global | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | original | 2 | distinct_per_story | 0 | 100 | 10408 | 6368 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | original | 3 | occurrence | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | original | 3 | distinct_global | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | original | 3 | distinct_per_story | 0 | 100 | 10308 | 9235 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | original | 4 | occurrence | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | original | 4 | distinct_global | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | original | 4 | distinct_per_story | 0 | 100 | 10208 | 9915 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | original | 5 | occurrence | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | original | 5 | distinct_global | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | original | 5 | distinct_per_story | 0 | 100 | 10108 | 10015 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | generation | 2 | occurrence | 0.017250231 | 100 | 9739 | 6191 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | generation | 2 | distinct_global | 0.027136165 | 100 | 9739 | 6191 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | generation | 2 | distinct_per_story | 0.020004277 | 100 | 9739 | 6191 | 0 | 0.0125 |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | generation | 3 | occurrence | 0.11007366 | 100 | 9639 | 8719 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | generation | 3 | distinct_global | 0.12134419 | 100 | 9639 | 8719 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | generation | 3 | distinct_per_story | 0.1188698 | 100 | 9639 | 8719 | 0 | 0.10212951 |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | generation | 4 | occurrence | 0.31428871 | 100 | 9539 | 9302 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | generation | 4 | distinct_global | 0.32186627 | 100 | 9539 | 9302 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | generation | 4 | distinct_per_story | 0.32724382 | 100 | 9539 | 9302 | 0.09 | 0.32364434 |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | generation | 5 | occurrence | 0.55101176 | 100 | 9439 | 9369 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | generation | 5 | distinct_global | 0.55480841 | 100 | 9439 | 9369 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | generation | 5 | distinct_per_story | 0.56717794 | 100 | 9439 | 9369 | 0.69 | 0.56698565 |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | original | 2 | occurrence | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | original | 2 | distinct_global | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | original | 2 | distinct_per_story | 0 | 100 | 10408 | 6368 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | original | 3 | occurrence | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | original | 3 | distinct_global | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | original | 3 | distinct_per_story | 0 | 100 | 10308 | 9235 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | original | 4 | occurrence | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | original | 4 | distinct_global | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | original | 4 | distinct_per_story | 0 | 100 | 10208 | 9915 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | original | 5 | occurrence | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | original | 5 | distinct_global | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | original | 5 | distinct_per_story | 0 | 100 | 10108 | 10015 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | val | greedy | generation | 2 | occurrence | 0.00099458504 | 100 | 9049 | 3645 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | val | greedy | generation | 2 | distinct_global | 0.0024691358 | 100 | 9049 | 3645 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | val | greedy | generation | 2 | distinct_per_story | 0.0014963558 | 100 | 9049 | 3645 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | val | greedy | generation | 3 | occurrence | 0.013521064 | 100 | 8949 | 5787 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | val | greedy | generation | 3 | distinct_global | 0.019353724 | 100 | 8949 | 5787 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | val | greedy | generation | 3 | distinct_per_story | 0.016914921 | 100 | 8949 | 5787 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | val | greedy | generation | 4 | occurrence | 0.071081478 | 100 | 8849 | 6793 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | val | greedy | generation | 4 | distinct_global | 0.08081849 | 100 | 8849 | 6793 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | val | greedy | generation | 4 | distinct_per_story | 0.076286152 | 100 | 8849 | 6793 | 0 | 0.059532247 |
| exp-20261109-ref-s663 | 8x256 | val | greedy | generation | 5 | occurrence | 0.17979198 | 100 | 8749 | 7269 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | val | greedy | generation | 5 | distinct_global | 0.19259871 | 100 | 8749 | 7269 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | val | greedy | generation | 5 | distinct_per_story | 0.1842224 | 100 | 8749 | 7269 | 0.03 | 0.16952197 |
| exp-20261109-ref-s663 | 8x256 | val | greedy | original | 2 | occurrence | 0.00402955 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | val | greedy | original | 2 | distinct_global | 0.0065532844 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | val | greedy | original | 2 | distinct_per_story | 0.0047525622 | 100 | 10423 | 6409 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | val | greedy | original | 3 | occurrence | 0.040782718 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | val | greedy | original | 3 | distinct_global | 0.045213629 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | val | greedy | original | 3 | distinct_per_story | 0.043566233 | 100 | 10323 | 9245 | 0 | 0.018621503 |
| exp-20261109-ref-s663 | 8x256 | val | greedy | original | 4 | occurrence | 0.14105448 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | val | greedy | original | 4 | distinct_global | 0.14504586 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | val | greedy | original | 4 | distinct_per_story | 0.14631691 | 100 | 10223 | 9921 | 0 | 0.1323508 |
| exp-20261109-ref-s663 | 8x256 | val | greedy | original | 5 | occurrence | 0.27946261 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | val | greedy | original | 5 | distinct_global | 0.28139002 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | val | greedy | original | 5 | distinct_per_story | 0.28888245 | 100 | 10123 | 10043 | 0.21 | 0.29586701 |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | generation | 2 | occurrence | 0.015390806 | 100 | 9941 | 6242 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | generation | 2 | distinct_global | 0.024511375 | 100 | 9941 | 6242 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | generation | 2 | distinct_per_story | 0.0159352 | 100 | 9941 | 6242 | 0 | 0.0083705357 |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | generation | 3 | occurrence | 0.09805914 | 100 | 9841 | 8894 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | generation | 3 | distinct_global | 0.10838768 | 100 | 9841 | 8894 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | generation | 3 | distinct_per_story | 0.097563433 | 100 | 9841 | 8894 | 0 | 0.084745763 |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | generation | 4 | occurrence | 0.29493892 | 100 | 9741 | 9496 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | generation | 4 | distinct_global | 0.30212721 | 100 | 9741 | 9496 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | generation | 4 | distinct_per_story | 0.28785803 | 100 | 9741 | 9496 | 0.04 | 0.28526221 |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | generation | 5 | occurrence | 0.52982056 | 100 | 9641 | 9564 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | generation | 5 | distinct_global | 0.53377248 | 100 | 9641 | 9564 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | generation | 5 | distinct_per_story | 0.51635859 | 100 | 9641 | 9564 | 0.58 | 0.5141097 |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | original | 2 | occurrence | 0.00402955 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | original | 2 | distinct_global | 0.0065532844 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | original | 2 | distinct_per_story | 0.0047525622 | 100 | 10423 | 6409 | 0 | 0 |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | original | 3 | occurrence | 0.040782718 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | original | 3 | distinct_global | 0.045213629 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | original | 3 | distinct_per_story | 0.043566233 | 100 | 10323 | 9245 | 0 | 0.018621503 |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | original | 4 | occurrence | 0.14105448 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | original | 4 | distinct_global | 0.14504586 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | original | 4 | distinct_per_story | 0.14631691 | 100 | 10223 | 9921 | 0 | 0.1323508 |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | original | 5 | occurrence | 0.27946261 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | original | 5 | distinct_global | 0.28139002 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | original | 5 | distinct_per_story | 0.28888245 | 100 | 10123 | 10043 | 0.21 | 0.29586701 |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | generation | 2 | occurrence | 0.0014282314 | 100 | 8402 | 3698 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | generation | 2 | distinct_global | 0.0029745809 | 100 | 8402 | 3698 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | generation | 2 | distinct_per_story | 0.0025707302 | 100 | 8402 | 3698 | 0 | 0 |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | generation | 3 | occurrence | 0.020115635 | 100 | 8302 | 5690 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | generation | 3 | distinct_global | 0.028119508 | 100 | 8302 | 5690 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | generation | 3 | distinct_per_story | 0.0280074 | 100 | 8302 | 5690 | 0 | 0.011854658 |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | generation | 4 | occurrence | 0.098512558 | 100 | 8202 | 6580 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | generation | 4 | distinct_global | 0.097112462 | 100 | 8202 | 6580 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | generation | 4 | distinct_per_story | 0.098993173 | 100 | 8202 | 6580 | 0 | 0.076099537 |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | generation | 5 | occurrence | 0.21686003 | 100 | 8102 | 6968 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | generation | 5 | distinct_global | 0.20809414 | 100 | 8102 | 6968 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | generation | 5 | distinct_per_story | 0.20955789 | 100 | 8102 | 6968 | 0.01 | 0.19566466 |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | original | 2 | occurrence | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | original | 2 | distinct_global | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | original | 2 | distinct_per_story | 0 | 100 | 10408 | 6368 | 0 | 0 |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | original | 3 | occurrence | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | original | 3 | distinct_global | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | original | 3 | distinct_per_story | 0 | 100 | 10308 | 9235 | 0 | 0 |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | original | 4 | occurrence | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | original | 4 | distinct_global | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | original | 4 | distinct_per_story | 0 | 100 | 10208 | 9915 | 0 | 0 |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | original | 5 | occurrence | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | original | 5 | distinct_global | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | original | 5 | distinct_per_story | 0 | 100 | 10108 | 10015 | 0 | 0 |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | generation | 2 | occurrence | 0.019641516 | 100 | 9317 | 6004 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | generation | 2 | distinct_global | 0.03047968 | 100 | 9317 | 6004 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | generation | 2 | distinct_per_story | 0.021681333 | 100 | 9317 | 6004 | 0 | 0.014492754 |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | generation | 3 | occurrence | 0.10958012 | 100 | 9217 | 8416 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | generation | 3 | distinct_global | 0.11977186 | 100 | 9217 | 8416 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | generation | 3 | distinct_per_story | 0.11319677 | 100 | 9217 | 8416 | 0 | 0.093073593 |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | generation | 4 | occurrence | 0.30920259 | 100 | 9117 | 8931 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | generation | 4 | distinct_global | 0.31541821 | 100 | 9117 | 8931 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | generation | 4 | distinct_per_story | 0.3126977 | 100 | 9117 | 8931 | 0.09 | 0.31414474 |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | generation | 5 | occurrence | 0.53876012 | 100 | 9017 | 8974 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | generation | 5 | distinct_global | 0.54078449 | 100 | 9017 | 8974 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | generation | 5 | distinct_per_story | 0.54157979 | 100 | 9017 | 8974 | 0.59 | 0.56303658 |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | original | 2 | occurrence | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | original | 2 | distinct_global | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | original | 2 | distinct_per_story | 0 | 100 | 10408 | 6368 | 0 | 0 |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | original | 3 | occurrence | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | original | 3 | distinct_global | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | original | 3 | distinct_per_story | 0 | 100 | 10308 | 9235 | 0 | 0 |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | original | 4 | occurrence | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | original | 4 | distinct_global | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | original | 4 | distinct_per_story | 0 | 100 | 10208 | 9915 | 0 | 0 |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | original | 5 | occurrence | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | original | 5 | distinct_global | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | original | 5 | distinct_per_story | 0 | 100 | 10108 | 10015 | 0 | 0 |
| exp-20261109-ref-s664 | 8x256 | val | greedy | generation | 2 | occurrence | 0.0018350728 | 100 | 8719 | 3812 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | val | greedy | generation | 2 | distinct_global | 0.0041972718 | 100 | 8719 | 3812 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | val | greedy | generation | 2 | distinct_per_story | 0.0025835352 | 100 | 8719 | 3812 | 0 | 0 |
| exp-20261109-ref-s664 | 8x256 | val | greedy | generation | 3 | occurrence | 0.018099548 | 100 | 8619 | 5993 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | val | greedy | generation | 3 | distinct_global | 0.024361755 | 100 | 8619 | 5993 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | val | greedy | generation | 3 | distinct_per_story | 0.020468571 | 100 | 8619 | 5993 | 0 | 0 |
| exp-20261109-ref-s664 | 8x256 | val | greedy | generation | 4 | occurrence | 0.075360958 | 100 | 8519 | 6978 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | val | greedy | generation | 4 | distinct_global | 0.085841215 | 100 | 8519 | 6978 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | val | greedy | generation | 4 | distinct_per_story | 0.079060496 | 100 | 8519 | 6978 | 0 | 0.067117117 |
| exp-20261109-ref-s664 | 8x256 | val | greedy | generation | 5 | occurrence | 0.1817318 | 100 | 8419 | 7409 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | val | greedy | generation | 5 | distinct_global | 0.19746255 | 100 | 8419 | 7409 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | val | greedy | generation | 5 | distinct_per_story | 0.18944823 | 100 | 8419 | 7409 | 0 | 0.17316342 |
| exp-20261109-ref-s664 | 8x256 | val | greedy | original | 2 | occurrence | 0.00402955 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | val | greedy | original | 2 | distinct_global | 0.0065532844 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | val | greedy | original | 2 | distinct_per_story | 0.0047525622 | 100 | 10423 | 6409 | 0 | 0 |
| exp-20261109-ref-s664 | 8x256 | val | greedy | original | 3 | occurrence | 0.040782718 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | val | greedy | original | 3 | distinct_global | 0.045213629 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | val | greedy | original | 3 | distinct_per_story | 0.043566233 | 100 | 10323 | 9245 | 0 | 0.018621503 |
| exp-20261109-ref-s664 | 8x256 | val | greedy | original | 4 | occurrence | 0.14105448 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | val | greedy | original | 4 | distinct_global | 0.14504586 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | val | greedy | original | 4 | distinct_per_story | 0.14631691 | 100 | 10223 | 9921 | 0 | 0.1323508 |
| exp-20261109-ref-s664 | 8x256 | val | greedy | original | 5 | occurrence | 0.27946261 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | val | greedy | original | 5 | distinct_global | 0.28139002 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | val | greedy | original | 5 | distinct_per_story | 0.28888245 | 100 | 10123 | 10043 | 0.21 | 0.29586701 |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | generation | 2 | occurrence | 0.016289315 | 100 | 9761 | 6158 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | generation | 2 | distinct_global | 0.025820071 | 100 | 9761 | 6158 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | generation | 2 | distinct_per_story | 0.018379178 | 100 | 9761 | 6158 | 0 | 0.011800334 |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | generation | 3 | occurrence | 0.10154228 | 100 | 9661 | 8740 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | generation | 3 | distinct_global | 0.11224256 | 100 | 9661 | 8740 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | generation | 3 | distinct_per_story | 0.10597471 | 100 | 9661 | 8740 | 0 | 0.096715902 |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | generation | 4 | occurrence | 0.3051982 | 100 | 9561 | 9353 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | generation | 4 | distinct_global | 0.31166471 | 100 | 9561 | 9353 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | generation | 4 | distinct_per_story | 0.30932402 | 100 | 9561 | 9353 | 0.05 | 0.30387097 |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | generation | 5 | occurrence | 0.53387591 | 100 | 9461 | 9407 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | generation | 5 | distinct_global | 0.53683427 | 100 | 9461 | 9407 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | generation | 5 | distinct_per_story | 0.53650994 | 100 | 9461 | 9407 | 0.6 | 0.54125652 |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | original | 2 | occurrence | 0.00402955 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | original | 2 | distinct_global | 0.0065532844 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | original | 2 | distinct_per_story | 0.0047525622 | 100 | 10423 | 6409 | 0 | 0 |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | original | 3 | occurrence | 0.040782718 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | original | 3 | distinct_global | 0.045213629 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | original | 3 | distinct_per_story | 0.043566233 | 100 | 10323 | 9245 | 0 | 0.018621503 |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | original | 4 | occurrence | 0.14105448 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | original | 4 | distinct_global | 0.14504586 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | original | 4 | distinct_per_story | 0.14631691 | 100 | 10223 | 9921 | 0 | 0.1323508 |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | original | 5 | occurrence | 0.27946261 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | original | 5 | distinct_global | 0.28139002 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | original | 5 | distinct_per_story | 0.28888245 | 100 | 10123 | 10043 | 0.21 | 0.29586701 |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | generation | 2 | occurrence | 0.0021131721 | 100 | 8518 | 3713 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | generation | 2 | distinct_global | 0.0045785079 | 100 | 8518 | 3713 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | generation | 2 | distinct_per_story | 0.0027540165 | 100 | 8518 | 3713 | 0 | 0 |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | generation | 3 | occurrence | 0.019838441 | 100 | 8418 | 5773 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | generation | 3 | distinct_global | 0.028234887 | 100 | 8418 | 5773 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | generation | 3 | distinct_per_story | 0.023191012 | 100 | 8418 | 5773 | 0 | 0.012701613 |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | generation | 4 | occurrence | 0.082832412 | 100 | 8318 | 6748 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | generation | 4 | distinct_global | 0.096176645 | 100 | 8318 | 6748 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | generation | 4 | distinct_per_story | 0.088411713 | 100 | 8318 | 6748 | 0 | 0.073529412 |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | generation | 5 | occurrence | 0.2090533 | 100 | 8218 | 7218 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | generation | 5 | distinct_global | 0.21848157 | 100 | 8218 | 7218 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | generation | 5 | distinct_per_story | 0.20555314 | 100 | 8218 | 7218 | 0.01 | 0.18956443 |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | original | 2 | occurrence | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | original | 2 | distinct_global | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | original | 2 | distinct_per_story | 0 | 100 | 10408 | 6368 | 0 | 0 |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | original | 3 | occurrence | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | original | 3 | distinct_global | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | original | 3 | distinct_per_story | 0 | 100 | 10308 | 9235 | 0 | 0 |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | original | 4 | occurrence | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | original | 4 | distinct_global | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | original | 4 | distinct_per_story | 0 | 100 | 10208 | 9915 | 0 | 0 |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | original | 5 | occurrence | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | original | 5 | distinct_global | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | original | 5 | distinct_per_story | 0 | 100 | 10108 | 10015 | 0 | 0 |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | generation | 2 | occurrence | 0.017862908 | 100 | 9293 | 5973 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | generation | 2 | distinct_global | 0.027791729 | 100 | 9293 | 5973 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | generation | 2 | distinct_per_story | 0.017929608 | 100 | 9293 | 5973 | 0 | 0.012418301 |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | generation | 3 | occurrence | 0.10464484 | 100 | 9193 | 8392 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | generation | 3 | distinct_global | 0.11451382 | 100 | 9193 | 8392 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | generation | 3 | distinct_per_story | 0.10906814 | 100 | 9193 | 8392 | 0 | 0.096153846 |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | generation | 4 | occurrence | 0.29891125 | 100 | 9093 | 8902 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | generation | 4 | distinct_global | 0.30532465 | 100 | 9093 | 8902 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | generation | 4 | distinct_per_story | 0.30682232 | 100 | 9093 | 8902 | 0.04 | 0.29219329 |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | generation | 5 | occurrence | 0.53563883 | 100 | 8993 | 8942 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | generation | 5 | distinct_global | 0.5386938 | 100 | 8993 | 8942 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | generation | 5 | distinct_per_story | 0.54256099 | 100 | 8993 | 8942 | 0.58 | 0.55042017 |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | original | 2 | occurrence | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | original | 2 | distinct_global | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | original | 2 | distinct_per_story | 0 | 100 | 10408 | 6368 | 0 | 0 |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | original | 3 | occurrence | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | original | 3 | distinct_global | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | original | 3 | distinct_per_story | 0 | 100 | 10308 | 9235 | 0 | 0 |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | original | 4 | occurrence | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | original | 4 | distinct_global | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | original | 4 | distinct_per_story | 0 | 100 | 10208 | 9915 | 0 | 0 |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | original | 5 | occurrence | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | original | 5 | distinct_global | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | original | 5 | distinct_per_story | 0 | 100 | 10108 | 10015 | 0 | 0 |
| exp-20261109-ref-s665 | 8x256 | val | greedy | generation | 2 | occurrence | 0.0020054264 | 100 | 8477 | 3550 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | val | greedy | generation | 2 | distinct_global | 0.0042253521 | 100 | 8477 | 3550 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | val | greedy | generation | 2 | distinct_per_story | 0.0020840078 | 100 | 8477 | 3550 | 0 | 0 |
| exp-20261109-ref-s665 | 8x256 | val | greedy | generation | 3 | occurrence | 0.021368032 | 100 | 8377 | 5582 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | val | greedy | generation | 3 | distinct_global | 0.021855966 | 100 | 8377 | 5582 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | val | greedy | generation | 3 | distinct_per_story | 0.019320215 | 100 | 8377 | 5582 | 0 | 0 |
| exp-20261109-ref-s665 | 8x256 | val | greedy | generation | 4 | occurrence | 0.093512142 | 100 | 8277 | 6504 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | val | greedy | generation | 4 | distinct_global | 0.0850246 | 100 | 8277 | 6504 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | val | greedy | generation | 4 | distinct_per_story | 0.086844538 | 100 | 8277 | 6504 | 0.01 | 0.060612245 |
| exp-20261109-ref-s665 | 8x256 | val | greedy | generation | 5 | occurrence | 0.22233093 | 100 | 8177 | 6913 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | val | greedy | generation | 5 | distinct_global | 0.20034717 | 100 | 8177 | 6913 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | val | greedy | generation | 5 | distinct_per_story | 0.2033028 | 100 | 8177 | 6913 | 0.04 | 0.17146356 |
| exp-20261109-ref-s665 | 8x256 | val | greedy | original | 2 | occurrence | 0.00402955 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | val | greedy | original | 2 | distinct_global | 0.0065532844 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | val | greedy | original | 2 | distinct_per_story | 0.0047525622 | 100 | 10423 | 6409 | 0 | 0 |
| exp-20261109-ref-s665 | 8x256 | val | greedy | original | 3 | occurrence | 0.040782718 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | val | greedy | original | 3 | distinct_global | 0.045213629 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | val | greedy | original | 3 | distinct_per_story | 0.043566233 | 100 | 10323 | 9245 | 0 | 0.018621503 |
| exp-20261109-ref-s665 | 8x256 | val | greedy | original | 4 | occurrence | 0.14105448 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | val | greedy | original | 4 | distinct_global | 0.14504586 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | val | greedy | original | 4 | distinct_per_story | 0.14631691 | 100 | 10223 | 9921 | 0 | 0.1323508 |
| exp-20261109-ref-s665 | 8x256 | val | greedy | original | 5 | occurrence | 0.27946261 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | val | greedy | original | 5 | distinct_global | 0.28139002 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | val | greedy | original | 5 | distinct_per_story | 0.28888245 | 100 | 10123 | 10043 | 0.21 | 0.29586701 |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | generation | 2 | occurrence | 0.01876466 | 100 | 10232 | 6328 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | generation | 2 | distinct_global | 0.03034134 | 100 | 10232 | 6328 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | generation | 2 | distinct_per_story | 0.021175342 | 100 | 10232 | 6328 | 0 | 0.011398324 |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | generation | 3 | occurrence | 0.10688906 | 100 | 10132 | 9066 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | generation | 3 | distinct_global | 0.1190161 | 100 | 10132 | 9066 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | generation | 3 | distinct_per_story | 0.10662346 | 100 | 10132 | 9066 | 0 | 0.098315382 |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | generation | 4 | occurrence | 0.29356061 | 100 | 10032 | 9716 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | generation | 4 | distinct_global | 0.30269658 | 100 | 10032 | 9716 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | generation | 4 | distinct_per_story | 0.28755133 | 100 | 10032 | 9716 | 0.04 | 0.28492919 |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | generation | 5 | occurrence | 0.51862666 | 100 | 9932 | 9838 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | generation | 5 | distinct_global | 0.52348038 | 100 | 9932 | 9838 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | generation | 5 | distinct_per_story | 0.50773074 | 100 | 9932 | 9838 | 0.56 | 0.52344322 |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | original | 2 | occurrence | 0.00402955 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | original | 2 | distinct_global | 0.0065532844 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | original | 2 | distinct_per_story | 0.0047525622 | 100 | 10423 | 6409 | 0 | 0 |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | original | 3 | occurrence | 0.040782718 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | original | 3 | distinct_global | 0.045213629 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | original | 3 | distinct_per_story | 0.043566233 | 100 | 10323 | 9245 | 0 | 0.018621503 |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | original | 4 | occurrence | 0.14105448 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | original | 4 | distinct_global | 0.14504586 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | original | 4 | distinct_per_story | 0.14631691 | 100 | 10223 | 9921 | 0 | 0.1323508 |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | original | 5 | occurrence | 0.27946261 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | original | 5 | distinct_global | 0.28139002 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | original | 5 | distinct_per_story | 0.28888245 | 100 | 10123 | 10043 | 0.21 | 0.29586701 |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | generation | 2 | occurrence | 0.0018357606 | 100 | 8171 | 3481 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | generation | 2 | distinct_global | 0.0043091066 | 100 | 8171 | 3481 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | generation | 2 | distinct_per_story | 0.0027500526 | 100 | 8171 | 3481 | 0 | 0 |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | generation | 3 | occurrence | 0.018832858 | 100 | 8071 | 5424 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | generation | 3 | distinct_global | 0.026917404 | 100 | 8071 | 5424 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | generation | 3 | distinct_per_story | 0.02434668 | 100 | 8071 | 5424 | 0 | 0.011050061 |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | generation | 4 | occurrence | 0.080291055 | 100 | 7971 | 6364 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | generation | 4 | distinct_global | 0.093651791 | 100 | 7971 | 6364 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | generation | 4 | distinct_per_story | 0.090199934 | 100 | 7971 | 6364 | 0 | 0.077677225 |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | generation | 5 | occurrence | 0.19501969 | 100 | 7871 | 6797 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | generation | 5 | distinct_global | 0.20773871 | 100 | 7871 | 6797 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | generation | 5 | distinct_per_story | 0.20232697 | 100 | 7871 | 6797 | 0.03 | 0.17896341 |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | original | 2 | occurrence | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | original | 2 | distinct_global | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | original | 2 | distinct_per_story | 0 | 100 | 10408 | 6368 | 0 | 0 |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | original | 3 | occurrence | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | original | 3 | distinct_global | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | original | 3 | distinct_per_story | 0 | 100 | 10308 | 9235 | 0 | 0 |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | original | 4 | occurrence | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | original | 4 | distinct_global | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | original | 4 | distinct_per_story | 0 | 100 | 10208 | 9915 | 0 | 0 |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | original | 5 | occurrence | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | original | 5 | distinct_global | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | original | 5 | distinct_per_story | 0 | 100 | 10108 | 10015 | 0 | 0 |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | generation | 2 | occurrence | 0.019939804 | 100 | 10632 | 6668 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | generation | 2 | distinct_global | 0.031643671 | 100 | 10632 | 6668 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | generation | 2 | distinct_per_story | 0.024905764 | 100 | 10632 | 6668 | 0 | 0.01398875 |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | generation | 3 | occurrence | 0.10862134 | 100 | 10532 | 9505 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | generation | 3 | distinct_global | 0.1202525 | 100 | 10532 | 9505 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | generation | 3 | distinct_per_story | 0.11863844 | 100 | 10532 | 9505 | 0 | 0.10077988 |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | generation | 4 | occurrence | 0.31873083 | 100 | 10432 | 10188 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | generation | 4 | distinct_global | 0.32606989 | 100 | 10432 | 10188 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | generation | 4 | distinct_per_story | 0.33039406 | 100 | 10432 | 10188 | 0.08 | 0.31666667 |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | generation | 5 | occurrence | 0.55720093 | 100 | 10332 | 10269 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | generation | 5 | distinct_global | 0.56042458 | 100 | 10332 | 10269 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | generation | 5 | distinct_per_story | 0.5673427 | 100 | 10332 | 10269 | 0.71 | 0.57573323 |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | original | 2 | occurrence | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | original | 2 | distinct_global | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | original | 2 | distinct_per_story | 0 | 100 | 10408 | 6368 | 0 | 0 |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | original | 3 | occurrence | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | original | 3 | distinct_global | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | original | 3 | distinct_per_story | 0 | 100 | 10308 | 9235 | 0 | 0 |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | original | 4 | occurrence | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | original | 4 | distinct_global | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | original | 4 | distinct_per_story | 0 | 100 | 10208 | 9915 | 0 | 0 |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | original | 5 | occurrence | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | original | 5 | distinct_global | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | original | 5 | distinct_per_story | 0 | 100 | 10108 | 10015 | 0 | 0 |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | generation | 2 | occurrence | 0.0020692034 | 100 | 8699 | 3480 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | generation | 2 | distinct_global | 0.0043103448 | 100 | 8699 | 3480 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | generation | 2 | distinct_per_story | 0.0025951908 | 100 | 8699 | 3480 | 0 | 0 |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | generation | 3 | occurrence | 0.017443889 | 100 | 8599 | 5535 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | generation | 3 | distinct_global | 0.025474255 | 100 | 8599 | 5535 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | generation | 3 | distinct_per_story | 0.020152339 | 100 | 8599 | 5535 | 0 | 0 |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | generation | 4 | occurrence | 0.079538769 | 100 | 8499 | 6513 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | generation | 4 | distinct_global | 0.0864425 | 100 | 8499 | 6513 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | generation | 4 | distinct_per_story | 0.078320795 | 100 | 8499 | 6513 | 0 | 0.049193548 |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | generation | 5 | occurrence | 0.19621383 | 100 | 8399 | 7009 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | generation | 5 | distinct_global | 0.19032672 | 100 | 8399 | 7009 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | generation | 5 | distinct_per_story | 0.18555153 | 100 | 8399 | 7009 | 0.01 | 0.15115894 |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | original | 2 | occurrence | 0.00402955 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | original | 2 | distinct_global | 0.0065532844 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | original | 2 | distinct_per_story | 0.0047525622 | 100 | 10423 | 6409 | 0 | 0 |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | original | 3 | occurrence | 0.040782718 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | original | 3 | distinct_global | 0.045213629 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | original | 3 | distinct_per_story | 0.043566233 | 100 | 10323 | 9245 | 0 | 0.018621503 |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | original | 4 | occurrence | 0.14105448 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | original | 4 | distinct_global | 0.14504586 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | original | 4 | distinct_per_story | 0.14631691 | 100 | 10223 | 9921 | 0 | 0.1323508 |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | original | 5 | occurrence | 0.27946261 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | original | 5 | distinct_global | 0.28139002 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | original | 5 | distinct_per_story | 0.28888245 | 100 | 10123 | 10043 | 0.21 | 0.29586701 |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | generation | 2 | occurrence | 0.017746479 | 100 | 10650 | 6553 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | generation | 2 | distinct_global | 0.028841752 | 100 | 10650 | 6553 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | generation | 2 | distinct_per_story | 0.01945136 | 100 | 10650 | 6553 | 0 | 0.014998315 |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | generation | 3 | occurrence | 0.1042654 | 100 | 10550 | 9499 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | generation | 3 | distinct_global | 0.11569639 | 100 | 10550 | 9499 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | generation | 3 | distinct_per_story | 0.10255615 | 100 | 10550 | 9499 | 0 | 0.094044811 |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | generation | 4 | occurrence | 0.30842105 | 100 | 10450 | 10165 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | generation | 4 | distinct_global | 0.31687162 | 100 | 10450 | 10165 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | generation | 4 | distinct_per_story | 0.302866 | 100 | 10450 | 10165 | 0 | 0.29470828 |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | generation | 5 | occurrence | 0.54376812 | 100 | 10350 | 10265 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | generation | 5 | distinct_global | 0.5481734 | 100 | 10350 | 10265 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | generation | 5 | distinct_per_story | 0.53767876 | 100 | 10350 | 10265 | 0.64 | 0.54392857 |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | original | 2 | occurrence | 0.00402955 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | original | 2 | distinct_global | 0.0065532844 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | original | 2 | distinct_per_story | 0.0047525622 | 100 | 10423 | 6409 | 0 | 0 |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | original | 3 | occurrence | 0.040782718 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | original | 3 | distinct_global | 0.045213629 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | original | 3 | distinct_per_story | 0.043566233 | 100 | 10323 | 9245 | 0 | 0.018621503 |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | original | 4 | occurrence | 0.14105448 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | original | 4 | distinct_global | 0.14504586 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | original | 4 | distinct_per_story | 0.14631691 | 100 | 10223 | 9921 | 0 | 0.1323508 |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | original | 5 | occurrence | 0.27946261 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | original | 5 | distinct_global | 0.28139002 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | original | 5 | distinct_per_story | 0.28888245 | 100 | 10123 | 10043 | 0.21 | 0.29586701 |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | generation | 2 | occurrence | 0.0012470241 | 100 | 8821 | 3609 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | generation | 2 | distinct_global | 0.0030479357 | 100 | 8821 | 3609 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | generation | 2 | distinct_per_story | 0.0018245611 | 100 | 8821 | 3609 | 0 | 0 |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | generation | 3 | occurrence | 0.016741199 | 100 | 8721 | 5751 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | generation | 3 | distinct_global | 0.023300296 | 100 | 8721 | 5751 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | generation | 3 | distinct_per_story | 0.019361028 | 100 | 8721 | 5751 | 0 | 0.0070098039 |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | generation | 4 | occurrence | 0.077369215 | 100 | 8621 | 6773 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | generation | 4 | distinct_global | 0.087996457 | 100 | 8621 | 6773 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | generation | 4 | distinct_per_story | 0.081579185 | 100 | 8621 | 6773 | 0 | 0.069678914 |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | generation | 5 | occurrence | 0.19481282 | 100 | 8521 | 7268 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | generation | 5 | distinct_global | 0.20528343 | 100 | 8521 | 7268 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | generation | 5 | distinct_per_story | 0.19969108 | 100 | 8521 | 7268 | 0.01 | 0.18614719 |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | original | 2 | occurrence | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | original | 2 | distinct_global | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | original | 2 | distinct_per_story | 0 | 100 | 10408 | 6368 | 0 | 0 |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | original | 3 | occurrence | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | original | 3 | distinct_global | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | original | 3 | distinct_per_story | 0 | 100 | 10308 | 9235 | 0 | 0 |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | original | 4 | occurrence | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | original | 4 | distinct_global | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | original | 4 | distinct_per_story | 0 | 100 | 10208 | 9915 | 0 | 0 |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | original | 5 | occurrence | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | original | 5 | distinct_global | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | original | 5 | distinct_per_story | 0 | 100 | 10108 | 10015 | 0 | 0 |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | generation | 2 | occurrence | 0.021805927 | 100 | 10089 | 6547 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | generation | 2 | distinct_global | 0.033297694 | 100 | 10089 | 6547 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | generation | 2 | distinct_per_story | 0.022717941 | 100 | 10089 | 6547 | 0 | 0.013701201 |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | generation | 3 | occurrence | 0.12153369 | 100 | 9989 | 9187 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | generation | 3 | distinct_global | 0.13192555 | 100 | 9989 | 9187 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | generation | 3 | distinct_per_story | 0.12032858 | 100 | 9989 | 9187 | 0 | 0.11237374 |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | generation | 4 | occurrence | 0.33714228 | 100 | 9889 | 9714 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | generation | 4 | distinct_global | 0.34311303 | 100 | 9889 | 9714 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | generation | 4 | distinct_per_story | 0.33570378 | 100 | 9889 | 9714 | 0.09 | 0.3319209 |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | generation | 5 | occurrence | 0.57554398 | 100 | 9789 | 9743 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | generation | 5 | distinct_global | 0.57815868 | 100 | 9789 | 9743 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | generation | 5 | distinct_per_story | 0.57307661 | 100 | 9789 | 9743 | 0.72 | 0.5742732 |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | original | 2 | occurrence | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | original | 2 | distinct_global | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | original | 2 | distinct_per_story | 0 | 100 | 10408 | 6368 | 0 | 0 |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | original | 3 | occurrence | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | original | 3 | distinct_global | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | original | 3 | distinct_per_story | 0 | 100 | 10308 | 9235 | 0 | 0 |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | original | 4 | occurrence | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | original | 4 | distinct_global | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | original | 4 | distinct_per_story | 0 | 100 | 10208 | 9915 | 0 | 0 |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | original | 5 | occurrence | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | original | 5 | distinct_global | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | original | 5 | distinct_per_story | 0 | 100 | 10108 | 10015 | 0 | 0 |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | generation | 2 | occurrence | 0.0011339154 | 100 | 8819 | 3758 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | generation | 2 | distinct_global | 0.0026609899 | 100 | 8819 | 3758 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | generation | 2 | distinct_per_story | 0.0018497245 | 100 | 8819 | 3758 | 0 | 0 |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | generation | 3 | occurrence | 0.016171579 | 100 | 8719 | 6022 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | generation | 3 | distinct_global | 0.021587512 | 100 | 8719 | 6022 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | generation | 3 | distinct_per_story | 0.01898857 | 100 | 8719 | 6022 | 0 | 0.0035460993 |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | generation | 4 | occurrence | 0.069381599 | 100 | 8619 | 7098 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | generation | 4 | distinct_global | 0.076641307 | 100 | 8619 | 7098 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | generation | 4 | distinct_per_story | 0.072196702 | 100 | 8619 | 7098 | 0 | 0.056349206 |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | generation | 5 | occurrence | 0.18182885 | 100 | 8519 | 7589 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | generation | 5 | distinct_global | 0.18737647 | 100 | 8519 | 7589 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | generation | 5 | distinct_per_story | 0.18328276 | 100 | 8519 | 7589 | 0 | 0.1747093 |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | original | 2 | occurrence | 0.00402955 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | original | 2 | distinct_global | 0.0065532844 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | original | 2 | distinct_per_story | 0.0047525622 | 100 | 10423 | 6409 | 0 | 0 |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | original | 3 | occurrence | 0.040782718 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | original | 3 | distinct_global | 0.045213629 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | original | 3 | distinct_per_story | 0.043566233 | 100 | 10323 | 9245 | 0 | 0.018621503 |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | original | 4 | occurrence | 0.14105448 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | original | 4 | distinct_global | 0.14504586 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | original | 4 | distinct_per_story | 0.14631691 | 100 | 10223 | 9921 | 0 | 0.1323508 |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | original | 5 | occurrence | 0.27946261 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | original | 5 | distinct_global | 0.28139002 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | original | 5 | distinct_per_story | 0.28888245 | 100 | 10123 | 10043 | 0.21 | 0.29586701 |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | generation | 2 | occurrence | 0.022420615 | 100 | 9857 | 6255 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | generation | 2 | distinct_global | 0.035171863 | 100 | 9857 | 6255 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | generation | 2 | distinct_per_story | 0.024585694 | 100 | 9857 | 6255 | 0 | 0.017862839 |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | generation | 3 | occurrence | 0.11468689 | 100 | 9757 | 8868 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | generation | 3 | distinct_global | 0.12618403 | 100 | 9757 | 8868 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | generation | 3 | distinct_per_story | 0.1140874 | 100 | 9757 | 8868 | 0 | 0.11173533 |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | generation | 4 | occurrence | 0.31510821 | 100 | 9657 | 9441 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | generation | 4 | distinct_global | 0.32210571 | 100 | 9657 | 9441 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | generation | 4 | distinct_per_story | 0.30853486 | 100 | 9657 | 9441 | 0.02 | 0.31901426 |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | generation | 5 | occurrence | 0.54305744 | 100 | 9557 | 9492 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | generation | 5 | distinct_global | 0.54656553 | 100 | 9557 | 9492 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | generation | 5 | distinct_per_story | 0.53463442 | 100 | 9557 | 9492 | 0.61 | 0.54737516 |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | original | 2 | occurrence | 0.00402955 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | original | 2 | distinct_global | 0.0065532844 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | original | 2 | distinct_per_story | 0.0047525622 | 100 | 10423 | 6409 | 0 | 0 |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | original | 3 | occurrence | 0.040782718 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | original | 3 | distinct_global | 0.045213629 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | original | 3 | distinct_per_story | 0.043566233 | 100 | 10323 | 9245 | 0 | 0.018621503 |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | original | 4 | occurrence | 0.14105448 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | original | 4 | distinct_global | 0.14504586 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | original | 4 | distinct_per_story | 0.14631691 | 100 | 10223 | 9921 | 0 | 0.1323508 |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | original | 5 | occurrence | 0.27946261 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | original | 5 | distinct_global | 0.28139002 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | original | 5 | distinct_per_story | 0.28888245 | 100 | 10123 | 10043 | 0.21 | 0.29586701 |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | generation | 2 | occurrence | 0.00089007566 | 100 | 8988 | 3635 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | generation | 2 | distinct_global | 0.0022008253 | 100 | 8988 | 3635 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | generation | 2 | distinct_per_story | 0.0016499229 | 100 | 8988 | 3635 | 0 | 0 |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | generation | 3 | occurrence | 0.019351935 | 100 | 8888 | 5787 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | generation | 3 | distinct_global | 0.025228961 | 100 | 8888 | 5787 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | generation | 3 | distinct_per_story | 0.022254087 | 100 | 8888 | 5787 | 0 | 0.012362637 |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | generation | 4 | occurrence | 0.079540282 | 100 | 8788 | 6794 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | generation | 4 | distinct_global | 0.089049161 | 100 | 8788 | 6794 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | generation | 4 | distinct_per_story | 0.085366098 | 100 | 8788 | 6794 | 0 | 0.076197388 |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | generation | 5 | occurrence | 0.20488029 | 100 | 8688 | 7283 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | generation | 5 | distinct_global | 0.2040368 | 100 | 8688 | 7283 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | generation | 5 | distinct_per_story | 0.20145672 | 100 | 8688 | 7283 | 0.02 | 0.18237251 |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | original | 2 | occurrence | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | original | 2 | distinct_global | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | original | 2 | distinct_per_story | 0 | 100 | 10408 | 6368 | 0 | 0 |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | original | 3 | occurrence | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | original | 3 | distinct_global | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | original | 3 | distinct_per_story | 0 | 100 | 10308 | 9235 | 0 | 0 |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | original | 4 | occurrence | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | original | 4 | distinct_global | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | original | 4 | distinct_per_story | 0 | 100 | 10208 | 9915 | 0 | 0 |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | original | 5 | occurrence | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | original | 5 | distinct_global | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | original | 5 | distinct_per_story | 0 | 100 | 10108 | 10015 | 0 | 0 |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | generation | 2 | occurrence | 0.018210833 | 100 | 10653 | 6742 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | generation | 2 | distinct_global | 0.028774844 | 100 | 10653 | 6742 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | generation | 2 | distinct_per_story | 0.020576579 | 100 | 10653 | 6742 | 0 | 0.015209345 |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | generation | 3 | occurrence | 0.1123851 | 100 | 10553 | 9580 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | generation | 3 | distinct_global | 0.12379958 | 100 | 10553 | 9580 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | generation | 3 | distinct_per_story | 0.11751686 | 100 | 10553 | 9580 | 0 | 0.10376152 |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | generation | 4 | occurrence | 0.32335215 | 100 | 10453 | 10239 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | generation | 4 | distinct_global | 0.3300127 | 100 | 10453 | 10239 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | generation | 4 | distinct_per_story | 0.32878334 | 100 | 10453 | 10239 | 0.06 | 0.316058 |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | generation | 5 | occurrence | 0.56205931 | 100 | 10353 | 10305 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | generation | 5 | distinct_global | 0.56438622 | 100 | 10353 | 10305 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | generation | 5 | distinct_per_story | 0.56629029 | 100 | 10353 | 10305 | 0.7 | 0.57787548 |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | original | 2 | occurrence | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | original | 2 | distinct_global | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | original | 2 | distinct_per_story | 0 | 100 | 10408 | 6368 | 0 | 0 |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | original | 3 | occurrence | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | original | 3 | distinct_global | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | original | 3 | distinct_per_story | 0 | 100 | 10308 | 9235 | 0 | 0 |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | original | 4 | occurrence | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | original | 4 | distinct_global | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | original | 4 | distinct_per_story | 0 | 100 | 10208 | 9915 | 0 | 0 |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | original | 5 | occurrence | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | original | 5 | distinct_global | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | original | 5 | distinct_per_story | 0 | 100 | 10108 | 10015 | 0 | 0 |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | generation | 2 | occurrence | 0.0028285466 | 100 | 9192 | 3596 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | generation | 2 | distinct_global | 0.0063959956 | 100 | 9192 | 3596 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | generation | 2 | distinct_per_story | 0.0044689991 | 100 | 9192 | 3596 | 0 | 0 |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | generation | 3 | occurrence | 0.019797624 | 100 | 9092 | 5750 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | generation | 3 | distinct_global | 0.022086957 | 100 | 9092 | 5750 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | generation | 3 | distinct_per_story | 0.019733317 | 100 | 9092 | 5750 | 0 | 0.0034965035 |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | generation | 4 | occurrence | 0.082406584 | 100 | 8992 | 6802 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | generation | 4 | distinct_global | 0.079388415 | 100 | 8992 | 6802 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | generation | 4 | distinct_per_story | 0.076152225 | 100 | 8992 | 6802 | 0 | 0.054054054 |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | generation | 5 | occurrence | 0.19309492 | 100 | 8892 | 7303 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | generation | 5 | distinct_global | 0.18019992 | 100 | 8892 | 7303 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | generation | 5 | distinct_per_story | 0.17875359 | 100 | 8892 | 7303 | 0 | 0.15174288 |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | original | 2 | occurrence | 0.00402955 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | original | 2 | distinct_global | 0.0065532844 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | original | 2 | distinct_per_story | 0.0047525622 | 100 | 10423 | 6409 | 0 | 0 |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | original | 3 | occurrence | 0.040782718 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | original | 3 | distinct_global | 0.045213629 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | original | 3 | distinct_per_story | 0.043566233 | 100 | 10323 | 9245 | 0 | 0.018621503 |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | original | 4 | occurrence | 0.14105448 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | original | 4 | distinct_global | 0.14504586 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | original | 4 | distinct_per_story | 0.14631691 | 100 | 10223 | 9921 | 0 | 0.1323508 |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | original | 5 | occurrence | 0.27946261 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | original | 5 | distinct_global | 0.28139002 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | original | 5 | distinct_per_story | 0.28888245 | 100 | 10123 | 10043 | 0.21 | 0.29586701 |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | generation | 2 | occurrence | 0.017901542 | 100 | 10055 | 6319 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | generation | 2 | distinct_global | 0.02848552 | 100 | 10055 | 6319 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | generation | 2 | distinct_per_story | 0.021386251 | 100 | 10055 | 6319 | 0 | 0.011267695 |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | generation | 3 | occurrence | 0.10467102 | 100 | 9955 | 8984 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | generation | 3 | distinct_global | 0.11587266 | 100 | 9955 | 8984 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | generation | 3 | distinct_per_story | 0.1154972 | 100 | 9955 | 8984 | 0.01 | 0.097871905 |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | generation | 4 | occurrence | 0.3058346 | 100 | 9855 | 9600 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | generation | 4 | distinct_global | 0.31375 | 100 | 9855 | 9600 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | generation | 4 | distinct_per_story | 0.31891998 | 100 | 9855 | 9600 | 0.1 | 0.31077373 |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | generation | 5 | occurrence | 0.54505382 | 100 | 9755 | 9672 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | generation | 5 | distinct_global | 0.54921423 | 100 | 9755 | 9672 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | generation | 5 | distinct_per_story | 0.55197019 | 100 | 9755 | 9672 | 0.63 | 0.56476392 |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | original | 2 | occurrence | 0.00402955 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | original | 2 | distinct_global | 0.0065532844 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | original | 2 | distinct_per_story | 0.0047525622 | 100 | 10423 | 6409 | 0 | 0 |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | original | 3 | occurrence | 0.040782718 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | original | 3 | distinct_global | 0.045213629 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | original | 3 | distinct_per_story | 0.043566233 | 100 | 10323 | 9245 | 0 | 0.018621503 |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | original | 4 | occurrence | 0.14105448 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | original | 4 | distinct_global | 0.14504586 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | original | 4 | distinct_per_story | 0.14631691 | 100 | 10223 | 9921 | 0 | 0.1323508 |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | original | 5 | occurrence | 0.27946261 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | original | 5 | distinct_global | 0.28139002 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | original | 5 | distinct_per_story | 0.28888245 | 100 | 10123 | 10043 | 0.21 | 0.29586701 |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | generation | 2 | occurrence | 0.00088300221 | 100 | 9060 | 3535 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | generation | 2 | distinct_global | 0.001980198 | 100 | 9060 | 3535 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | generation | 2 | distinct_per_story | 0.0014149319 | 100 | 9060 | 3535 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | generation | 3 | occurrence | 0.018080357 | 100 | 8960 | 5674 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | generation | 3 | distinct_global | 0.024673951 | 100 | 8960 | 5674 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | generation | 3 | distinct_per_story | 0.022607229 | 100 | 8960 | 5674 | 0 | 0.01282262 |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | generation | 4 | occurrence | 0.085440181 | 100 | 8860 | 6767 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | generation | 4 | distinct_global | 0.084675632 | 100 | 8860 | 6767 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | generation | 4 | distinct_per_story | 0.082336998 | 100 | 8860 | 6767 | 0 | 0.067449792 |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | generation | 5 | occurrence | 0.20205479 | 100 | 8760 | 7313 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | generation | 5 | distinct_global | 0.1923971 | 100 | 8760 | 7313 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | generation | 5 | distinct_per_story | 0.1893047 | 100 | 8760 | 7313 | 0.02 | 0.16659659 |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | original | 2 | occurrence | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | original | 2 | distinct_global | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | original | 2 | distinct_per_story | 0 | 100 | 10408 | 6368 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | original | 3 | occurrence | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | original | 3 | distinct_global | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | original | 3 | distinct_per_story | 0 | 100 | 10308 | 9235 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | original | 4 | occurrence | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | original | 4 | distinct_global | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | original | 4 | distinct_per_story | 0 | 100 | 10208 | 9915 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | original | 5 | occurrence | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | original | 5 | distinct_global | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | original | 5 | distinct_per_story | 0 | 100 | 10108 | 10015 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | generation | 2 | occurrence | 0.019609665 | 100 | 10760 | 6911 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | generation | 2 | distinct_global | 0.030241644 | 100 | 10760 | 6911 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | generation | 2 | distinct_per_story | 0.022519984 | 100 | 10760 | 6911 | 0 | 0.014626595 |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | generation | 3 | occurrence | 0.11510319 | 100 | 10660 | 9754 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | generation | 3 | distinct_global | 0.12548698 | 100 | 10660 | 9754 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | generation | 3 | distinct_per_story | 0.12274532 | 100 | 10660 | 9754 | 0.01 | 0.11374663 |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | generation | 4 | occurrence | 0.3313447 | 100 | 10560 | 10339 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | generation | 4 | distinct_global | 0.33823387 | 100 | 10560 | 10339 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | generation | 4 | distinct_per_story | 0.33694898 | 100 | 10560 | 10339 | 0.08 | 0.33333333 |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | generation | 5 | occurrence | 0.57992352 | 100 | 10460 | 10394 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | generation | 5 | distinct_global | 0.58341351 | 100 | 10460 | 10394 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | generation | 5 | distinct_per_story | 0.58487536 | 100 | 10460 | 10394 | 0.74 | 0.58280591 |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | original | 2 | occurrence | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | original | 2 | distinct_global | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | original | 2 | distinct_per_story | 0 | 100 | 10408 | 6368 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | original | 3 | occurrence | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | original | 3 | distinct_global | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | original | 3 | distinct_per_story | 0 | 100 | 10308 | 9235 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | original | 4 | occurrence | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | original | 4 | distinct_global | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | original | 4 | distinct_per_story | 0 | 100 | 10208 | 9915 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | original | 5 | occurrence | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | original | 5 | distinct_global | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | original | 5 | distinct_per_story | 0 | 100 | 10108 | 10015 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | generation | 2 | occurrence | 0.002199736 | 100 | 9092 | 3637 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | generation | 2 | distinct_global | 0.0038493264 | 100 | 9092 | 3637 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | generation | 2 | distinct_per_story | 0.0024345758 | 100 | 9092 | 3637 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | generation | 3 | occurrence | 0.016347865 | 100 | 8992 | 5769 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | generation | 3 | distinct_global | 0.021494193 | 100 | 8992 | 5769 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | generation | 3 | distinct_per_story | 0.019116141 | 100 | 8992 | 5769 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | generation | 4 | occurrence | 0.075123707 | 100 | 8892 | 6767 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | generation | 4 | distinct_global | 0.080981232 | 100 | 8892 | 6767 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | generation | 4 | distinct_per_story | 0.074177108 | 100 | 8892 | 6767 | 0 | 0.052911534 |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | generation | 5 | occurrence | 0.19699727 | 100 | 8792 | 7256 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | generation | 5 | distinct_global | 0.19335722 | 100 | 8792 | 7256 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | generation | 5 | distinct_per_story | 0.18275022 | 100 | 8792 | 7256 | 0 | 0.17071394 |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | original | 2 | occurrence | 0.00402955 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | original | 2 | distinct_global | 0.0065532844 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | original | 2 | distinct_per_story | 0.0047525622 | 100 | 10423 | 6409 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | original | 3 | occurrence | 0.040782718 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | original | 3 | distinct_global | 0.045213629 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | original | 3 | distinct_per_story | 0.043566233 | 100 | 10323 | 9245 | 0 | 0.018621503 |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | original | 4 | occurrence | 0.14105448 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | original | 4 | distinct_global | 0.14504586 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | original | 4 | distinct_per_story | 0.14631691 | 100 | 10223 | 9921 | 0 | 0.1323508 |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | original | 5 | occurrence | 0.27946261 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | original | 5 | distinct_global | 0.28139002 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | original | 5 | distinct_per_story | 0.28888245 | 100 | 10123 | 10043 | 0.21 | 0.29586701 |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | generation | 2 | occurrence | 0.018547141 | 100 | 10352 | 6402 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | generation | 2 | distinct_global | 0.029990628 | 100 | 10352 | 6402 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | generation | 2 | distinct_per_story | 0.019411001 | 100 | 10352 | 6402 | 0 | 0.011363636 |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | generation | 3 | occurrence | 0.10768631 | 100 | 10252 | 9265 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | generation | 3 | distinct_global | 0.11915812 | 100 | 10252 | 9265 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | generation | 3 | distinct_per_story | 0.11038371 | 100 | 10252 | 9265 | 0 | 0.097724017 |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | generation | 4 | occurrence | 0.30585106 | 100 | 10152 | 9924 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | generation | 4 | distinct_global | 0.31287787 | 100 | 10152 | 9924 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | generation | 4 | distinct_per_story | 0.30712156 | 100 | 10152 | 9924 | 0.06 | 0.29396135 |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | generation | 5 | occurrence | 0.54068842 | 100 | 10052 | 9974 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | generation | 5 | distinct_global | 0.54481652 | 100 | 10052 | 9974 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | generation | 5 | distinct_per_story | 0.53936226 | 100 | 10052 | 9974 | 0.63 | 0.55381274 |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | original | 2 | occurrence | 0.00402955 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | original | 2 | distinct_global | 0.0065532844 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | original | 2 | distinct_per_story | 0.0047525622 | 100 | 10423 | 6409 | 0 | 0 |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | original | 3 | occurrence | 0.040782718 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | original | 3 | distinct_global | 0.045213629 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | original | 3 | distinct_per_story | 0.043566233 | 100 | 10323 | 9245 | 0 | 0.018621503 |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | original | 4 | occurrence | 0.14105448 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | original | 4 | distinct_global | 0.14504586 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | original | 4 | distinct_per_story | 0.14631691 | 100 | 10223 | 9921 | 0 | 0.1323508 |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | original | 5 | occurrence | 0.27946261 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | original | 5 | distinct_global | 0.28139002 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | original | 5 | distinct_per_story | 0.28888245 | 100 | 10123 | 10043 | 0.21 | 0.29586701 |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | generation | 2 | occurrence | 0.0011946134 | 100 | 9208 | 3668 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | generation | 2 | distinct_global | 0.0027262814 | 100 | 9208 | 3668 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | generation | 2 | distinct_per_story | 0.0016700592 | 100 | 9208 | 3668 | 0 | 0 |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | generation | 3 | occurrence | 0.017676768 | 100 | 9108 | 5898 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | generation | 3 | distinct_global | 0.02543235 | 100 | 9108 | 5898 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | generation | 3 | distinct_per_story | 0.022184249 | 100 | 9108 | 5898 | 0 | 0.010757663 |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | generation | 4 | occurrence | 0.075488455 | 100 | 9008 | 7032 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | generation | 4 | distinct_global | 0.086746303 | 100 | 9008 | 7032 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | generation | 4 | distinct_per_story | 0.080719564 | 100 | 9008 | 7032 | 0 | 0.058846154 |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | generation | 5 | occurrence | 0.19387068 | 100 | 8908 | 7586 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | generation | 5 | distinct_global | 0.20181914 | 100 | 8908 | 7586 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | generation | 5 | distinct_per_story | 0.19469136 | 100 | 8908 | 7586 | 0.01 | 0.18465909 |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | original | 2 | occurrence | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | original | 2 | distinct_global | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | original | 2 | distinct_per_story | 0 | 100 | 10408 | 6368 | 0 | 0 |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | original | 3 | occurrence | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | original | 3 | distinct_global | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | original | 3 | distinct_per_story | 0 | 100 | 10308 | 9235 | 0 | 0 |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | original | 4 | occurrence | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | original | 4 | distinct_global | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | original | 4 | distinct_per_story | 0 | 100 | 10208 | 9915 | 0 | 0 |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | original | 5 | occurrence | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | original | 5 | distinct_global | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | original | 5 | distinct_per_story | 0 | 100 | 10108 | 10015 | 0 | 0 |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | generation | 2 | occurrence | 0.01739042 | 100 | 9833 | 6275 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | generation | 2 | distinct_global | 0.027250996 | 100 | 9833 | 6275 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | generation | 2 | distinct_per_story | 0.019476821 | 100 | 9833 | 6275 | 0 | 0.014871738 |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | generation | 3 | occurrence | 0.10972979 | 100 | 9733 | 8910 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | generation | 3 | distinct_global | 0.11986532 | 100 | 9733 | 8910 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | generation | 3 | distinct_per_story | 0.11112951 | 100 | 9733 | 8910 | 0 | 0.10095541 |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | generation | 4 | occurrence | 0.31402471 | 100 | 9633 | 9455 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | generation | 4 | distinct_global | 0.31993654 | 100 | 9633 | 9455 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | generation | 4 | distinct_per_story | 0.31202809 | 100 | 9633 | 9455 | 0.05 | 0.30901857 |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | generation | 5 | occurrence | 0.56015945 | 100 | 9533 | 9502 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | generation | 5 | distinct_global | 0.56198695 | 100 | 9533 | 9502 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | generation | 5 | distinct_per_story | 0.55502375 | 100 | 9533 | 9502 | 0.73 | 0.55801714 |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | original | 2 | occurrence | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | original | 2 | distinct_global | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | original | 2 | distinct_per_story | 0 | 100 | 10408 | 6368 | 0 | 0 |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | original | 3 | occurrence | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | original | 3 | distinct_global | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | original | 3 | distinct_per_story | 0 | 100 | 10308 | 9235 | 0 | 0 |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | original | 4 | occurrence | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | original | 4 | distinct_global | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | original | 4 | distinct_per_story | 0 | 100 | 10208 | 9915 | 0 | 0 |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | original | 5 | occurrence | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | original | 5 | distinct_global | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | original | 5 | distinct_per_story | 0 | 100 | 10108 | 10015 | 0 | 0 |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | generation | 2 | occurrence | 0.0026411357 | 100 | 9087 | 3623 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | generation | 2 | distinct_global | 0.0060723158 | 100 | 9087 | 3623 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | generation | 2 | distinct_per_story | 0.0043767403 | 100 | 9087 | 3623 | 0 | 0 |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | generation | 3 | occurrence | 0.025369979 | 100 | 8987 | 5770 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | generation | 3 | distinct_global | 0.024610052 | 100 | 8987 | 5770 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | generation | 3 | distinct_per_story | 0.0214957 | 100 | 8987 | 5770 | 0 | 0.0037593985 |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | generation | 4 | occurrence | 0.077416451 | 100 | 8887 | 6774 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | generation | 4 | distinct_global | 0.078092707 | 100 | 8887 | 6774 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | generation | 4 | distinct_per_story | 0.074506282 | 100 | 8887 | 6774 | 0 | 0.060606061 |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | generation | 5 | occurrence | 0.19153295 | 100 | 8787 | 7273 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | generation | 5 | distinct_global | 0.18424309 | 100 | 8787 | 7273 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | generation | 5 | distinct_per_story | 0.18357714 | 100 | 8787 | 7273 | 0.02 | 0.16978144 |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | original | 2 | occurrence | 0.00402955 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | original | 2 | distinct_global | 0.0065532844 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | original | 2 | distinct_per_story | 0.0047525622 | 100 | 10423 | 6409 | 0 | 0 |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | original | 3 | occurrence | 0.040782718 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | original | 3 | distinct_global | 0.045213629 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | original | 3 | distinct_per_story | 0.043566233 | 100 | 10323 | 9245 | 0 | 0.018621503 |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | original | 4 | occurrence | 0.14105448 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | original | 4 | distinct_global | 0.14504586 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | original | 4 | distinct_per_story | 0.14631691 | 100 | 10223 | 9921 | 0 | 0.1323508 |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | original | 5 | occurrence | 0.27946261 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | original | 5 | distinct_global | 0.28139002 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | original | 5 | distinct_per_story | 0.28888245 | 100 | 10123 | 10043 | 0.21 | 0.29586701 |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | generation | 2 | occurrence | 0.01720495 | 100 | 9939 | 6202 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | generation | 2 | distinct_global | 0.027571751 | 100 | 9939 | 6202 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | generation | 2 | distinct_per_story | 0.018058416 | 100 | 9939 | 6202 | 0 | 0.0084042405 |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | generation | 3 | occurrence | 0.10803943 | 100 | 9839 | 8917 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | generation | 3 | distinct_global | 0.11909835 | 100 | 9839 | 8917 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | generation | 3 | distinct_per_story | 0.11070554 | 100 | 9839 | 8917 | 0 | 0.10023017 |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | generation | 4 | occurrence | 0.3051648 | 100 | 9739 | 9515 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | generation | 4 | distinct_global | 0.31203363 | 100 | 9739 | 9515 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | generation | 4 | distinct_per_story | 0.30599934 | 100 | 9739 | 9515 | 0.05 | 0.29974803 |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | generation | 5 | occurrence | 0.53657018 | 100 | 9639 | 9587 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | generation | 5 | distinct_global | 0.53927193 | 100 | 9639 | 9587 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | generation | 5 | distinct_per_story | 0.53825338 | 100 | 9639 | 9587 | 0.59 | 0.54018177 |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | original | 2 | occurrence | 0.00402955 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | original | 2 | distinct_global | 0.0065532844 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | original | 2 | distinct_per_story | 0.0047525622 | 100 | 10423 | 6409 | 0 | 0 |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | original | 3 | occurrence | 0.040782718 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | original | 3 | distinct_global | 0.045213629 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | original | 3 | distinct_per_story | 0.043566233 | 100 | 10323 | 9245 | 0 | 0.018621503 |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | original | 4 | occurrence | 0.14105448 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | original | 4 | distinct_global | 0.14504586 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | original | 4 | distinct_per_story | 0.14631691 | 100 | 10223 | 9921 | 0 | 0.1323508 |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | original | 5 | occurrence | 0.27946261 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | original | 5 | distinct_global | 0.28139002 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | original | 5 | distinct_per_story | 0.28888245 | 100 | 10123 | 10043 | 0.21 | 0.29586701 |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | generation | 2 | occurrence | 0.0021179356 | 100 | 8971 | 3760 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | generation | 2 | distinct_global | 0.0045212766 | 100 | 8971 | 3760 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | generation | 2 | distinct_per_story | 0.0027418243 | 100 | 8971 | 3760 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | generation | 3 | occurrence | 0.017472664 | 100 | 8871 | 5910 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | generation | 3 | distinct_global | 0.024703892 | 100 | 8871 | 5910 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | generation | 3 | distinct_per_story | 0.020736862 | 100 | 8871 | 5910 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | generation | 4 | occurrence | 0.075932049 | 100 | 8771 | 6901 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | generation | 4 | distinct_global | 0.089697145 | 100 | 8771 | 6901 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | generation | 4 | distinct_per_story | 0.083273309 | 100 | 8771 | 6901 | 0 | 0.068782026 |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | generation | 5 | occurrence | 0.1981317 | 100 | 8671 | 7372 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | generation | 5 | distinct_global | 0.20293001 | 100 | 8671 | 7372 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | generation | 5 | distinct_per_story | 0.19508906 | 100 | 8671 | 7372 | 0 | 0.19104643 |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | original | 2 | occurrence | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | original | 2 | distinct_global | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | original | 2 | distinct_per_story | 0 | 100 | 10408 | 6368 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | original | 3 | occurrence | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | original | 3 | distinct_global | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | original | 3 | distinct_per_story | 0 | 100 | 10308 | 9235 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | original | 4 | occurrence | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | original | 4 | distinct_global | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | original | 4 | distinct_per_story | 0 | 100 | 10208 | 9915 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | original | 5 | occurrence | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | original | 5 | distinct_global | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | original | 5 | distinct_per_story | 0 | 100 | 10108 | 10015 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | generation | 2 | occurrence | 0.015700857 | 100 | 9681 | 6161 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | generation | 2 | distinct_global | 0.02467132 | 100 | 9681 | 6161 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | generation | 2 | distinct_per_story | 0.016627856 | 100 | 9681 | 6161 | 0 | 0.010695493 |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | generation | 3 | occurrence | 0.098006471 | 100 | 9581 | 8734 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | generation | 3 | distinct_global | 0.10751088 | 100 | 9581 | 8734 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | generation | 3 | distinct_per_story | 0.099082286 | 100 | 9581 | 8734 | 0 | 0.088803469 |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | generation | 4 | occurrence | 0.29437823 | 100 | 9481 | 9266 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | generation | 4 | distinct_global | 0.30120872 | 100 | 9481 | 9266 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | generation | 4 | distinct_per_story | 0.29063372 | 100 | 9481 | 9266 | 0.07 | 0.28205128 |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | generation | 5 | occurrence | 0.534378 | 100 | 9381 | 9325 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | generation | 5 | distinct_global | 0.53758713 | 100 | 9381 | 9325 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | generation | 5 | distinct_per_story | 0.52616671 | 100 | 9381 | 9325 | 0.56 | 0.51003613 |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | original | 2 | occurrence | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | original | 2 | distinct_global | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | original | 2 | distinct_per_story | 0 | 100 | 10408 | 6368 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | original | 3 | occurrence | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | original | 3 | distinct_global | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | original | 3 | distinct_per_story | 0 | 100 | 10308 | 9235 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | original | 4 | occurrence | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | original | 4 | distinct_global | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | original | 4 | distinct_per_story | 0 | 100 | 10208 | 9915 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | original | 5 | occurrence | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | original | 5 | distinct_global | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | original | 5 | distinct_per_story | 0 | 100 | 10108 | 10015 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | generation | 2 | occurrence | 0.0025502072 | 100 | 9411 | 3814 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | generation | 2 | distinct_global | 0.0049816466 | 100 | 9411 | 3814 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | generation | 2 | distinct_per_story | 0.0029470301 | 100 | 9411 | 3814 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | generation | 3 | occurrence | 0.016969176 | 100 | 9311 | 6082 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | generation | 3 | distinct_global | 0.021867807 | 100 | 9311 | 6082 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | generation | 3 | distinct_per_story | 0.018332636 | 100 | 9311 | 6082 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | generation | 4 | occurrence | 0.076864618 | 100 | 9211 | 7115 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | generation | 4 | distinct_global | 0.078706957 | 100 | 9211 | 7115 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | generation | 4 | distinct_per_story | 0.070435585 | 100 | 9211 | 7115 | 0 | 0.056079665 |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | generation | 5 | occurrence | 0.19909999 | 100 | 9111 | 7603 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | generation | 5 | distinct_global | 0.1926871 | 100 | 9111 | 7603 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | generation | 5 | distinct_per_story | 0.17797134 | 100 | 9111 | 7603 | 0.01 | 0.15695129 |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | original | 2 | occurrence | 0.00402955 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | original | 2 | distinct_global | 0.0065532844 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | original | 2 | distinct_per_story | 0.0047525622 | 100 | 10423 | 6409 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | original | 3 | occurrence | 0.040782718 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | original | 3 | distinct_global | 0.045213629 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | original | 3 | distinct_per_story | 0.043566233 | 100 | 10323 | 9245 | 0 | 0.018621503 |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | original | 4 | occurrence | 0.14105448 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | original | 4 | distinct_global | 0.14504586 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | original | 4 | distinct_per_story | 0.14631691 | 100 | 10223 | 9921 | 0 | 0.1323508 |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | original | 5 | occurrence | 0.27946261 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | original | 5 | distinct_global | 0.28139002 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | original | 5 | distinct_per_story | 0.28888245 | 100 | 10123 | 10043 | 0.21 | 0.29586701 |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | generation | 2 | occurrence | 0.016791403 | 100 | 10422 | 6433 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | generation | 2 | distinct_global | 0.027048034 | 100 | 10422 | 6433 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | generation | 2 | distinct_per_story | 0.019550914 | 100 | 10422 | 6433 | 0 | 0.012158167 |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | generation | 3 | occurrence | 0.10230575 | 100 | 10322 | 9312 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | generation | 3 | distinct_global | 0.1130799 | 100 | 10322 | 9312 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | generation | 3 | distinct_per_story | 0.10630293 | 100 | 10322 | 9312 | 0 | 0.098076923 |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | generation | 4 | occurrence | 0.29387595 | 100 | 10222 | 9993 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | generation | 4 | distinct_global | 0.30021015 | 100 | 10222 | 9993 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | generation | 4 | distinct_per_story | 0.29754222 | 100 | 10222 | 9993 | 0.08 | 0.3 |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | generation | 5 | occurrence | 0.5260818 | 100 | 10122 | 10063 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | generation | 5 | distinct_global | 0.52886813 | 100 | 10122 | 10063 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | generation | 5 | distinct_per_story | 0.52668186 | 100 | 10122 | 10063 | 0.54 | 0.53202895 |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | original | 2 | occurrence | 0.00402955 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | original | 2 | distinct_global | 0.0065532844 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | original | 2 | distinct_per_story | 0.0047525622 | 100 | 10423 | 6409 | 0 | 0 |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | original | 3 | occurrence | 0.040782718 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | original | 3 | distinct_global | 0.045213629 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | original | 3 | distinct_per_story | 0.043566233 | 100 | 10323 | 9245 | 0 | 0.018621503 |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | original | 4 | occurrence | 0.14105448 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | original | 4 | distinct_global | 0.14504586 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | original | 4 | distinct_per_story | 0.14631691 | 100 | 10223 | 9921 | 0 | 0.1323508 |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | original | 5 | occurrence | 0.27946261 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | original | 5 | distinct_global | 0.28139002 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | original | 5 | distinct_per_story | 0.28888245 | 100 | 10123 | 10043 | 0.21 | 0.29586701 |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | generation | 2 | occurrence | 0.0013649336 | 100 | 8059 | 3841 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | generation | 2 | distinct_global | 0.0028638375 | 100 | 8059 | 3841 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | generation | 2 | distinct_per_story | 0.0021133032 | 100 | 8059 | 3841 | 0 | 0 |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | generation | 3 | occurrence | 0.020354316 | 100 | 7959 | 5852 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | generation | 3 | distinct_global | 0.025632262 | 100 | 7959 | 5852 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | generation | 3 | distinct_per_story | 0.023744124 | 100 | 7959 | 5852 | 0 | 0.011050061 |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | generation | 4 | occurrence | 0.090469525 | 100 | 7859 | 6661 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | generation | 4 | distinct_global | 0.09983486 | 100 | 7859 | 6661 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | generation | 4 | distinct_per_story | 0.098222941 | 100 | 7859 | 6661 | 0 | 0.078278186 |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | generation | 5 | occurrence | 0.21059415 | 100 | 7759 | 7015 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | generation | 5 | distinct_global | 0.22024234 | 100 | 7759 | 7015 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | generation | 5 | distinct_per_story | 0.2235846 | 100 | 7759 | 7015 | 0.02 | 0.21215221 |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | original | 2 | occurrence | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | original | 2 | distinct_global | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | original | 2 | distinct_per_story | 0 | 100 | 10408 | 6368 | 0 | 0 |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | original | 3 | occurrence | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | original | 3 | distinct_global | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | original | 3 | distinct_per_story | 0 | 100 | 10308 | 9235 | 0 | 0 |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | original | 4 | occurrence | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | original | 4 | distinct_global | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | original | 4 | distinct_per_story | 0 | 100 | 10208 | 9915 | 0 | 0 |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | original | 5 | occurrence | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | original | 5 | distinct_global | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | original | 5 | distinct_per_story | 0 | 100 | 10108 | 10015 | 0 | 0 |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | generation | 2 | occurrence | 0.022011971 | 100 | 10358 | 6548 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | generation | 2 | distinct_global | 0.034667074 | 100 | 10358 | 6548 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | generation | 2 | distinct_per_story | 0.022883063 | 100 | 10358 | 6548 | 0 | 0.012549174 |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | generation | 3 | occurrence | 0.1187366 | 100 | 10258 | 9337 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | generation | 3 | distinct_global | 0.13023455 | 100 | 10258 | 9337 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | generation | 3 | distinct_per_story | 0.12223717 | 100 | 10258 | 9337 | 0.01 | 0.10638298 |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | generation | 4 | occurrence | 0.32260287 | 100 | 10158 | 9933 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | generation | 4 | distinct_global | 0.32970905 | 100 | 10158 | 9933 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | generation | 4 | distinct_per_story | 0.32725114 | 100 | 10158 | 9933 | 0.09 | 0.31499696 |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | generation | 5 | occurrence | 0.56522171 | 100 | 10058 | 9992 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | generation | 5 | distinct_global | 0.568755 | 100 | 10058 | 9992 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | generation | 5 | distinct_per_story | 0.57348088 | 100 | 10058 | 9992 | 0.71 | 0.57028633 |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | original | 2 | occurrence | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | original | 2 | distinct_global | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | original | 2 | distinct_per_story | 0 | 100 | 10408 | 6368 | 0 | 0 |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | original | 3 | occurrence | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | original | 3 | distinct_global | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | original | 3 | distinct_per_story | 0 | 100 | 10308 | 9235 | 0 | 0 |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | original | 4 | occurrence | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | original | 4 | distinct_global | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | original | 4 | distinct_per_story | 0 | 100 | 10208 | 9915 | 0 | 0 |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | original | 5 | occurrence | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | original | 5 | distinct_global | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | original | 5 | distinct_per_story | 0 | 100 | 10108 | 10015 | 0 | 0 |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | generation | 2 | occurrence | 0.0029399412 | 100 | 9524 | 4008 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | generation | 2 | distinct_global | 0.004491018 | 100 | 9524 | 4008 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | generation | 2 | distinct_per_story | 0.0027591566 | 100 | 9524 | 4008 | 0 | 0 |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | generation | 3 | occurrence | 0.020055178 | 100 | 9424 | 6401 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | generation | 3 | distinct_global | 0.025933448 | 100 | 9424 | 6401 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | generation | 3 | distinct_per_story | 0.023593055 | 100 | 9424 | 6401 | 0 | 0.0090207233 |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | generation | 4 | occurrence | 0.085692836 | 100 | 9324 | 7498 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | generation | 4 | distinct_global | 0.088156842 | 100 | 9324 | 7498 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | generation | 4 | distinct_per_story | 0.087962927 | 100 | 9324 | 7498 | 0 | 0.063858696 |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | generation | 5 | occurrence | 0.21335646 | 100 | 9224 | 7991 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | generation | 5 | distinct_global | 0.21073708 | 100 | 9224 | 7991 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | generation | 5 | distinct_per_story | 0.21449754 | 100 | 9224 | 7991 | 0.02 | 0.18948718 |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | original | 2 | occurrence | 0.00402955 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | original | 2 | distinct_global | 0.0065532844 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | original | 2 | distinct_per_story | 0.0047525622 | 100 | 10423 | 6409 | 0 | 0 |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | original | 3 | occurrence | 0.040782718 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | original | 3 | distinct_global | 0.045213629 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | original | 3 | distinct_per_story | 0.043566233 | 100 | 10323 | 9245 | 0 | 0.018621503 |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | original | 4 | occurrence | 0.14105448 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | original | 4 | distinct_global | 0.14504586 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | original | 4 | distinct_per_story | 0.14631691 | 100 | 10223 | 9921 | 0 | 0.1323508 |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | original | 5 | occurrence | 0.27946261 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | original | 5 | distinct_global | 0.28139002 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | original | 5 | distinct_per_story | 0.28888245 | 100 | 10123 | 10043 | 0.21 | 0.29586701 |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | generation | 2 | occurrence | 0.01734162 | 100 | 9976 | 6318 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | generation | 2 | distinct_global | 0.027382083 | 100 | 9976 | 6318 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | generation | 2 | distinct_per_story | 0.017968744 | 100 | 9976 | 6318 | 0 | 0.010836457 |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | generation | 3 | occurrence | 0.11148238 | 100 | 9876 | 8893 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | generation | 3 | distinct_global | 0.12369279 | 100 | 9876 | 8893 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | generation | 3 | distinct_per_story | 0.11057857 | 100 | 9876 | 8893 | 0 | 0.10362973 |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | generation | 4 | occurrence | 0.31679624 | 100 | 9776 | 9519 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | generation | 4 | distinct_global | 0.32503414 | 100 | 9776 | 9519 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | generation | 4 | distinct_per_story | 0.31391074 | 100 | 9776 | 9519 | 0.06 | 0.30186158 |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | generation | 5 | occurrence | 0.53999587 | 100 | 9676 | 9595 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | generation | 5 | distinct_global | 0.54434601 | 100 | 9676 | 9595 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | generation | 5 | distinct_per_story | 0.5358486 | 100 | 9676 | 9595 | 0.56 | 0.53585859 |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | original | 2 | occurrence | 0.00402955 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | original | 2 | distinct_global | 0.0065532844 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | original | 2 | distinct_per_story | 0.0047525622 | 100 | 10423 | 6409 | 0 | 0 |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | original | 3 | occurrence | 0.040782718 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | original | 3 | distinct_global | 0.045213629 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | original | 3 | distinct_per_story | 0.043566233 | 100 | 10323 | 9245 | 0 | 0.018621503 |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | original | 4 | occurrence | 0.14105448 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | original | 4 | distinct_global | 0.14504586 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | original | 4 | distinct_per_story | 0.14631691 | 100 | 10223 | 9921 | 0 | 0.1323508 |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | original | 5 | occurrence | 0.27946261 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | original | 5 | distinct_global | 0.28139002 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | original | 5 | distinct_per_story | 0.28888245 | 100 | 10123 | 10043 | 0.21 | 0.29586701 |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | generation | 2 | occurrence | 0.0019931997 | 100 | 8529 | 3789 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | generation | 2 | distinct_global | 0.0042227501 | 100 | 8529 | 3789 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | generation | 2 | distinct_per_story | 0.0025652238 | 100 | 8529 | 3789 | 0 | 0 |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | generation | 3 | occurrence | 0.019100724 | 100 | 8429 | 5937 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | generation | 3 | distinct_global | 0.025265285 | 100 | 8429 | 5937 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | generation | 3 | distinct_per_story | 0.022877949 | 100 | 8429 | 5937 | 0 | 0.011986793 |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | generation | 4 | occurrence | 0.07996158 | 100 | 8329 | 6879 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | generation | 4 | distinct_global | 0.090420119 | 100 | 8329 | 6879 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | generation | 4 | distinct_per_story | 0.090064462 | 100 | 8329 | 6879 | 0 | 0.068965517 |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | generation | 5 | occurrence | 0.18896585 | 100 | 8229 | 7289 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | generation | 5 | distinct_global | 0.20181095 | 100 | 8229 | 7289 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | generation | 5 | distinct_per_story | 0.20362891 | 100 | 8229 | 7289 | 0.01 | 0.18767265 |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | original | 2 | occurrence | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | original | 2 | distinct_global | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | original | 2 | distinct_per_story | 0 | 100 | 10408 | 6368 | 0 | 0 |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | original | 3 | occurrence | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | original | 3 | distinct_global | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | original | 3 | distinct_per_story | 0 | 100 | 10308 | 9235 | 0 | 0 |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | original | 4 | occurrence | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | original | 4 | distinct_global | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | original | 4 | distinct_per_story | 0 | 100 | 10208 | 9915 | 0 | 0 |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | original | 5 | occurrence | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | original | 5 | distinct_global | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | original | 5 | distinct_per_story | 0 | 100 | 10108 | 10015 | 0 | 0 |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | generation | 2 | occurrence | 0.019386927 | 100 | 9852 | 6261 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | generation | 2 | distinct_global | 0.03034659 | 100 | 9852 | 6261 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | generation | 2 | distinct_per_story | 0.020776644 | 100 | 9852 | 6261 | 0 | 0.017030399 |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | generation | 3 | occurrence | 0.10920837 | 100 | 9752 | 8869 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | generation | 3 | distinct_global | 0.12008118 | 100 | 9752 | 8869 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | generation | 3 | distinct_per_story | 0.11251934 | 100 | 9752 | 8869 | 0 | 0.11267606 |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | generation | 4 | occurrence | 0.30905512 | 100 | 9652 | 9433 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | generation | 4 | distinct_global | 0.31601823 | 100 | 9652 | 9433 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | generation | 4 | distinct_per_story | 0.31048524 | 100 | 9652 | 9433 | 0.03 | 0.29608455 |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | generation | 5 | occurrence | 0.53266332 | 100 | 9552 | 9486 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | generation | 5 | distinct_global | 0.53615855 | 100 | 9552 | 9486 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | generation | 5 | distinct_per_story | 0.53629464 | 100 | 9552 | 9486 | 0.58 | 0.53162393 |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | original | 2 | occurrence | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | original | 2 | distinct_global | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | original | 2 | distinct_per_story | 0 | 100 | 10408 | 6368 | 0 | 0 |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | original | 3 | occurrence | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | original | 3 | distinct_global | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | original | 3 | distinct_per_story | 0 | 100 | 10308 | 9235 | 0 | 0 |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | original | 4 | occurrence | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | original | 4 | distinct_global | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | original | 4 | distinct_per_story | 0 | 100 | 10208 | 9915 | 0 | 0 |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | original | 5 | occurrence | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | original | 5 | distinct_global | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | original | 5 | distinct_per_story | 0 | 100 | 10108 | 10015 | 0 | 0 |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | generation | 2 | occurrence | 0.0017241379 | 100 | 8700 | 3639 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | generation | 2 | distinct_global | 0.0038472108 | 100 | 8700 | 3639 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | generation | 2 | distinct_per_story | 0.0020539212 | 100 | 8700 | 3639 | 0 | 0 |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | generation | 3 | occurrence | 0.014302326 | 100 | 8600 | 5650 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | generation | 3 | distinct_global | 0.020707965 | 100 | 8600 | 5650 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | generation | 3 | distinct_per_story | 0.017691727 | 100 | 8600 | 5650 | 0 | 0 |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | generation | 4 | occurrence | 0.070470588 | 100 | 8500 | 6576 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | generation | 4 | distinct_global | 0.082268856 | 100 | 8500 | 6576 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | generation | 4 | distinct_per_story | 0.074559498 | 100 | 8500 | 6576 | 0 | 0.0625 |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | generation | 5 | occurrence | 0.19297619 | 100 | 8400 | 7009 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | generation | 5 | distinct_global | 0.19717506 | 100 | 8400 | 7009 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | generation | 5 | distinct_per_story | 0.1842055 | 100 | 8400 | 7009 | 0.01 | 0.165723 |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | original | 2 | occurrence | 0.00402955 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | original | 2 | distinct_global | 0.0065532844 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | original | 2 | distinct_per_story | 0.0047525622 | 100 | 10423 | 6409 | 0 | 0 |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | original | 3 | occurrence | 0.040782718 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | original | 3 | distinct_global | 0.045213629 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | original | 3 | distinct_per_story | 0.043566233 | 100 | 10323 | 9245 | 0 | 0.018621503 |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | original | 4 | occurrence | 0.14105448 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | original | 4 | distinct_global | 0.14504586 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | original | 4 | distinct_per_story | 0.14631691 | 100 | 10223 | 9921 | 0 | 0.1323508 |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | original | 5 | occurrence | 0.27946261 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | original | 5 | distinct_global | 0.28139002 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | original | 5 | distinct_per_story | 0.28888245 | 100 | 10123 | 10043 | 0.21 | 0.29586701 |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | generation | 2 | occurrence | 0.016543921 | 100 | 9369 | 5798 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | generation | 2 | distinct_global | 0.026560883 | 100 | 9369 | 5798 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | generation | 2 | distinct_per_story | 0.018230915 | 100 | 9369 | 5798 | 0 | 0.010309278 |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | generation | 3 | occurrence | 0.095371669 | 100 | 9269 | 8287 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | generation | 3 | distinct_global | 0.10631109 | 100 | 9269 | 8287 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | generation | 3 | distinct_per_story | 0.098366915 | 100 | 9269 | 8287 | 0 | 0.084936448 |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | generation | 4 | occurrence | 0.27712946 | 100 | 9169 | 8893 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | generation | 4 | distinct_global | 0.28449342 | 100 | 9169 | 8893 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | generation | 4 | distinct_per_story | 0.27963617 | 100 | 9169 | 8893 | 0.06 | 0.27077224 |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | generation | 5 | occurrence | 0.50413497 | 100 | 9069 | 8974 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | generation | 5 | distinct_global | 0.50802318 | 100 | 9069 | 8974 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | generation | 5 | distinct_per_story | 0.5045152 | 100 | 9069 | 8974 | 0.48 | 0.5 |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | original | 2 | occurrence | 0.00402955 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | original | 2 | distinct_global | 0.0065532844 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | original | 2 | distinct_per_story | 0.0047525622 | 100 | 10423 | 6409 | 0 | 0 |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | original | 3 | occurrence | 0.040782718 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | original | 3 | distinct_global | 0.045213629 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | original | 3 | distinct_per_story | 0.043566233 | 100 | 10323 | 9245 | 0 | 0.018621503 |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | original | 4 | occurrence | 0.14105448 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | original | 4 | distinct_global | 0.14504586 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | original | 4 | distinct_per_story | 0.14631691 | 100 | 10223 | 9921 | 0 | 0.1323508 |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | original | 5 | occurrence | 0.27946261 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | original | 5 | distinct_global | 0.28139002 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | original | 5 | distinct_per_story | 0.28888245 | 100 | 10123 | 10043 | 0.21 | 0.29586701 |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | generation | 2 | occurrence | 0.001634343 | 100 | 9178 | 3948 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | generation | 2 | distinct_global | 0.0030395137 | 100 | 9178 | 3948 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | generation | 2 | distinct_per_story | 0.0017212778 | 100 | 9178 | 3948 | 0 | 0 |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | generation | 3 | occurrence | 0.019497687 | 100 | 9078 | 6197 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | generation | 3 | distinct_global | 0.025334839 | 100 | 9078 | 6197 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | generation | 3 | distinct_per_story | 0.023844438 | 100 | 9078 | 6197 | 0 | 0.011111111 |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | generation | 4 | occurrence | 0.097014925 | 100 | 8978 | 7207 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | generation | 4 | distinct_global | 0.097960316 | 100 | 8978 | 7207 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | generation | 4 | distinct_per_story | 0.099634466 | 100 | 8978 | 7207 | 0 | 0.08222072 |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | generation | 5 | occurrence | 0.22583915 | 100 | 8878 | 7638 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | generation | 5 | distinct_global | 0.22676093 | 100 | 8878 | 7638 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | generation | 5 | distinct_per_story | 0.22593556 | 100 | 8878 | 7638 | 0.02 | 0.22176685 |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | original | 2 | occurrence | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | original | 2 | distinct_global | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | original | 2 | distinct_per_story | 0 | 100 | 10408 | 6368 | 0 | 0 |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | original | 3 | occurrence | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | original | 3 | distinct_global | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | original | 3 | distinct_per_story | 0 | 100 | 10308 | 9235 | 0 | 0 |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | original | 4 | occurrence | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | original | 4 | distinct_global | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | original | 4 | distinct_per_story | 0 | 100 | 10208 | 9915 | 0 | 0 |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | original | 5 | occurrence | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | original | 5 | distinct_global | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | original | 5 | distinct_per_story | 0 | 100 | 10108 | 10015 | 0 | 0 |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | generation | 2 | occurrence | 0.016292869 | 100 | 9943 | 6408 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | generation | 2 | distinct_global | 0.025280899 | 100 | 9943 | 6408 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | generation | 2 | distinct_per_story | 0.018397598 | 100 | 9943 | 6408 | 0 | 0.012698541 |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | generation | 3 | occurrence | 0.10535406 | 100 | 9843 | 9044 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | generation | 3 | distinct_global | 0.11444051 | 100 | 9843 | 9044 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | generation | 3 | distinct_per_story | 0.1100189 | 100 | 9843 | 9044 | 0 | 0.098672566 |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | generation | 4 | occurrence | 0.30709227 | 100 | 9743 | 9579 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | generation | 4 | distinct_global | 0.31193235 | 100 | 9743 | 9579 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | generation | 4 | distinct_per_story | 0.31119817 | 100 | 9743 | 9579 | 0.07 | 0.32350498 |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | generation | 5 | occurrence | 0.54485119 | 100 | 9643 | 9609 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | generation | 5 | distinct_global | 0.54636278 | 100 | 9643 | 9609 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | generation | 5 | distinct_per_story | 0.55298032 | 100 | 9643 | 9609 | 0.67 | 0.56316489 |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | original | 2 | occurrence | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | original | 2 | distinct_global | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | original | 2 | distinct_per_story | 0 | 100 | 10408 | 6368 | 0 | 0 |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | original | 3 | occurrence | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | original | 3 | distinct_global | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | original | 3 | distinct_per_story | 0 | 100 | 10308 | 9235 | 0 | 0 |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | original | 4 | occurrence | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | original | 4 | distinct_global | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | original | 4 | distinct_per_story | 0 | 100 | 10208 | 9915 | 0 | 0 |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | original | 5 | occurrence | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | original | 5 | distinct_global | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | original | 5 | distinct_per_story | 0 | 100 | 10108 | 10015 | 0 | 0 |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | generation | 2 | occurrence | 0.001910017 | 100 | 9424 | 3911 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | generation | 2 | distinct_global | 0.0040910253 | 100 | 9424 | 3911 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | generation | 2 | distinct_per_story | 0.0020615556 | 100 | 9424 | 3911 | 0 | 0 |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | generation | 3 | occurrence | 0.018876019 | 100 | 9324 | 6177 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | generation | 3 | distinct_global | 0.02557876 | 100 | 9324 | 6177 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | generation | 3 | distinct_per_story | 0.02152633 | 100 | 9324 | 6177 | 0 | 0.0083000413 |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | generation | 4 | occurrence | 0.079358196 | 100 | 9224 | 7223 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | generation | 4 | distinct_global | 0.088744289 | 100 | 9224 | 7223 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | generation | 4 | distinct_per_story | 0.081114683 | 100 | 9224 | 7223 | 0 | 0.064172958 |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | generation | 5 | occurrence | 0.19947391 | 100 | 9124 | 7663 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | generation | 5 | distinct_global | 0.20644656 | 100 | 9124 | 7663 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | generation | 5 | distinct_per_story | 0.20111689 | 100 | 9124 | 7663 | 0.03 | 0.18970588 |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | original | 2 | occurrence | 0.00402955 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | original | 2 | distinct_global | 0.0065532844 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | original | 2 | distinct_per_story | 0.0047525622 | 100 | 10423 | 6409 | 0 | 0 |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | original | 3 | occurrence | 0.040782718 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | original | 3 | distinct_global | 0.045213629 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | original | 3 | distinct_per_story | 0.043566233 | 100 | 10323 | 9245 | 0 | 0.018621503 |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | original | 4 | occurrence | 0.14105448 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | original | 4 | distinct_global | 0.14504586 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | original | 4 | distinct_per_story | 0.14631691 | 100 | 10223 | 9921 | 0 | 0.1323508 |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | original | 5 | occurrence | 0.27946261 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | original | 5 | distinct_global | 0.28139002 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | original | 5 | distinct_per_story | 0.28888245 | 100 | 10123 | 10043 | 0.21 | 0.29586701 |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | generation | 2 | occurrence | 0.018026844 | 100 | 10207 | 6335 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | generation | 2 | distinct_global | 0.028729282 | 100 | 10207 | 6335 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | generation | 2 | distinct_per_story | 0.020604964 | 100 | 10207 | 6335 | 0 | 0.014190821 |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | generation | 3 | occurrence | 0.097754032 | 100 | 10107 | 9105 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | generation | 3 | distinct_global | 0.10840198 | 100 | 10107 | 9105 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | generation | 3 | distinct_per_story | 0.10369663 | 100 | 10107 | 9105 | 0.01 | 0.091846298 |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | generation | 4 | occurrence | 0.28619966 | 100 | 10007 | 9747 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | generation | 4 | distinct_global | 0.29342362 | 100 | 10007 | 9747 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | generation | 4 | distinct_per_story | 0.28865904 | 100 | 10007 | 9747 | 0.06 | 0.28393735 |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | generation | 5 | occurrence | 0.51438377 | 100 | 9907 | 9839 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | generation | 5 | distinct_global | 0.51773554 | 100 | 9907 | 9839 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | generation | 5 | distinct_per_story | 0.51806952 | 100 | 9907 | 9839 | 0.5 | 0.50520833 |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | original | 2 | occurrence | 0.00402955 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | original | 2 | distinct_global | 0.0065532844 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | original | 2 | distinct_per_story | 0.0047525622 | 100 | 10423 | 6409 | 0 | 0 |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | original | 3 | occurrence | 0.040782718 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | original | 3 | distinct_global | 0.045213629 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | original | 3 | distinct_per_story | 0.043566233 | 100 | 10323 | 9245 | 0 | 0.018621503 |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | original | 4 | occurrence | 0.14105448 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | original | 4 | distinct_global | 0.14504586 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | original | 4 | distinct_per_story | 0.14631691 | 100 | 10223 | 9921 | 0 | 0.1323508 |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | original | 5 | occurrence | 0.27946261 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | original | 5 | distinct_global | 0.28139002 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | original | 5 | distinct_per_story | 0.28888245 | 100 | 10123 | 10043 | 0.21 | 0.29586701 |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | generation | 2 | occurrence | 0.0013273802 | 100 | 8287 | 3868 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | generation | 2 | distinct_global | 0.0028438469 | 100 | 8287 | 3868 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | generation | 2 | distinct_per_story | 0.0022220108 | 100 | 8287 | 3868 | 0 | 0 |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | generation | 3 | occurrence | 0.020520337 | 100 | 8187 | 5930 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | generation | 3 | distinct_global | 0.027487352 | 100 | 8187 | 5930 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | generation | 3 | distinct_per_story | 0.026006355 | 100 | 8187 | 5930 | 0 | 0.015399195 |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | generation | 4 | occurrence | 0.078150117 | 100 | 8087 | 6848 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | generation | 4 | distinct_global | 0.089807243 | 100 | 8087 | 6848 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | generation | 4 | distinct_per_story | 0.087885325 | 100 | 8087 | 6848 | 0 | 0.078388343 |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | generation | 5 | occurrence | 0.19469137 | 100 | 7987 | 7264 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | generation | 5 | distinct_global | 0.20457048 | 100 | 7987 | 7264 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | generation | 5 | distinct_per_story | 0.20653479 | 100 | 7987 | 7264 | 0.02 | 0.18811117 |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | original | 2 | occurrence | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | original | 2 | distinct_global | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | original | 2 | distinct_per_story | 0 | 100 | 10408 | 6368 | 0 | 0 |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | original | 3 | occurrence | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | original | 3 | distinct_global | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | original | 3 | distinct_per_story | 0 | 100 | 10308 | 9235 | 0 | 0 |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | original | 4 | occurrence | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | original | 4 | distinct_global | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | original | 4 | distinct_per_story | 0 | 100 | 10208 | 9915 | 0 | 0 |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | original | 5 | occurrence | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | original | 5 | distinct_global | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | original | 5 | distinct_per_story | 0 | 100 | 10108 | 10015 | 0 | 0 |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | generation | 2 | occurrence | 0.020364956 | 100 | 9919 | 6415 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | generation | 2 | distinct_global | 0.031488698 | 100 | 9919 | 6415 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | generation | 2 | distinct_per_story | 0.022032036 | 100 | 9919 | 6415 | 0 | 0.016393443 |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | generation | 3 | occurrence | 0.11793462 | 100 | 9819 | 8989 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | generation | 3 | distinct_global | 0.12837913 | 100 | 9819 | 8989 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | generation | 3 | distinct_per_story | 0.1174606 | 100 | 9819 | 8989 | 0 | 0.110011 |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | generation | 4 | occurrence | 0.31855129 | 100 | 9719 | 9519 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | generation | 4 | distinct_global | 0.32492909 | 100 | 9719 | 9519 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | generation | 4 | distinct_per_story | 0.31300902 | 100 | 9719 | 9519 | 0.06 | 0.30580694 |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | generation | 5 | occurrence | 0.54808192 | 100 | 9619 | 9566 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | generation | 5 | distinct_global | 0.55111854 | 100 | 9619 | 9566 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | generation | 5 | distinct_per_story | 0.53979828 | 100 | 9619 | 9566 | 0.62 | 0.56166983 |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | original | 2 | occurrence | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | original | 2 | distinct_global | 0 | 100 | 10408 | 6368 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | original | 2 | distinct_per_story | 0 | 100 | 10408 | 6368 | 0 | 0 |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | original | 3 | occurrence | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | original | 3 | distinct_global | 0 | 100 | 10308 | 9235 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | original | 3 | distinct_per_story | 0 | 100 | 10308 | 9235 | 0 | 0 |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | original | 4 | occurrence | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | original | 4 | distinct_global | 0 | 100 | 10208 | 9915 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | original | 4 | distinct_per_story | 0 | 100 | 10208 | 9915 | 0 | 0 |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | original | 5 | occurrence | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | original | 5 | distinct_global | 0 | 100 | 10108 | 10015 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | original | 5 | distinct_per_story | 0 | 100 | 10108 | 10015 | 0 | 0 |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | generation | 2 | occurrence | 0.0029673591 | 100 | 9099 | 3881 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | generation | 2 | distinct_global | 0.0059263077 | 100 | 9099 | 3881 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | generation | 2 | distinct_per_story | 0.0031048694 | 100 | 9099 | 3881 | 0 | 0 |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | generation | 3 | occurrence | 0.019113235 | 100 | 8999 | 6205 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | generation | 3 | distinct_global | 0.025302176 | 100 | 8999 | 6205 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | generation | 3 | distinct_per_story | 0.022023444 | 100 | 8999 | 6205 | 0 | 0.0088189588 |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | generation | 4 | occurrence | 0.075851219 | 100 | 8899 | 7216 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | generation | 4 | distinct_global | 0.083425721 | 100 | 8899 | 7216 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | generation | 4 | distinct_per_story | 0.078125521 | 100 | 8899 | 7216 | 0 | 0.059553717 |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | generation | 5 | occurrence | 0.19547676 | 100 | 8799 | 7650 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | generation | 5 | distinct_global | 0.19856209 | 100 | 8799 | 7650 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | generation | 5 | distinct_per_story | 0.19112885 | 100 | 8799 | 7650 | 0.02 | 0.15815529 |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | original | 2 | occurrence | 0.00402955 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | original | 2 | distinct_global | 0.0065532844 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | original | 2 | distinct_per_story | 0.0047525622 | 100 | 10423 | 6409 | 0 | 0 |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | original | 3 | occurrence | 0.040782718 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | original | 3 | distinct_global | 0.045213629 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | original | 3 | distinct_per_story | 0.043566233 | 100 | 10323 | 9245 | 0 | 0.018621503 |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | original | 4 | occurrence | 0.14105448 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | original | 4 | distinct_global | 0.14504586 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | original | 4 | distinct_per_story | 0.14631691 | 100 | 10223 | 9921 | 0 | 0.1323508 |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | original | 5 | occurrence | 0.27946261 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | original | 5 | distinct_global | 0.28139002 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | original | 5 | distinct_per_story | 0.28888245 | 100 | 10123 | 10043 | 0.21 | 0.29586701 |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | generation | 2 | occurrence | 0.022198619 | 100 | 9415 | 6014 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | generation | 2 | distinct_global | 0.034585966 | 100 | 9415 | 6014 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | generation | 2 | distinct_per_story | 0.023382117 | 100 | 9415 | 6014 | 0 | 0.013606072 |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | generation | 3 | occurrence | 0.11497585 | 100 | 9315 | 8446 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | generation | 3 | distinct_global | 0.12668719 | 100 | 9315 | 8446 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | generation | 3 | distinct_per_story | 0.11518858 | 100 | 9315 | 8446 | 0 | 0.099586777 |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | generation | 4 | occurrence | 0.31470429 | 100 | 9215 | 8967 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | generation | 4 | distinct_global | 0.32296197 | 100 | 9215 | 8967 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | generation | 4 | distinct_per_story | 0.3100686 | 100 | 9215 | 8967 | 0.08 | 0.29597612 |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | generation | 5 | occurrence | 0.54602304 | 100 | 9115 | 9042 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | generation | 5 | distinct_global | 0.55021013 | 100 | 9115 | 9042 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | generation | 5 | distinct_per_story | 0.53646819 | 100 | 9115 | 9042 | 0.58 | 0.53627622 |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | original | 2 | occurrence | 0.00402955 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | original | 2 | distinct_global | 0.0065532844 | 100 | 10423 | 6409 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | original | 2 | distinct_per_story | 0.0047525622 | 100 | 10423 | 6409 | 0 | 0 |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | original | 3 | occurrence | 0.040782718 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | original | 3 | distinct_global | 0.045213629 | 100 | 10323 | 9245 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | original | 3 | distinct_per_story | 0.043566233 | 100 | 10323 | 9245 | 0 | 0.018621503 |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | original | 4 | occurrence | 0.14105448 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | original | 4 | distinct_global | 0.14504586 | 100 | 10223 | 9921 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | original | 4 | distinct_per_story | 0.14631691 | 100 | 10223 | 9921 | 0 | 0.1323508 |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | original | 5 | occurrence | 0.27946261 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | original | 5 | distinct_global | 0.28139002 | 100 | 10123 | 10043 | undefined | undefined |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | original | 5 | distinct_per_story | 0.28888245 | 100 | 10123 | 10043 | 0.21 | 0.29586701 |

| model | configuration | track | decoding | role | k | estimator | condition | seed | family |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | generation | 2 | occurrence | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | generation | 2 | distinct_global | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | generation | 2 | distinct_per_story | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | generation | 3 | occurrence | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | generation | 3 | distinct_global | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | generation | 3 | distinct_per_story | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | generation | 4 | occurrence | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | generation | 4 | distinct_global | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | generation | 4 | distinct_per_story | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | generation | 5 | occurrence | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | generation | 5 | distinct_global | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | generation | 5 | distinct_per_story | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | original | 2 | occurrence | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | original | 2 | distinct_global | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | original | 2 | distinct_per_story | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | original | 3 | occurrence | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | original | 3 | distinct_global | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | original | 3 | distinct_per_story | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | original | 4 | occurrence | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | original | 4 | distinct_global | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | original | 4 | distinct_per_story | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | original | 5 | occurrence | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | original | 5 | distinct_global | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | greedy | original | 5 | distinct_per_story | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | generation | 2 | occurrence | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | generation | 2 | distinct_global | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | generation | 2 | distinct_per_story | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | generation | 3 | occurrence | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | generation | 3 | distinct_global | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | generation | 3 | distinct_per_story | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | generation | 4 | occurrence | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | generation | 4 | distinct_global | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | generation | 4 | distinct_per_story | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | generation | 5 | occurrence | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | generation | 5 | distinct_global | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | generation | 5 | distinct_per_story | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | original | 2 | occurrence | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | original | 2 | distinct_global | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | original | 2 | distinct_per_story | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | original | 3 | occurrence | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | original | 3 | distinct_global | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | original | 3 | distinct_per_story | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | original | 4 | occurrence | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | original | 4 | distinct_global | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | original | 4 | distinct_per_story | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | original | 5 | occurrence | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | original | 5 | distinct_global | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | train_original_v1 | temp1 | original | 5 | distinct_per_story | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | greedy | generation | 2 | occurrence | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | greedy | generation | 2 | distinct_global | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | greedy | generation | 2 | distinct_per_story | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | greedy | generation | 3 | occurrence | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | greedy | generation | 3 | distinct_global | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | greedy | generation | 3 | distinct_per_story | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | greedy | generation | 4 | occurrence | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | greedy | generation | 4 | distinct_global | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | greedy | generation | 4 | distinct_per_story | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | greedy | generation | 5 | occurrence | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | greedy | generation | 5 | distinct_global | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | greedy | generation | 5 | distinct_per_story | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | greedy | original | 2 | occurrence | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | greedy | original | 2 | distinct_global | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | greedy | original | 2 | distinct_per_story | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | greedy | original | 3 | occurrence | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | greedy | original | 3 | distinct_global | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | greedy | original | 3 | distinct_per_story | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | greedy | original | 4 | occurrence | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | greedy | original | 4 | distinct_global | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | greedy | original | 4 | distinct_per_story | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | greedy | original | 5 | occurrence | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | greedy | original | 5 | distinct_global | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | greedy | original | 5 | distinct_per_story | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | generation | 2 | occurrence | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | generation | 2 | distinct_global | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | generation | 2 | distinct_per_story | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | generation | 3 | occurrence | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | generation | 3 | distinct_global | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | generation | 3 | distinct_per_story | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | generation | 4 | occurrence | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | generation | 4 | distinct_global | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | generation | 4 | distinct_per_story | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | generation | 5 | occurrence | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | generation | 5 | distinct_global | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | generation | 5 | distinct_per_story | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | original | 2 | occurrence | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | original | 2 | distinct_global | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | original | 2 | distinct_per_story | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | original | 3 | occurrence | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | original | 3 | distinct_global | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | original | 3 | distinct_per_story | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | original | 4 | occurrence | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | original | 4 | distinct_global | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | original | 4 | distinct_per_story | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | original | 5 | occurrence | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | original | 5 | distinct_global | ref | 661 | ours |
| exp-20261109-ref-s661 | 8x256 | val | temp1 | original | 5 | distinct_per_story | ref | 661 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | generation | 2 | occurrence | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | generation | 2 | distinct_global | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | generation | 2 | distinct_per_story | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | generation | 3 | occurrence | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | generation | 3 | distinct_global | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | generation | 3 | distinct_per_story | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | generation | 4 | occurrence | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | generation | 4 | distinct_global | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | generation | 4 | distinct_per_story | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | generation | 5 | occurrence | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | generation | 5 | distinct_global | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | generation | 5 | distinct_per_story | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | original | 2 | occurrence | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | original | 2 | distinct_global | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | original | 2 | distinct_per_story | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | original | 3 | occurrence | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | original | 3 | distinct_global | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | original | 3 | distinct_per_story | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | original | 4 | occurrence | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | original | 4 | distinct_global | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | original | 4 | distinct_per_story | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | original | 5 | occurrence | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | original | 5 | distinct_global | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | greedy | original | 5 | distinct_per_story | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | generation | 2 | occurrence | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | generation | 2 | distinct_global | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | generation | 2 | distinct_per_story | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | generation | 3 | occurrence | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | generation | 3 | distinct_global | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | generation | 3 | distinct_per_story | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | generation | 4 | occurrence | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | generation | 4 | distinct_global | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | generation | 4 | distinct_per_story | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | generation | 5 | occurrence | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | generation | 5 | distinct_global | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | generation | 5 | distinct_per_story | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | original | 2 | occurrence | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | original | 2 | distinct_global | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | original | 2 | distinct_per_story | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | original | 3 | occurrence | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | original | 3 | distinct_global | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | original | 3 | distinct_per_story | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | original | 4 | occurrence | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | original | 4 | distinct_global | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | original | 4 | distinct_per_story | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | original | 5 | occurrence | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | original | 5 | distinct_global | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | train_original_v1 | temp1 | original | 5 | distinct_per_story | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | greedy | generation | 2 | occurrence | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | greedy | generation | 2 | distinct_global | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | greedy | generation | 2 | distinct_per_story | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | greedy | generation | 3 | occurrence | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | greedy | generation | 3 | distinct_global | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | greedy | generation | 3 | distinct_per_story | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | greedy | generation | 4 | occurrence | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | greedy | generation | 4 | distinct_global | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | greedy | generation | 4 | distinct_per_story | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | greedy | generation | 5 | occurrence | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | greedy | generation | 5 | distinct_global | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | greedy | generation | 5 | distinct_per_story | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | greedy | original | 2 | occurrence | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | greedy | original | 2 | distinct_global | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | greedy | original | 2 | distinct_per_story | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | greedy | original | 3 | occurrence | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | greedy | original | 3 | distinct_global | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | greedy | original | 3 | distinct_per_story | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | greedy | original | 4 | occurrence | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | greedy | original | 4 | distinct_global | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | greedy | original | 4 | distinct_per_story | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | greedy | original | 5 | occurrence | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | greedy | original | 5 | distinct_global | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | greedy | original | 5 | distinct_per_story | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | generation | 2 | occurrence | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | generation | 2 | distinct_global | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | generation | 2 | distinct_per_story | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | generation | 3 | occurrence | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | generation | 3 | distinct_global | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | generation | 3 | distinct_per_story | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | generation | 4 | occurrence | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | generation | 4 | distinct_global | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | generation | 4 | distinct_per_story | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | generation | 5 | occurrence | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | generation | 5 | distinct_global | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | generation | 5 | distinct_per_story | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | original | 2 | occurrence | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | original | 2 | distinct_global | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | original | 2 | distinct_per_story | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | original | 3 | occurrence | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | original | 3 | distinct_global | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | original | 3 | distinct_per_story | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | original | 4 | occurrence | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | original | 4 | distinct_global | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | original | 4 | distinct_per_story | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | original | 5 | occurrence | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | original | 5 | distinct_global | ref | 662 | ours |
| exp-20261109-ref-s662 | 8x256 | val | temp1 | original | 5 | distinct_per_story | ref | 662 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | generation | 2 | occurrence | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | generation | 2 | distinct_global | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | generation | 2 | distinct_per_story | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | generation | 3 | occurrence | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | generation | 3 | distinct_global | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | generation | 3 | distinct_per_story | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | generation | 4 | occurrence | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | generation | 4 | distinct_global | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | generation | 4 | distinct_per_story | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | generation | 5 | occurrence | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | generation | 5 | distinct_global | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | generation | 5 | distinct_per_story | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | original | 2 | occurrence | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | original | 2 | distinct_global | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | original | 2 | distinct_per_story | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | original | 3 | occurrence | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | original | 3 | distinct_global | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | original | 3 | distinct_per_story | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | original | 4 | occurrence | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | original | 4 | distinct_global | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | original | 4 | distinct_per_story | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | original | 5 | occurrence | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | original | 5 | distinct_global | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | greedy | original | 5 | distinct_per_story | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | generation | 2 | occurrence | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | generation | 2 | distinct_global | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | generation | 2 | distinct_per_story | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | generation | 3 | occurrence | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | generation | 3 | distinct_global | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | generation | 3 | distinct_per_story | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | generation | 4 | occurrence | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | generation | 4 | distinct_global | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | generation | 4 | distinct_per_story | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | generation | 5 | occurrence | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | generation | 5 | distinct_global | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | generation | 5 | distinct_per_story | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | original | 2 | occurrence | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | original | 2 | distinct_global | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | original | 2 | distinct_per_story | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | original | 3 | occurrence | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | original | 3 | distinct_global | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | original | 3 | distinct_per_story | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | original | 4 | occurrence | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | original | 4 | distinct_global | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | original | 4 | distinct_per_story | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | original | 5 | occurrence | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | original | 5 | distinct_global | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | train_original_v1 | temp1 | original | 5 | distinct_per_story | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | greedy | generation | 2 | occurrence | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | greedy | generation | 2 | distinct_global | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | greedy | generation | 2 | distinct_per_story | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | greedy | generation | 3 | occurrence | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | greedy | generation | 3 | distinct_global | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | greedy | generation | 3 | distinct_per_story | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | greedy | generation | 4 | occurrence | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | greedy | generation | 4 | distinct_global | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | greedy | generation | 4 | distinct_per_story | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | greedy | generation | 5 | occurrence | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | greedy | generation | 5 | distinct_global | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | greedy | generation | 5 | distinct_per_story | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | greedy | original | 2 | occurrence | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | greedy | original | 2 | distinct_global | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | greedy | original | 2 | distinct_per_story | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | greedy | original | 3 | occurrence | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | greedy | original | 3 | distinct_global | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | greedy | original | 3 | distinct_per_story | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | greedy | original | 4 | occurrence | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | greedy | original | 4 | distinct_global | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | greedy | original | 4 | distinct_per_story | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | greedy | original | 5 | occurrence | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | greedy | original | 5 | distinct_global | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | greedy | original | 5 | distinct_per_story | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | generation | 2 | occurrence | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | generation | 2 | distinct_global | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | generation | 2 | distinct_per_story | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | generation | 3 | occurrence | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | generation | 3 | distinct_global | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | generation | 3 | distinct_per_story | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | generation | 4 | occurrence | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | generation | 4 | distinct_global | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | generation | 4 | distinct_per_story | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | generation | 5 | occurrence | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | generation | 5 | distinct_global | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | generation | 5 | distinct_per_story | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | original | 2 | occurrence | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | original | 2 | distinct_global | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | original | 2 | distinct_per_story | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | original | 3 | occurrence | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | original | 3 | distinct_global | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | original | 3 | distinct_per_story | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | original | 4 | occurrence | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | original | 4 | distinct_global | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | original | 4 | distinct_per_story | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | original | 5 | occurrence | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | original | 5 | distinct_global | ref | 663 | ours |
| exp-20261109-ref-s663 | 8x256 | val | temp1 | original | 5 | distinct_per_story | ref | 663 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | generation | 2 | occurrence | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | generation | 2 | distinct_global | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | generation | 2 | distinct_per_story | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | generation | 3 | occurrence | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | generation | 3 | distinct_global | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | generation | 3 | distinct_per_story | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | generation | 4 | occurrence | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | generation | 4 | distinct_global | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | generation | 4 | distinct_per_story | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | generation | 5 | occurrence | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | generation | 5 | distinct_global | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | generation | 5 | distinct_per_story | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | original | 2 | occurrence | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | original | 2 | distinct_global | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | original | 2 | distinct_per_story | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | original | 3 | occurrence | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | original | 3 | distinct_global | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | original | 3 | distinct_per_story | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | original | 4 | occurrence | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | original | 4 | distinct_global | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | original | 4 | distinct_per_story | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | original | 5 | occurrence | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | original | 5 | distinct_global | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | greedy | original | 5 | distinct_per_story | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | generation | 2 | occurrence | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | generation | 2 | distinct_global | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | generation | 2 | distinct_per_story | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | generation | 3 | occurrence | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | generation | 3 | distinct_global | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | generation | 3 | distinct_per_story | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | generation | 4 | occurrence | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | generation | 4 | distinct_global | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | generation | 4 | distinct_per_story | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | generation | 5 | occurrence | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | generation | 5 | distinct_global | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | generation | 5 | distinct_per_story | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | original | 2 | occurrence | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | original | 2 | distinct_global | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | original | 2 | distinct_per_story | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | original | 3 | occurrence | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | original | 3 | distinct_global | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | original | 3 | distinct_per_story | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | original | 4 | occurrence | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | original | 4 | distinct_global | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | original | 4 | distinct_per_story | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | original | 5 | occurrence | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | original | 5 | distinct_global | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | train_original_v1 | temp1 | original | 5 | distinct_per_story | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | greedy | generation | 2 | occurrence | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | greedy | generation | 2 | distinct_global | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | greedy | generation | 2 | distinct_per_story | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | greedy | generation | 3 | occurrence | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | greedy | generation | 3 | distinct_global | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | greedy | generation | 3 | distinct_per_story | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | greedy | generation | 4 | occurrence | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | greedy | generation | 4 | distinct_global | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | greedy | generation | 4 | distinct_per_story | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | greedy | generation | 5 | occurrence | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | greedy | generation | 5 | distinct_global | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | greedy | generation | 5 | distinct_per_story | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | greedy | original | 2 | occurrence | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | greedy | original | 2 | distinct_global | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | greedy | original | 2 | distinct_per_story | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | greedy | original | 3 | occurrence | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | greedy | original | 3 | distinct_global | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | greedy | original | 3 | distinct_per_story | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | greedy | original | 4 | occurrence | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | greedy | original | 4 | distinct_global | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | greedy | original | 4 | distinct_per_story | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | greedy | original | 5 | occurrence | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | greedy | original | 5 | distinct_global | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | greedy | original | 5 | distinct_per_story | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | generation | 2 | occurrence | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | generation | 2 | distinct_global | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | generation | 2 | distinct_per_story | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | generation | 3 | occurrence | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | generation | 3 | distinct_global | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | generation | 3 | distinct_per_story | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | generation | 4 | occurrence | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | generation | 4 | distinct_global | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | generation | 4 | distinct_per_story | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | generation | 5 | occurrence | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | generation | 5 | distinct_global | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | generation | 5 | distinct_per_story | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | original | 2 | occurrence | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | original | 2 | distinct_global | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | original | 2 | distinct_per_story | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | original | 3 | occurrence | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | original | 3 | distinct_global | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | original | 3 | distinct_per_story | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | original | 4 | occurrence | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | original | 4 | distinct_global | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | original | 4 | distinct_per_story | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | original | 5 | occurrence | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | original | 5 | distinct_global | ref | 664 | ours |
| exp-20261109-ref-s664 | 8x256 | val | temp1 | original | 5 | distinct_per_story | ref | 664 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | generation | 2 | occurrence | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | generation | 2 | distinct_global | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | generation | 2 | distinct_per_story | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | generation | 3 | occurrence | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | generation | 3 | distinct_global | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | generation | 3 | distinct_per_story | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | generation | 4 | occurrence | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | generation | 4 | distinct_global | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | generation | 4 | distinct_per_story | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | generation | 5 | occurrence | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | generation | 5 | distinct_global | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | generation | 5 | distinct_per_story | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | original | 2 | occurrence | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | original | 2 | distinct_global | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | original | 2 | distinct_per_story | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | original | 3 | occurrence | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | original | 3 | distinct_global | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | original | 3 | distinct_per_story | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | original | 4 | occurrence | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | original | 4 | distinct_global | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | original | 4 | distinct_per_story | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | original | 5 | occurrence | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | original | 5 | distinct_global | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | greedy | original | 5 | distinct_per_story | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | generation | 2 | occurrence | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | generation | 2 | distinct_global | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | generation | 2 | distinct_per_story | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | generation | 3 | occurrence | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | generation | 3 | distinct_global | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | generation | 3 | distinct_per_story | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | generation | 4 | occurrence | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | generation | 4 | distinct_global | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | generation | 4 | distinct_per_story | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | generation | 5 | occurrence | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | generation | 5 | distinct_global | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | generation | 5 | distinct_per_story | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | original | 2 | occurrence | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | original | 2 | distinct_global | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | original | 2 | distinct_per_story | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | original | 3 | occurrence | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | original | 3 | distinct_global | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | original | 3 | distinct_per_story | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | original | 4 | occurrence | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | original | 4 | distinct_global | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | original | 4 | distinct_per_story | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | original | 5 | occurrence | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | original | 5 | distinct_global | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | train_original_v1 | temp1 | original | 5 | distinct_per_story | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | greedy | generation | 2 | occurrence | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | greedy | generation | 2 | distinct_global | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | greedy | generation | 2 | distinct_per_story | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | greedy | generation | 3 | occurrence | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | greedy | generation | 3 | distinct_global | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | greedy | generation | 3 | distinct_per_story | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | greedy | generation | 4 | occurrence | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | greedy | generation | 4 | distinct_global | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | greedy | generation | 4 | distinct_per_story | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | greedy | generation | 5 | occurrence | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | greedy | generation | 5 | distinct_global | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | greedy | generation | 5 | distinct_per_story | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | greedy | original | 2 | occurrence | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | greedy | original | 2 | distinct_global | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | greedy | original | 2 | distinct_per_story | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | greedy | original | 3 | occurrence | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | greedy | original | 3 | distinct_global | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | greedy | original | 3 | distinct_per_story | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | greedy | original | 4 | occurrence | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | greedy | original | 4 | distinct_global | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | greedy | original | 4 | distinct_per_story | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | greedy | original | 5 | occurrence | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | greedy | original | 5 | distinct_global | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | greedy | original | 5 | distinct_per_story | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | generation | 2 | occurrence | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | generation | 2 | distinct_global | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | generation | 2 | distinct_per_story | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | generation | 3 | occurrence | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | generation | 3 | distinct_global | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | generation | 3 | distinct_per_story | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | generation | 4 | occurrence | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | generation | 4 | distinct_global | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | generation | 4 | distinct_per_story | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | generation | 5 | occurrence | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | generation | 5 | distinct_global | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | generation | 5 | distinct_per_story | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | original | 2 | occurrence | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | original | 2 | distinct_global | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | original | 2 | distinct_per_story | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | original | 3 | occurrence | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | original | 3 | distinct_global | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | original | 3 | distinct_per_story | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | original | 4 | occurrence | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | original | 4 | distinct_global | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | original | 4 | distinct_per_story | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | original | 5 | occurrence | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | original | 5 | distinct_global | ref | 665 | ours |
| exp-20261109-ref-s665 | 8x256 | val | temp1 | original | 5 | distinct_per_story | ref | 665 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | generation | 2 | occurrence | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | generation | 2 | distinct_global | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | generation | 2 | distinct_per_story | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | generation | 3 | occurrence | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | generation | 3 | distinct_global | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | generation | 3 | distinct_per_story | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | generation | 4 | occurrence | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | generation | 4 | distinct_global | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | generation | 4 | distinct_per_story | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | generation | 5 | occurrence | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | generation | 5 | distinct_global | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | generation | 5 | distinct_per_story | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | original | 2 | occurrence | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | original | 2 | distinct_global | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | original | 2 | distinct_per_story | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | original | 3 | occurrence | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | original | 3 | distinct_global | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | original | 3 | distinct_per_story | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | original | 4 | occurrence | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | original | 4 | distinct_global | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | original | 4 | distinct_per_story | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | original | 5 | occurrence | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | original | 5 | distinct_global | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | greedy | original | 5 | distinct_per_story | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | generation | 2 | occurrence | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | generation | 2 | distinct_global | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | generation | 2 | distinct_per_story | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | generation | 3 | occurrence | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | generation | 3 | distinct_global | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | generation | 3 | distinct_per_story | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | generation | 4 | occurrence | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | generation | 4 | distinct_global | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | generation | 4 | distinct_per_story | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | generation | 5 | occurrence | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | generation | 5 | distinct_global | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | generation | 5 | distinct_per_story | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | original | 2 | occurrence | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | original | 2 | distinct_global | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | original | 2 | distinct_per_story | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | original | 3 | occurrence | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | original | 3 | distinct_global | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | original | 3 | distinct_per_story | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | original | 4 | occurrence | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | original | 4 | distinct_global | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | original | 4 | distinct_per_story | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | original | 5 | occurrence | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | original | 5 | distinct_global | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | train_original_v1 | temp1 | original | 5 | distinct_per_story | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | generation | 2 | occurrence | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | generation | 2 | distinct_global | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | generation | 2 | distinct_per_story | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | generation | 3 | occurrence | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | generation | 3 | distinct_global | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | generation | 3 | distinct_per_story | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | generation | 4 | occurrence | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | generation | 4 | distinct_global | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | generation | 4 | distinct_per_story | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | generation | 5 | occurrence | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | generation | 5 | distinct_global | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | generation | 5 | distinct_per_story | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | original | 2 | occurrence | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | original | 2 | distinct_global | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | original | 2 | distinct_per_story | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | original | 3 | occurrence | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | original | 3 | distinct_global | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | original | 3 | distinct_per_story | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | original | 4 | occurrence | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | original | 4 | distinct_global | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | original | 4 | distinct_per_story | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | original | 5 | occurrence | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | original | 5 | distinct_global | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | greedy | original | 5 | distinct_per_story | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | generation | 2 | occurrence | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | generation | 2 | distinct_global | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | generation | 2 | distinct_per_story | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | generation | 3 | occurrence | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | generation | 3 | distinct_global | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | generation | 3 | distinct_per_story | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | generation | 4 | occurrence | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | generation | 4 | distinct_global | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | generation | 4 | distinct_per_story | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | generation | 5 | occurrence | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | generation | 5 | distinct_global | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | generation | 5 | distinct_per_story | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | original | 2 | occurrence | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | original | 2 | distinct_global | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | original | 2 | distinct_per_story | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | original | 3 | occurrence | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | original | 3 | distinct_global | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | original | 3 | distinct_per_story | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | original | 4 | occurrence | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | original | 4 | distinct_global | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | original | 4 | distinct_per_story | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | original | 5 | occurrence | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | original | 5 | distinct_global | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s661 | 14x192 | val | temp1 | original | 5 | distinct_per_story | deep_backbone | 661 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | generation | 2 | occurrence | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | generation | 2 | distinct_global | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | generation | 2 | distinct_per_story | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | generation | 3 | occurrence | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | generation | 3 | distinct_global | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | generation | 3 | distinct_per_story | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | generation | 4 | occurrence | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | generation | 4 | distinct_global | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | generation | 4 | distinct_per_story | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | generation | 5 | occurrence | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | generation | 5 | distinct_global | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | generation | 5 | distinct_per_story | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | original | 2 | occurrence | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | original | 2 | distinct_global | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | original | 2 | distinct_per_story | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | original | 3 | occurrence | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | original | 3 | distinct_global | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | original | 3 | distinct_per_story | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | original | 4 | occurrence | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | original | 4 | distinct_global | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | original | 4 | distinct_per_story | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | original | 5 | occurrence | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | original | 5 | distinct_global | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | greedy | original | 5 | distinct_per_story | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | generation | 2 | occurrence | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | generation | 2 | distinct_global | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | generation | 2 | distinct_per_story | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | generation | 3 | occurrence | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | generation | 3 | distinct_global | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | generation | 3 | distinct_per_story | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | generation | 4 | occurrence | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | generation | 4 | distinct_global | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | generation | 4 | distinct_per_story | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | generation | 5 | occurrence | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | generation | 5 | distinct_global | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | generation | 5 | distinct_per_story | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | original | 2 | occurrence | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | original | 2 | distinct_global | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | original | 2 | distinct_per_story | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | original | 3 | occurrence | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | original | 3 | distinct_global | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | original | 3 | distinct_per_story | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | original | 4 | occurrence | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | original | 4 | distinct_global | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | original | 4 | distinct_per_story | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | original | 5 | occurrence | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | original | 5 | distinct_global | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | train_original_v1 | temp1 | original | 5 | distinct_per_story | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | generation | 2 | occurrence | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | generation | 2 | distinct_global | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | generation | 2 | distinct_per_story | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | generation | 3 | occurrence | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | generation | 3 | distinct_global | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | generation | 3 | distinct_per_story | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | generation | 4 | occurrence | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | generation | 4 | distinct_global | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | generation | 4 | distinct_per_story | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | generation | 5 | occurrence | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | generation | 5 | distinct_global | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | generation | 5 | distinct_per_story | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | original | 2 | occurrence | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | original | 2 | distinct_global | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | original | 2 | distinct_per_story | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | original | 3 | occurrence | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | original | 3 | distinct_global | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | original | 3 | distinct_per_story | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | original | 4 | occurrence | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | original | 4 | distinct_global | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | original | 4 | distinct_per_story | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | original | 5 | occurrence | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | original | 5 | distinct_global | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | greedy | original | 5 | distinct_per_story | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | generation | 2 | occurrence | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | generation | 2 | distinct_global | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | generation | 2 | distinct_per_story | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | generation | 3 | occurrence | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | generation | 3 | distinct_global | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | generation | 3 | distinct_per_story | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | generation | 4 | occurrence | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | generation | 4 | distinct_global | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | generation | 4 | distinct_per_story | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | generation | 5 | occurrence | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | generation | 5 | distinct_global | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | generation | 5 | distinct_per_story | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | original | 2 | occurrence | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | original | 2 | distinct_global | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | original | 2 | distinct_per_story | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | original | 3 | occurrence | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | original | 3 | distinct_global | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | original | 3 | distinct_per_story | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | original | 4 | occurrence | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | original | 4 | distinct_global | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | original | 4 | distinct_per_story | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | original | 5 | occurrence | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | original | 5 | distinct_global | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s662 | 14x192 | val | temp1 | original | 5 | distinct_per_story | deep_backbone | 662 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | generation | 2 | occurrence | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | generation | 2 | distinct_global | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | generation | 2 | distinct_per_story | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | generation | 3 | occurrence | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | generation | 3 | distinct_global | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | generation | 3 | distinct_per_story | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | generation | 4 | occurrence | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | generation | 4 | distinct_global | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | generation | 4 | distinct_per_story | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | generation | 5 | occurrence | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | generation | 5 | distinct_global | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | generation | 5 | distinct_per_story | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | original | 2 | occurrence | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | original | 2 | distinct_global | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | original | 2 | distinct_per_story | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | original | 3 | occurrence | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | original | 3 | distinct_global | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | original | 3 | distinct_per_story | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | original | 4 | occurrence | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | original | 4 | distinct_global | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | original | 4 | distinct_per_story | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | original | 5 | occurrence | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | original | 5 | distinct_global | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | greedy | original | 5 | distinct_per_story | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | generation | 2 | occurrence | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | generation | 2 | distinct_global | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | generation | 2 | distinct_per_story | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | generation | 3 | occurrence | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | generation | 3 | distinct_global | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | generation | 3 | distinct_per_story | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | generation | 4 | occurrence | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | generation | 4 | distinct_global | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | generation | 4 | distinct_per_story | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | generation | 5 | occurrence | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | generation | 5 | distinct_global | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | generation | 5 | distinct_per_story | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | original | 2 | occurrence | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | original | 2 | distinct_global | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | original | 2 | distinct_per_story | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | original | 3 | occurrence | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | original | 3 | distinct_global | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | original | 3 | distinct_per_story | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | original | 4 | occurrence | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | original | 4 | distinct_global | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | original | 4 | distinct_per_story | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | original | 5 | occurrence | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | original | 5 | distinct_global | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | train_original_v1 | temp1 | original | 5 | distinct_per_story | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | generation | 2 | occurrence | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | generation | 2 | distinct_global | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | generation | 2 | distinct_per_story | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | generation | 3 | occurrence | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | generation | 3 | distinct_global | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | generation | 3 | distinct_per_story | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | generation | 4 | occurrence | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | generation | 4 | distinct_global | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | generation | 4 | distinct_per_story | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | generation | 5 | occurrence | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | generation | 5 | distinct_global | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | generation | 5 | distinct_per_story | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | original | 2 | occurrence | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | original | 2 | distinct_global | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | original | 2 | distinct_per_story | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | original | 3 | occurrence | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | original | 3 | distinct_global | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | original | 3 | distinct_per_story | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | original | 4 | occurrence | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | original | 4 | distinct_global | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | original | 4 | distinct_per_story | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | original | 5 | occurrence | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | original | 5 | distinct_global | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | greedy | original | 5 | distinct_per_story | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | generation | 2 | occurrence | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | generation | 2 | distinct_global | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | generation | 2 | distinct_per_story | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | generation | 3 | occurrence | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | generation | 3 | distinct_global | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | generation | 3 | distinct_per_story | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | generation | 4 | occurrence | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | generation | 4 | distinct_global | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | generation | 4 | distinct_per_story | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | generation | 5 | occurrence | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | generation | 5 | distinct_global | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | generation | 5 | distinct_per_story | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | original | 2 | occurrence | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | original | 2 | distinct_global | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | original | 2 | distinct_per_story | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | original | 3 | occurrence | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | original | 3 | distinct_global | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | original | 3 | distinct_per_story | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | original | 4 | occurrence | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | original | 4 | distinct_global | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | original | 4 | distinct_per_story | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | original | 5 | occurrence | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | original | 5 | distinct_global | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s663 | 14x192 | val | temp1 | original | 5 | distinct_per_story | deep_backbone | 663 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | generation | 2 | occurrence | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | generation | 2 | distinct_global | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | generation | 2 | distinct_per_story | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | generation | 3 | occurrence | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | generation | 3 | distinct_global | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | generation | 3 | distinct_per_story | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | generation | 4 | occurrence | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | generation | 4 | distinct_global | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | generation | 4 | distinct_per_story | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | generation | 5 | occurrence | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | generation | 5 | distinct_global | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | generation | 5 | distinct_per_story | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | original | 2 | occurrence | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | original | 2 | distinct_global | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | original | 2 | distinct_per_story | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | original | 3 | occurrence | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | original | 3 | distinct_global | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | original | 3 | distinct_per_story | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | original | 4 | occurrence | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | original | 4 | distinct_global | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | original | 4 | distinct_per_story | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | original | 5 | occurrence | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | original | 5 | distinct_global | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | greedy | original | 5 | distinct_per_story | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | generation | 2 | occurrence | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | generation | 2 | distinct_global | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | generation | 2 | distinct_per_story | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | generation | 3 | occurrence | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | generation | 3 | distinct_global | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | generation | 3 | distinct_per_story | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | generation | 4 | occurrence | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | generation | 4 | distinct_global | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | generation | 4 | distinct_per_story | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | generation | 5 | occurrence | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | generation | 5 | distinct_global | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | generation | 5 | distinct_per_story | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | original | 2 | occurrence | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | original | 2 | distinct_global | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | original | 2 | distinct_per_story | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | original | 3 | occurrence | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | original | 3 | distinct_global | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | original | 3 | distinct_per_story | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | original | 4 | occurrence | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | original | 4 | distinct_global | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | original | 4 | distinct_per_story | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | original | 5 | occurrence | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | original | 5 | distinct_global | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | train_original_v1 | temp1 | original | 5 | distinct_per_story | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | generation | 2 | occurrence | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | generation | 2 | distinct_global | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | generation | 2 | distinct_per_story | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | generation | 3 | occurrence | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | generation | 3 | distinct_global | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | generation | 3 | distinct_per_story | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | generation | 4 | occurrence | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | generation | 4 | distinct_global | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | generation | 4 | distinct_per_story | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | generation | 5 | occurrence | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | generation | 5 | distinct_global | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | generation | 5 | distinct_per_story | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | original | 2 | occurrence | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | original | 2 | distinct_global | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | original | 2 | distinct_per_story | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | original | 3 | occurrence | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | original | 3 | distinct_global | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | original | 3 | distinct_per_story | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | original | 4 | occurrence | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | original | 4 | distinct_global | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | original | 4 | distinct_per_story | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | original | 5 | occurrence | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | original | 5 | distinct_global | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | greedy | original | 5 | distinct_per_story | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | generation | 2 | occurrence | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | generation | 2 | distinct_global | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | generation | 2 | distinct_per_story | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | generation | 3 | occurrence | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | generation | 3 | distinct_global | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | generation | 3 | distinct_per_story | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | generation | 4 | occurrence | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | generation | 4 | distinct_global | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | generation | 4 | distinct_per_story | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | generation | 5 | occurrence | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | generation | 5 | distinct_global | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | generation | 5 | distinct_per_story | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | original | 2 | occurrence | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | original | 2 | distinct_global | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | original | 2 | distinct_per_story | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | original | 3 | occurrence | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | original | 3 | distinct_global | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | original | 3 | distinct_per_story | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | original | 4 | occurrence | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | original | 4 | distinct_global | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | original | 4 | distinct_per_story | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | original | 5 | occurrence | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | original | 5 | distinct_global | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s664 | 14x192 | val | temp1 | original | 5 | distinct_per_story | deep_backbone | 664 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | generation | 2 | occurrence | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | generation | 2 | distinct_global | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | generation | 2 | distinct_per_story | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | generation | 3 | occurrence | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | generation | 3 | distinct_global | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | generation | 3 | distinct_per_story | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | generation | 4 | occurrence | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | generation | 4 | distinct_global | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | generation | 4 | distinct_per_story | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | generation | 5 | occurrence | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | generation | 5 | distinct_global | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | generation | 5 | distinct_per_story | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | original | 2 | occurrence | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | original | 2 | distinct_global | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | original | 2 | distinct_per_story | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | original | 3 | occurrence | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | original | 3 | distinct_global | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | original | 3 | distinct_per_story | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | original | 4 | occurrence | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | original | 4 | distinct_global | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | original | 4 | distinct_per_story | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | original | 5 | occurrence | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | original | 5 | distinct_global | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | greedy | original | 5 | distinct_per_story | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | generation | 2 | occurrence | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | generation | 2 | distinct_global | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | generation | 2 | distinct_per_story | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | generation | 3 | occurrence | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | generation | 3 | distinct_global | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | generation | 3 | distinct_per_story | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | generation | 4 | occurrence | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | generation | 4 | distinct_global | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | generation | 4 | distinct_per_story | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | generation | 5 | occurrence | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | generation | 5 | distinct_global | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | generation | 5 | distinct_per_story | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | original | 2 | occurrence | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | original | 2 | distinct_global | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | original | 2 | distinct_per_story | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | original | 3 | occurrence | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | original | 3 | distinct_global | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | original | 3 | distinct_per_story | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | original | 4 | occurrence | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | original | 4 | distinct_global | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | original | 4 | distinct_per_story | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | original | 5 | occurrence | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | original | 5 | distinct_global | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | train_original_v1 | temp1 | original | 5 | distinct_per_story | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | generation | 2 | occurrence | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | generation | 2 | distinct_global | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | generation | 2 | distinct_per_story | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | generation | 3 | occurrence | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | generation | 3 | distinct_global | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | generation | 3 | distinct_per_story | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | generation | 4 | occurrence | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | generation | 4 | distinct_global | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | generation | 4 | distinct_per_story | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | generation | 5 | occurrence | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | generation | 5 | distinct_global | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | generation | 5 | distinct_per_story | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | original | 2 | occurrence | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | original | 2 | distinct_global | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | original | 2 | distinct_per_story | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | original | 3 | occurrence | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | original | 3 | distinct_global | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | original | 3 | distinct_per_story | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | original | 4 | occurrence | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | original | 4 | distinct_global | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | original | 4 | distinct_per_story | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | original | 5 | occurrence | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | original | 5 | distinct_global | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | greedy | original | 5 | distinct_per_story | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | generation | 2 | occurrence | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | generation | 2 | distinct_global | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | generation | 2 | distinct_per_story | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | generation | 3 | occurrence | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | generation | 3 | distinct_global | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | generation | 3 | distinct_per_story | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | generation | 4 | occurrence | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | generation | 4 | distinct_global | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | generation | 4 | distinct_per_story | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | generation | 5 | occurrence | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | generation | 5 | distinct_global | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | generation | 5 | distinct_per_story | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | original | 2 | occurrence | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | original | 2 | distinct_global | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | original | 2 | distinct_per_story | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | original | 3 | occurrence | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | original | 3 | distinct_global | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | original | 3 | distinct_per_story | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | original | 4 | occurrence | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | original | 4 | distinct_global | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | original | 4 | distinct_per_story | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | original | 5 | occurrence | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | original | 5 | distinct_global | deep_backbone | 665 | ours |
| exp-20261116-deep_backbone-s665 | 14x192 | val | temp1 | original | 5 | distinct_per_story | deep_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | generation | 2 | occurrence | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | generation | 2 | distinct_global | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | generation | 2 | distinct_per_story | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | generation | 3 | occurrence | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | generation | 3 | distinct_global | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | generation | 3 | distinct_per_story | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | generation | 4 | occurrence | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | generation | 4 | distinct_global | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | generation | 4 | distinct_per_story | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | generation | 5 | occurrence | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | generation | 5 | distinct_global | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | generation | 5 | distinct_per_story | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | original | 2 | occurrence | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | original | 2 | distinct_global | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | original | 2 | distinct_per_story | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | original | 3 | occurrence | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | original | 3 | distinct_global | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | original | 3 | distinct_per_story | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | original | 4 | occurrence | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | original | 4 | distinct_global | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | original | 4 | distinct_per_story | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | original | 5 | occurrence | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | original | 5 | distinct_global | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | greedy | original | 5 | distinct_per_story | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | generation | 2 | occurrence | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | generation | 2 | distinct_global | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | generation | 2 | distinct_per_story | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | generation | 3 | occurrence | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | generation | 3 | distinct_global | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | generation | 3 | distinct_per_story | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | generation | 4 | occurrence | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | generation | 4 | distinct_global | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | generation | 4 | distinct_per_story | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | generation | 5 | occurrence | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | generation | 5 | distinct_global | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | generation | 5 | distinct_per_story | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | original | 2 | occurrence | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | original | 2 | distinct_global | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | original | 2 | distinct_per_story | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | original | 3 | occurrence | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | original | 3 | distinct_global | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | original | 3 | distinct_per_story | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | original | 4 | occurrence | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | original | 4 | distinct_global | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | original | 4 | distinct_per_story | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | original | 5 | occurrence | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | original | 5 | distinct_global | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | train_original_v1 | temp1 | original | 5 | distinct_per_story | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | generation | 2 | occurrence | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | generation | 2 | distinct_global | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | generation | 2 | distinct_per_story | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | generation | 3 | occurrence | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | generation | 3 | distinct_global | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | generation | 3 | distinct_per_story | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | generation | 4 | occurrence | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | generation | 4 | distinct_global | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | generation | 4 | distinct_per_story | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | generation | 5 | occurrence | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | generation | 5 | distinct_global | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | generation | 5 | distinct_per_story | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | original | 2 | occurrence | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | original | 2 | distinct_global | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | original | 2 | distinct_per_story | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | original | 3 | occurrence | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | original | 3 | distinct_global | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | original | 3 | distinct_per_story | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | original | 4 | occurrence | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | original | 4 | distinct_global | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | original | 4 | distinct_per_story | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | original | 5 | occurrence | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | original | 5 | distinct_global | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | greedy | original | 5 | distinct_per_story | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | generation | 2 | occurrence | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | generation | 2 | distinct_global | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | generation | 2 | distinct_per_story | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | generation | 3 | occurrence | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | generation | 3 | distinct_global | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | generation | 3 | distinct_per_story | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | generation | 4 | occurrence | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | generation | 4 | distinct_global | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | generation | 4 | distinct_per_story | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | generation | 5 | occurrence | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | generation | 5 | distinct_global | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | generation | 5 | distinct_per_story | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | original | 2 | occurrence | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | original | 2 | distinct_global | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | original | 2 | distinct_per_story | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | original | 3 | occurrence | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | original | 3 | distinct_global | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | original | 3 | distinct_per_story | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | original | 4 | occurrence | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | original | 4 | distinct_global | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | original | 4 | distinct_per_story | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | original | 5 | occurrence | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | original | 5 | distinct_global | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s661 | 4x368 | val | temp1 | original | 5 | distinct_per_story | shallow_backbone | 661 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | generation | 2 | occurrence | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | generation | 2 | distinct_global | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | generation | 2 | distinct_per_story | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | generation | 3 | occurrence | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | generation | 3 | distinct_global | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | generation | 3 | distinct_per_story | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | generation | 4 | occurrence | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | generation | 4 | distinct_global | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | generation | 4 | distinct_per_story | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | generation | 5 | occurrence | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | generation | 5 | distinct_global | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | generation | 5 | distinct_per_story | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | original | 2 | occurrence | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | original | 2 | distinct_global | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | original | 2 | distinct_per_story | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | original | 3 | occurrence | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | original | 3 | distinct_global | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | original | 3 | distinct_per_story | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | original | 4 | occurrence | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | original | 4 | distinct_global | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | original | 4 | distinct_per_story | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | original | 5 | occurrence | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | original | 5 | distinct_global | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | greedy | original | 5 | distinct_per_story | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | generation | 2 | occurrence | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | generation | 2 | distinct_global | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | generation | 2 | distinct_per_story | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | generation | 3 | occurrence | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | generation | 3 | distinct_global | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | generation | 3 | distinct_per_story | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | generation | 4 | occurrence | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | generation | 4 | distinct_global | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | generation | 4 | distinct_per_story | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | generation | 5 | occurrence | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | generation | 5 | distinct_global | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | generation | 5 | distinct_per_story | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | original | 2 | occurrence | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | original | 2 | distinct_global | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | original | 2 | distinct_per_story | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | original | 3 | occurrence | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | original | 3 | distinct_global | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | original | 3 | distinct_per_story | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | original | 4 | occurrence | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | original | 4 | distinct_global | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | original | 4 | distinct_per_story | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | original | 5 | occurrence | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | original | 5 | distinct_global | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | train_original_v1 | temp1 | original | 5 | distinct_per_story | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | generation | 2 | occurrence | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | generation | 2 | distinct_global | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | generation | 2 | distinct_per_story | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | generation | 3 | occurrence | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | generation | 3 | distinct_global | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | generation | 3 | distinct_per_story | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | generation | 4 | occurrence | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | generation | 4 | distinct_global | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | generation | 4 | distinct_per_story | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | generation | 5 | occurrence | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | generation | 5 | distinct_global | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | generation | 5 | distinct_per_story | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | original | 2 | occurrence | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | original | 2 | distinct_global | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | original | 2 | distinct_per_story | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | original | 3 | occurrence | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | original | 3 | distinct_global | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | original | 3 | distinct_per_story | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | original | 4 | occurrence | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | original | 4 | distinct_global | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | original | 4 | distinct_per_story | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | original | 5 | occurrence | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | original | 5 | distinct_global | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | greedy | original | 5 | distinct_per_story | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | generation | 2 | occurrence | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | generation | 2 | distinct_global | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | generation | 2 | distinct_per_story | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | generation | 3 | occurrence | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | generation | 3 | distinct_global | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | generation | 3 | distinct_per_story | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | generation | 4 | occurrence | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | generation | 4 | distinct_global | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | generation | 4 | distinct_per_story | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | generation | 5 | occurrence | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | generation | 5 | distinct_global | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | generation | 5 | distinct_per_story | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | original | 2 | occurrence | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | original | 2 | distinct_global | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | original | 2 | distinct_per_story | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | original | 3 | occurrence | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | original | 3 | distinct_global | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | original | 3 | distinct_per_story | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | original | 4 | occurrence | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | original | 4 | distinct_global | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | original | 4 | distinct_per_story | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | original | 5 | occurrence | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | original | 5 | distinct_global | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s662 | 4x368 | val | temp1 | original | 5 | distinct_per_story | shallow_backbone | 662 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | generation | 2 | occurrence | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | generation | 2 | distinct_global | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | generation | 2 | distinct_per_story | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | generation | 3 | occurrence | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | generation | 3 | distinct_global | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | generation | 3 | distinct_per_story | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | generation | 4 | occurrence | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | generation | 4 | distinct_global | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | generation | 4 | distinct_per_story | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | generation | 5 | occurrence | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | generation | 5 | distinct_global | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | generation | 5 | distinct_per_story | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | original | 2 | occurrence | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | original | 2 | distinct_global | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | original | 2 | distinct_per_story | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | original | 3 | occurrence | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | original | 3 | distinct_global | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | original | 3 | distinct_per_story | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | original | 4 | occurrence | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | original | 4 | distinct_global | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | original | 4 | distinct_per_story | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | original | 5 | occurrence | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | original | 5 | distinct_global | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | greedy | original | 5 | distinct_per_story | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | generation | 2 | occurrence | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | generation | 2 | distinct_global | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | generation | 2 | distinct_per_story | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | generation | 3 | occurrence | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | generation | 3 | distinct_global | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | generation | 3 | distinct_per_story | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | generation | 4 | occurrence | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | generation | 4 | distinct_global | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | generation | 4 | distinct_per_story | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | generation | 5 | occurrence | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | generation | 5 | distinct_global | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | generation | 5 | distinct_per_story | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | original | 2 | occurrence | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | original | 2 | distinct_global | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | original | 2 | distinct_per_story | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | original | 3 | occurrence | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | original | 3 | distinct_global | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | original | 3 | distinct_per_story | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | original | 4 | occurrence | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | original | 4 | distinct_global | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | original | 4 | distinct_per_story | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | original | 5 | occurrence | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | original | 5 | distinct_global | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | train_original_v1 | temp1 | original | 5 | distinct_per_story | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | generation | 2 | occurrence | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | generation | 2 | distinct_global | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | generation | 2 | distinct_per_story | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | generation | 3 | occurrence | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | generation | 3 | distinct_global | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | generation | 3 | distinct_per_story | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | generation | 4 | occurrence | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | generation | 4 | distinct_global | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | generation | 4 | distinct_per_story | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | generation | 5 | occurrence | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | generation | 5 | distinct_global | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | generation | 5 | distinct_per_story | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | original | 2 | occurrence | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | original | 2 | distinct_global | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | original | 2 | distinct_per_story | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | original | 3 | occurrence | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | original | 3 | distinct_global | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | original | 3 | distinct_per_story | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | original | 4 | occurrence | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | original | 4 | distinct_global | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | original | 4 | distinct_per_story | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | original | 5 | occurrence | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | original | 5 | distinct_global | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | greedy | original | 5 | distinct_per_story | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | generation | 2 | occurrence | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | generation | 2 | distinct_global | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | generation | 2 | distinct_per_story | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | generation | 3 | occurrence | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | generation | 3 | distinct_global | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | generation | 3 | distinct_per_story | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | generation | 4 | occurrence | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | generation | 4 | distinct_global | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | generation | 4 | distinct_per_story | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | generation | 5 | occurrence | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | generation | 5 | distinct_global | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | generation | 5 | distinct_per_story | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | original | 2 | occurrence | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | original | 2 | distinct_global | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | original | 2 | distinct_per_story | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | original | 3 | occurrence | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | original | 3 | distinct_global | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | original | 3 | distinct_per_story | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | original | 4 | occurrence | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | original | 4 | distinct_global | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | original | 4 | distinct_per_story | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | original | 5 | occurrence | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | original | 5 | distinct_global | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s663 | 4x368 | val | temp1 | original | 5 | distinct_per_story | shallow_backbone | 663 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | generation | 2 | occurrence | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | generation | 2 | distinct_global | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | generation | 2 | distinct_per_story | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | generation | 3 | occurrence | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | generation | 3 | distinct_global | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | generation | 3 | distinct_per_story | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | generation | 4 | occurrence | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | generation | 4 | distinct_global | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | generation | 4 | distinct_per_story | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | generation | 5 | occurrence | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | generation | 5 | distinct_global | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | generation | 5 | distinct_per_story | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | original | 2 | occurrence | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | original | 2 | distinct_global | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | original | 2 | distinct_per_story | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | original | 3 | occurrence | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | original | 3 | distinct_global | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | original | 3 | distinct_per_story | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | original | 4 | occurrence | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | original | 4 | distinct_global | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | original | 4 | distinct_per_story | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | original | 5 | occurrence | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | original | 5 | distinct_global | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | greedy | original | 5 | distinct_per_story | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | generation | 2 | occurrence | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | generation | 2 | distinct_global | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | generation | 2 | distinct_per_story | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | generation | 3 | occurrence | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | generation | 3 | distinct_global | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | generation | 3 | distinct_per_story | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | generation | 4 | occurrence | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | generation | 4 | distinct_global | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | generation | 4 | distinct_per_story | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | generation | 5 | occurrence | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | generation | 5 | distinct_global | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | generation | 5 | distinct_per_story | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | original | 2 | occurrence | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | original | 2 | distinct_global | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | original | 2 | distinct_per_story | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | original | 3 | occurrence | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | original | 3 | distinct_global | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | original | 3 | distinct_per_story | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | original | 4 | occurrence | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | original | 4 | distinct_global | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | original | 4 | distinct_per_story | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | original | 5 | occurrence | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | original | 5 | distinct_global | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | train_original_v1 | temp1 | original | 5 | distinct_per_story | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | generation | 2 | occurrence | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | generation | 2 | distinct_global | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | generation | 2 | distinct_per_story | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | generation | 3 | occurrence | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | generation | 3 | distinct_global | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | generation | 3 | distinct_per_story | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | generation | 4 | occurrence | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | generation | 4 | distinct_global | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | generation | 4 | distinct_per_story | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | generation | 5 | occurrence | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | generation | 5 | distinct_global | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | generation | 5 | distinct_per_story | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | original | 2 | occurrence | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | original | 2 | distinct_global | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | original | 2 | distinct_per_story | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | original | 3 | occurrence | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | original | 3 | distinct_global | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | original | 3 | distinct_per_story | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | original | 4 | occurrence | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | original | 4 | distinct_global | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | original | 4 | distinct_per_story | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | original | 5 | occurrence | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | original | 5 | distinct_global | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | greedy | original | 5 | distinct_per_story | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | generation | 2 | occurrence | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | generation | 2 | distinct_global | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | generation | 2 | distinct_per_story | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | generation | 3 | occurrence | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | generation | 3 | distinct_global | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | generation | 3 | distinct_per_story | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | generation | 4 | occurrence | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | generation | 4 | distinct_global | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | generation | 4 | distinct_per_story | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | generation | 5 | occurrence | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | generation | 5 | distinct_global | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | generation | 5 | distinct_per_story | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | original | 2 | occurrence | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | original | 2 | distinct_global | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | original | 2 | distinct_per_story | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | original | 3 | occurrence | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | original | 3 | distinct_global | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | original | 3 | distinct_per_story | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | original | 4 | occurrence | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | original | 4 | distinct_global | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | original | 4 | distinct_per_story | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | original | 5 | occurrence | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | original | 5 | distinct_global | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s664 | 4x368 | val | temp1 | original | 5 | distinct_per_story | shallow_backbone | 664 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | generation | 2 | occurrence | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | generation | 2 | distinct_global | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | generation | 2 | distinct_per_story | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | generation | 3 | occurrence | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | generation | 3 | distinct_global | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | generation | 3 | distinct_per_story | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | generation | 4 | occurrence | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | generation | 4 | distinct_global | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | generation | 4 | distinct_per_story | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | generation | 5 | occurrence | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | generation | 5 | distinct_global | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | generation | 5 | distinct_per_story | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | original | 2 | occurrence | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | original | 2 | distinct_global | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | original | 2 | distinct_per_story | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | original | 3 | occurrence | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | original | 3 | distinct_global | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | original | 3 | distinct_per_story | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | original | 4 | occurrence | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | original | 4 | distinct_global | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | original | 4 | distinct_per_story | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | original | 5 | occurrence | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | original | 5 | distinct_global | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | greedy | original | 5 | distinct_per_story | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | generation | 2 | occurrence | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | generation | 2 | distinct_global | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | generation | 2 | distinct_per_story | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | generation | 3 | occurrence | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | generation | 3 | distinct_global | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | generation | 3 | distinct_per_story | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | generation | 4 | occurrence | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | generation | 4 | distinct_global | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | generation | 4 | distinct_per_story | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | generation | 5 | occurrence | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | generation | 5 | distinct_global | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | generation | 5 | distinct_per_story | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | original | 2 | occurrence | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | original | 2 | distinct_global | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | original | 2 | distinct_per_story | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | original | 3 | occurrence | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | original | 3 | distinct_global | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | original | 3 | distinct_per_story | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | original | 4 | occurrence | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | original | 4 | distinct_global | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | original | 4 | distinct_per_story | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | original | 5 | occurrence | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | original | 5 | distinct_global | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | train_original_v1 | temp1 | original | 5 | distinct_per_story | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | generation | 2 | occurrence | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | generation | 2 | distinct_global | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | generation | 2 | distinct_per_story | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | generation | 3 | occurrence | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | generation | 3 | distinct_global | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | generation | 3 | distinct_per_story | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | generation | 4 | occurrence | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | generation | 4 | distinct_global | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | generation | 4 | distinct_per_story | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | generation | 5 | occurrence | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | generation | 5 | distinct_global | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | generation | 5 | distinct_per_story | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | original | 2 | occurrence | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | original | 2 | distinct_global | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | original | 2 | distinct_per_story | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | original | 3 | occurrence | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | original | 3 | distinct_global | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | original | 3 | distinct_per_story | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | original | 4 | occurrence | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | original | 4 | distinct_global | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | original | 4 | distinct_per_story | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | original | 5 | occurrence | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | original | 5 | distinct_global | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | greedy | original | 5 | distinct_per_story | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | generation | 2 | occurrence | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | generation | 2 | distinct_global | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | generation | 2 | distinct_per_story | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | generation | 3 | occurrence | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | generation | 3 | distinct_global | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | generation | 3 | distinct_per_story | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | generation | 4 | occurrence | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | generation | 4 | distinct_global | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | generation | 4 | distinct_per_story | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | generation | 5 | occurrence | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | generation | 5 | distinct_global | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | generation | 5 | distinct_per_story | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | original | 2 | occurrence | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | original | 2 | distinct_global | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | original | 2 | distinct_per_story | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | original | 3 | occurrence | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | original | 3 | distinct_global | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | original | 3 | distinct_per_story | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | original | 4 | occurrence | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | original | 4 | distinct_global | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | original | 4 | distinct_per_story | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | original | 5 | occurrence | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | original | 5 | distinct_global | shallow_backbone | 665 | ours |
| exp-20261116-shallow_backbone-s665 | 4x368 | val | temp1 | original | 5 | distinct_per_story | shallow_backbone | 665 | ours |


## cohort_absent_summary

Full table: [cohort_absent_summary.csv](cohort_absent_summary.csv).

| configuration | track | decoding | role | k | estimator | condition | n | expected_n | seed_661 | seed_662 | seed_663 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 14x192 | train_original_v1 | greedy | generation | 2 | distinct_global | deep_backbone | 5 | 5 | 0.0043091066 | 0.0030479357 | 0.0022008253 |
| 14x192 | train_original_v1 | greedy | generation | 2 | distinct_per_story | deep_backbone | 5 | 5 | 0.0027500526 | 0.0018245611 | 0.0016499229 |
| 14x192 | train_original_v1 | greedy | generation | 2 | occurrence | deep_backbone | 5 | 5 | 0.0018357606 | 0.0012470241 | 0.00089007566 |
| 14x192 | train_original_v1 | greedy | generation | 3 | distinct_global | deep_backbone | 5 | 5 | 0.026917404 | 0.023300296 | 0.025228961 |
| 14x192 | train_original_v1 | greedy | generation | 3 | distinct_per_story | deep_backbone | 5 | 5 | 0.02434668 | 0.019361028 | 0.022254087 |
| 14x192 | train_original_v1 | greedy | generation | 3 | occurrence | deep_backbone | 5 | 5 | 0.018832858 | 0.016741199 | 0.019351935 |
| 14x192 | train_original_v1 | greedy | generation | 4 | distinct_global | deep_backbone | 5 | 5 | 0.093651791 | 0.087996457 | 0.089049161 |
| 14x192 | train_original_v1 | greedy | generation | 4 | distinct_per_story | deep_backbone | 5 | 5 | 0.090199934 | 0.081579185 | 0.085366098 |
| 14x192 | train_original_v1 | greedy | generation | 4 | occurrence | deep_backbone | 5 | 5 | 0.080291055 | 0.077369215 | 0.079540282 |
| 14x192 | train_original_v1 | greedy | generation | 5 | distinct_global | deep_backbone | 5 | 5 | 0.20773871 | 0.20528343 | 0.2040368 |
| 14x192 | train_original_v1 | greedy | generation | 5 | distinct_per_story | deep_backbone | 5 | 5 | 0.20232697 | 0.19969108 | 0.20145672 |
| 14x192 | train_original_v1 | greedy | generation | 5 | occurrence | deep_backbone | 5 | 5 | 0.19501969 | 0.19481282 | 0.20488029 |
| 14x192 | train_original_v1 | greedy | original | 2 | distinct_global | deep_backbone | 5 | 5 | 0 | 0 | 0 |
| 14x192 | train_original_v1 | greedy | original | 2 | distinct_per_story | deep_backbone | 5 | 5 | 0 | 0 | 0 |
| 14x192 | train_original_v1 | greedy | original | 2 | occurrence | deep_backbone | 5 | 5 | 0 | 0 | 0 |
| 14x192 | train_original_v1 | greedy | original | 3 | distinct_global | deep_backbone | 5 | 5 | 0 | 0 | 0 |
| 14x192 | train_original_v1 | greedy | original | 3 | distinct_per_story | deep_backbone | 5 | 5 | 0 | 0 | 0 |
| 14x192 | train_original_v1 | greedy | original | 3 | occurrence | deep_backbone | 5 | 5 | 0 | 0 | 0 |
| 14x192 | train_original_v1 | greedy | original | 4 | distinct_global | deep_backbone | 5 | 5 | 0 | 0 | 0 |
| 14x192 | train_original_v1 | greedy | original | 4 | distinct_per_story | deep_backbone | 5 | 5 | 0 | 0 | 0 |
| 14x192 | train_original_v1 | greedy | original | 4 | occurrence | deep_backbone | 5 | 5 | 0 | 0 | 0 |
| 14x192 | train_original_v1 | greedy | original | 5 | distinct_global | deep_backbone | 5 | 5 | 0 | 0 | 0 |
| 14x192 | train_original_v1 | greedy | original | 5 | distinct_per_story | deep_backbone | 5 | 5 | 0 | 0 | 0 |
| 14x192 | train_original_v1 | greedy | original | 5 | occurrence | deep_backbone | 5 | 5 | 0 | 0 | 0 |
| 14x192 | train_original_v1 | temp1 | generation | 2 | distinct_global | deep_backbone | 5 | 5 | 0.031643671 | 0.033297694 | 0.028774844 |
| 14x192 | train_original_v1 | temp1 | generation | 2 | distinct_per_story | deep_backbone | 5 | 5 | 0.024905764 | 0.022717941 | 0.020576579 |
| 14x192 | train_original_v1 | temp1 | generation | 2 | occurrence | deep_backbone | 5 | 5 | 0.019939804 | 0.021805927 | 0.018210833 |
| 14x192 | train_original_v1 | temp1 | generation | 3 | distinct_global | deep_backbone | 5 | 5 | 0.1202525 | 0.13192555 | 0.12379958 |
| 14x192 | train_original_v1 | temp1 | generation | 3 | distinct_per_story | deep_backbone | 5 | 5 | 0.11863844 | 0.12032858 | 0.11751686 |
| 14x192 | train_original_v1 | temp1 | generation | 3 | occurrence | deep_backbone | 5 | 5 | 0.10862134 | 0.12153369 | 0.1123851 |
| 14x192 | train_original_v1 | temp1 | generation | 4 | distinct_global | deep_backbone | 5 | 5 | 0.32606989 | 0.34311303 | 0.3300127 |
| 14x192 | train_original_v1 | temp1 | generation | 4 | distinct_per_story | deep_backbone | 5 | 5 | 0.33039406 | 0.33570378 | 0.32878334 |
| 14x192 | train_original_v1 | temp1 | generation | 4 | occurrence | deep_backbone | 5 | 5 | 0.31873083 | 0.33714228 | 0.32335215 |
| 14x192 | train_original_v1 | temp1 | generation | 5 | distinct_global | deep_backbone | 5 | 5 | 0.56042458 | 0.57815868 | 0.56438622 |
| 14x192 | train_original_v1 | temp1 | generation | 5 | distinct_per_story | deep_backbone | 5 | 5 | 0.5673427 | 0.57307661 | 0.56629029 |
| 14x192 | train_original_v1 | temp1 | generation | 5 | occurrence | deep_backbone | 5 | 5 | 0.55720093 | 0.57554398 | 0.56205931 |
| 14x192 | train_original_v1 | temp1 | original | 2 | distinct_global | deep_backbone | 5 | 5 | 0 | 0 | 0 |
| 14x192 | train_original_v1 | temp1 | original | 2 | distinct_per_story | deep_backbone | 5 | 5 | 0 | 0 | 0 |
| 14x192 | train_original_v1 | temp1 | original | 2 | occurrence | deep_backbone | 5 | 5 | 0 | 0 | 0 |
| 14x192 | train_original_v1 | temp1 | original | 3 | distinct_global | deep_backbone | 5 | 5 | 0 | 0 | 0 |
| 14x192 | train_original_v1 | temp1 | original | 3 | distinct_per_story | deep_backbone | 5 | 5 | 0 | 0 | 0 |
| 14x192 | train_original_v1 | temp1 | original | 3 | occurrence | deep_backbone | 5 | 5 | 0 | 0 | 0 |
| 14x192 | train_original_v1 | temp1 | original | 4 | distinct_global | deep_backbone | 5 | 5 | 0 | 0 | 0 |
| 14x192 | train_original_v1 | temp1 | original | 4 | distinct_per_story | deep_backbone | 5 | 5 | 0 | 0 | 0 |
| 14x192 | train_original_v1 | temp1 | original | 4 | occurrence | deep_backbone | 5 | 5 | 0 | 0 | 0 |
| 14x192 | train_original_v1 | temp1 | original | 5 | distinct_global | deep_backbone | 5 | 5 | 0 | 0 | 0 |
| 14x192 | train_original_v1 | temp1 | original | 5 | distinct_per_story | deep_backbone | 5 | 5 | 0 | 0 | 0 |
| 14x192 | train_original_v1 | temp1 | original | 5 | occurrence | deep_backbone | 5 | 5 | 0 | 0 | 0 |
| 14x192 | val | greedy | generation | 2 | distinct_global | deep_backbone | 5 | 5 | 0.0043103448 | 0.0026609899 | 0.0063959956 |
| 14x192 | val | greedy | generation | 2 | distinct_per_story | deep_backbone | 5 | 5 | 0.0025951908 | 0.0018497245 | 0.0044689991 |
| 14x192 | val | greedy | generation | 2 | occurrence | deep_backbone | 5 | 5 | 0.0020692034 | 0.0011339154 | 0.0028285466 |
| 14x192 | val | greedy | generation | 3 | distinct_global | deep_backbone | 5 | 5 | 0.025474255 | 0.021587512 | 0.022086957 |
| 14x192 | val | greedy | generation | 3 | distinct_per_story | deep_backbone | 5 | 5 | 0.020152339 | 0.01898857 | 0.019733317 |
| 14x192 | val | greedy | generation | 3 | occurrence | deep_backbone | 5 | 5 | 0.017443889 | 0.016171579 | 0.019797624 |
| 14x192 | val | greedy | generation | 4 | distinct_global | deep_backbone | 5 | 5 | 0.0864425 | 0.076641307 | 0.079388415 |
| 14x192 | val | greedy | generation | 4 | distinct_per_story | deep_backbone | 5 | 5 | 0.078320795 | 0.072196702 | 0.076152225 |
| 14x192 | val | greedy | generation | 4 | occurrence | deep_backbone | 5 | 5 | 0.079538769 | 0.069381599 | 0.082406584 |
| 14x192 | val | greedy | generation | 5 | distinct_global | deep_backbone | 5 | 5 | 0.19032672 | 0.18737647 | 0.18019992 |
| 14x192 | val | greedy | generation | 5 | distinct_per_story | deep_backbone | 5 | 5 | 0.18555153 | 0.18328276 | 0.17875359 |
| 14x192 | val | greedy | generation | 5 | occurrence | deep_backbone | 5 | 5 | 0.19621383 | 0.18182885 | 0.19309492 |
| 14x192 | val | greedy | original | 2 | distinct_global | deep_backbone | 5 | 5 | 0.0065532844 | 0.0065532844 | 0.0065532844 |
| 14x192 | val | greedy | original | 2 | distinct_per_story | deep_backbone | 5 | 5 | 0.0047525622 | 0.0047525622 | 0.0047525622 |
| 14x192 | val | greedy | original | 2 | occurrence | deep_backbone | 5 | 5 | 0.00402955 | 0.00402955 | 0.00402955 |
| 14x192 | val | greedy | original | 3 | distinct_global | deep_backbone | 5 | 5 | 0.045213629 | 0.045213629 | 0.045213629 |
| 14x192 | val | greedy | original | 3 | distinct_per_story | deep_backbone | 5 | 5 | 0.043566233 | 0.043566233 | 0.043566233 |
| 14x192 | val | greedy | original | 3 | occurrence | deep_backbone | 5 | 5 | 0.040782718 | 0.040782718 | 0.040782718 |
| 14x192 | val | greedy | original | 4 | distinct_global | deep_backbone | 5 | 5 | 0.14504586 | 0.14504586 | 0.14504586 |
| 14x192 | val | greedy | original | 4 | distinct_per_story | deep_backbone | 5 | 5 | 0.14631691 | 0.14631691 | 0.14631691 |
| 14x192 | val | greedy | original | 4 | occurrence | deep_backbone | 5 | 5 | 0.14105448 | 0.14105448 | 0.14105448 |
| 14x192 | val | greedy | original | 5 | distinct_global | deep_backbone | 5 | 5 | 0.28139002 | 0.28139002 | 0.28139002 |
| 14x192 | val | greedy | original | 5 | distinct_per_story | deep_backbone | 5 | 5 | 0.28888245 | 0.28888245 | 0.28888245 |
| 14x192 | val | greedy | original | 5 | occurrence | deep_backbone | 5 | 5 | 0.27946261 | 0.27946261 | 0.27946261 |
| 14x192 | val | temp1 | generation | 2 | distinct_global | deep_backbone | 5 | 5 | 0.028841752 | 0.035171863 | 0.02848552 |
| 14x192 | val | temp1 | generation | 2 | distinct_per_story | deep_backbone | 5 | 5 | 0.01945136 | 0.024585694 | 0.021386251 |
| 14x192 | val | temp1 | generation | 2 | occurrence | deep_backbone | 5 | 5 | 0.017746479 | 0.022420615 | 0.017901542 |
| 14x192 | val | temp1 | generation | 3 | distinct_global | deep_backbone | 5 | 5 | 0.11569639 | 0.12618403 | 0.11587266 |
| 14x192 | val | temp1 | generation | 3 | distinct_per_story | deep_backbone | 5 | 5 | 0.10255615 | 0.1140874 | 0.1154972 |
| 14x192 | val | temp1 | generation | 3 | occurrence | deep_backbone | 5 | 5 | 0.1042654 | 0.11468689 | 0.10467102 |
| 14x192 | val | temp1 | generation | 4 | distinct_global | deep_backbone | 5 | 5 | 0.31687162 | 0.32210571 | 0.31375 |
| 14x192 | val | temp1 | generation | 4 | distinct_per_story | deep_backbone | 5 | 5 | 0.302866 | 0.30853486 | 0.31891998 |
| 14x192 | val | temp1 | generation | 4 | occurrence | deep_backbone | 5 | 5 | 0.30842105 | 0.31510821 | 0.3058346 |
| 14x192 | val | temp1 | generation | 5 | distinct_global | deep_backbone | 5 | 5 | 0.5481734 | 0.54656553 | 0.54921423 |
| 14x192 | val | temp1 | generation | 5 | distinct_per_story | deep_backbone | 5 | 5 | 0.53767876 | 0.53463442 | 0.55197019 |
| 14x192 | val | temp1 | generation | 5 | occurrence | deep_backbone | 5 | 5 | 0.54376812 | 0.54305744 | 0.54505382 |
| 14x192 | val | temp1 | original | 2 | distinct_global | deep_backbone | 5 | 5 | 0.0065532844 | 0.0065532844 | 0.0065532844 |
| 14x192 | val | temp1 | original | 2 | distinct_per_story | deep_backbone | 5 | 5 | 0.0047525622 | 0.0047525622 | 0.0047525622 |
| 14x192 | val | temp1 | original | 2 | occurrence | deep_backbone | 5 | 5 | 0.00402955 | 0.00402955 | 0.00402955 |
| 14x192 | val | temp1 | original | 3 | distinct_global | deep_backbone | 5 | 5 | 0.045213629 | 0.045213629 | 0.045213629 |
| 14x192 | val | temp1 | original | 3 | distinct_per_story | deep_backbone | 5 | 5 | 0.043566233 | 0.043566233 | 0.043566233 |
| 14x192 | val | temp1 | original | 3 | occurrence | deep_backbone | 5 | 5 | 0.040782718 | 0.040782718 | 0.040782718 |
| 14x192 | val | temp1 | original | 4 | distinct_global | deep_backbone | 5 | 5 | 0.14504586 | 0.14504586 | 0.14504586 |
| 14x192 | val | temp1 | original | 4 | distinct_per_story | deep_backbone | 5 | 5 | 0.14631691 | 0.14631691 | 0.14631691 |
| 14x192 | val | temp1 | original | 4 | occurrence | deep_backbone | 5 | 5 | 0.14105448 | 0.14105448 | 0.14105448 |
| 14x192 | val | temp1 | original | 5 | distinct_global | deep_backbone | 5 | 5 | 0.28139002 | 0.28139002 | 0.28139002 |
| 14x192 | val | temp1 | original | 5 | distinct_per_story | deep_backbone | 5 | 5 | 0.28888245 | 0.28888245 | 0.28888245 |
| 14x192 | val | temp1 | original | 5 | occurrence | deep_backbone | 5 | 5 | 0.27946261 | 0.27946261 | 0.27946261 |
| 8x256 | train_original_v1 | greedy | generation | 2 | distinct_global | ref | 5 | 5 | 0.0041269022 | 0.0025536261 | 0.0037695207 |
| 8x256 | train_original_v1 | greedy | generation | 2 | distinct_per_story | ref | 5 | 5 | 0.0024793846 | 0.0015572814 | 0.0022390602 |
| 8x256 | train_original_v1 | greedy | generation | 2 | occurrence | ref | 5 | 5 | 0.0017465342 | 0.0010721561 | 0.0017445483 |
| 8x256 | train_original_v1 | greedy | generation | 3 | distinct_global | ref | 5 | 5 | 0.028886725 | 0.02767498 | 0.024558304 |
| 8x256 | train_original_v1 | greedy | generation | 3 | distinct_per_story | ref | 5 | 5 | 0.024820798 | 0.025797206 | 0.021662273 |
| 8x256 | train_original_v1 | greedy | generation | 3 | occurrence | ref | 5 | 5 | 0.020637899 | 0.022976049 | 0.017917981 |
| 8x256 | train_original_v1 | greedy | generation | 4 | distinct_global | ref | 5 | 5 | 0.093451474 | 0.095531798 | 0.090839695 |
| 8x256 | train_original_v1 | greedy | generation | 4 | distinct_per_story | ref | 5 | 5 | 0.088083825 | 0.095266053 | 0.084856018 |
| 8x256 | train_original_v1 | greedy | generation | 4 | occurrence | ref | 5 | 5 | 0.080013391 | 0.095759833 | 0.08 |
| 8x256 | train_original_v1 | greedy | generation | 5 | distinct_global | ref | 5 | 5 | 0.21204663 | 0.21625096 | 0.20603088 |
| 8x256 | train_original_v1 | greedy | generation | 5 | distinct_per_story | ref | 5 | 5 | 0.20685196 | 0.21881057 | 0.2002799 |
| 8x256 | train_original_v1 | greedy | generation | 5 | occurrence | ref | 5 | 5 | 0.19760749 | 0.21236291 | 0.19754045 |
| 8x256 | train_original_v1 | greedy | original | 2 | distinct_global | ref | 5 | 5 | 0 | 0 | 0 |
| 8x256 | train_original_v1 | greedy | original | 2 | distinct_per_story | ref | 5 | 5 | 0 | 0 | 0 |
| 8x256 | train_original_v1 | greedy | original | 2 | occurrence | ref | 5 | 5 | 0 | 0 | 0 |
| 8x256 | train_original_v1 | greedy | original | 3 | distinct_global | ref | 5 | 5 | 0 | 0 | 0 |
| 8x256 | train_original_v1 | greedy | original | 3 | distinct_per_story | ref | 5 | 5 | 0 | 0 | 0 |
| 8x256 | train_original_v1 | greedy | original | 3 | occurrence | ref | 5 | 5 | 0 | 0 | 0 |
| 8x256 | train_original_v1 | greedy | original | 4 | distinct_global | ref | 5 | 5 | 0 | 0 | 0 |
| 8x256 | train_original_v1 | greedy | original | 4 | distinct_per_story | ref | 5 | 5 | 0 | 0 | 0 |
| 8x256 | train_original_v1 | greedy | original | 4 | occurrence | ref | 5 | 5 | 0 | 0 | 0 |
| 8x256 | train_original_v1 | greedy | original | 5 | distinct_global | ref | 5 | 5 | 0 | 0 | 0 |
| 8x256 | train_original_v1 | greedy | original | 5 | distinct_per_story | ref | 5 | 5 | 0 | 0 | 0 |
| 8x256 | train_original_v1 | greedy | original | 5 | occurrence | ref | 5 | 5 | 0 | 0 | 0 |
| 8x256 | train_original_v1 | temp1 | generation | 2 | distinct_global | ref | 5 | 5 | 0.025133849 | 0.027382256 | 0.027136165 |
| 8x256 | train_original_v1 | temp1 | generation | 2 | distinct_per_story | ref | 5 | 5 | 0.01813648 | 0.02167861 | 0.020004277 |
| 8x256 | train_original_v1 | temp1 | generation | 2 | occurrence | ref | 5 | 5 | 0.015907177 | 0.017754464 | 0.017250231 |
| 8x256 | train_original_v1 | temp1 | generation | 3 | distinct_global | ref | 5 | 5 | 0.11220226 | 0.11886563 | 0.12134419 |
| 8x256 | train_original_v1 | temp1 | generation | 3 | distinct_per_story | ref | 5 | 5 | 0.10637876 | 0.1143799 | 0.1188698 |
| 8x256 | train_original_v1 | temp1 | generation | 3 | occurrence | ref | 5 | 5 | 0.10191745 | 0.10944665 | 0.11007366 |
| 8x256 | train_original_v1 | temp1 | generation | 4 | distinct_global | ref | 5 | 5 | 0.31806219 | 0.3269392 | 0.32186627 |
| 8x256 | train_original_v1 | temp1 | generation | 4 | distinct_per_story | ref | 5 | 5 | 0.32058975 | 0.32637432 | 0.32724382 |
| 8x256 | train_original_v1 | temp1 | generation | 4 | occurrence | ref | 5 | 5 | 0.31190998 | 0.32152785 | 0.31428871 |
| 8x256 | train_original_v1 | temp1 | generation | 5 | distinct_global | ref | 5 | 5 | 0.56005817 | 0.56632173 | 0.55480841 |
| 8x256 | train_original_v1 | temp1 | generation | 5 | distinct_per_story | ref | 5 | 5 | 0.56870143 | 0.56592438 | 0.56717794 |
| 8x256 | train_original_v1 | temp1 | generation | 5 | occurrence | ref | 5 | 5 | 0.55675363 | 0.56381983 | 0.55101176 |
| 8x256 | train_original_v1 | temp1 | original | 2 | distinct_global | ref | 5 | 5 | 0 | 0 | 0 |
| 8x256 | train_original_v1 | temp1 | original | 2 | distinct_per_story | ref | 5 | 5 | 0 | 0 | 0 |
| 8x256 | train_original_v1 | temp1 | original | 2 | occurrence | ref | 5 | 5 | 0 | 0 | 0 |
| 8x256 | train_original_v1 | temp1 | original | 3 | distinct_global | ref | 5 | 5 | 0 | 0 | 0 |
| 8x256 | train_original_v1 | temp1 | original | 3 | distinct_per_story | ref | 5 | 5 | 0 | 0 | 0 |
| 8x256 | train_original_v1 | temp1 | original | 3 | occurrence | ref | 5 | 5 | 0 | 0 | 0 |
| 8x256 | train_original_v1 | temp1 | original | 4 | distinct_global | ref | 5 | 5 | 0 | 0 | 0 |
| 8x256 | train_original_v1 | temp1 | original | 4 | distinct_per_story | ref | 5 | 5 | 0 | 0 | 0 |
| 8x256 | train_original_v1 | temp1 | original | 4 | occurrence | ref | 5 | 5 | 0 | 0 | 0 |
| 8x256 | train_original_v1 | temp1 | original | 5 | distinct_global | ref | 5 | 5 | 0 | 0 | 0 |
| 8x256 | train_original_v1 | temp1 | original | 5 | distinct_per_story | ref | 5 | 5 | 0 | 0 | 0 |
| 8x256 | train_original_v1 | temp1 | original | 5 | occurrence | ref | 5 | 5 | 0 | 0 | 0 |
| 8x256 | val | greedy | generation | 2 | distinct_global | ref | 5 | 5 | 0.0034759358 | 0.0047493404 | 0.0024691358 |
| 8x256 | val | greedy | generation | 2 | distinct_per_story | ref | 5 | 5 | 0.0016200556 | 0.0021755781 | 0.0014963558 |
| 8x256 | val | greedy | generation | 2 | occurrence | ref | 5 | 5 | 0.0015352561 | 0.0019398642 | 0.00099458504 |
| 8x256 | val | greedy | generation | 3 | distinct_global | ref | 5 | 5 | 0.022267551 | 0.025297862 | 0.019353724 |
| 8x256 | val | greedy | generation | 3 | distinct_per_story | ref | 5 | 5 | 0.01784868 | 0.020464751 | 0.016914921 |
| 8x256 | val | greedy | generation | 3 | occurrence | ref | 5 | 5 | 0.015301031 | 0.018193703 | 0.013521064 |
| 8x256 | val | greedy | generation | 4 | distinct_global | ref | 5 | 5 | 0.074898197 | 0.09054298 | 0.08081849 |
| 8x256 | val | greedy | generation | 4 | distinct_per_story | ref | 5 | 5 | 0.068029499 | 0.081284876 | 0.076286152 |
| 8x256 | val | greedy | generation | 4 | occurrence | ref | 5 | 5 | 0.065253952 | 0.087454565 | 0.071081478 |
| 8x256 | val | greedy | generation | 5 | distinct_global | ref | 5 | 5 | 0.17606209 | 0.2089339 | 0.19259871 |
| 8x256 | val | greedy | generation | 5 | distinct_per_story | ref | 5 | 5 | 0.17075605 | 0.19352223 | 0.1842224 |
| 8x256 | val | greedy | generation | 5 | occurrence | ref | 5 | 5 | 0.18414786 | 0.21271857 | 0.17979198 |
| 8x256 | val | greedy | original | 2 | distinct_global | ref | 5 | 5 | 0.0065532844 | 0.0065532844 | 0.0065532844 |
| 8x256 | val | greedy | original | 2 | distinct_per_story | ref | 5 | 5 | 0.0047525622 | 0.0047525622 | 0.0047525622 |
| 8x256 | val | greedy | original | 2 | occurrence | ref | 5 | 5 | 0.00402955 | 0.00402955 | 0.00402955 |
| 8x256 | val | greedy | original | 3 | distinct_global | ref | 5 | 5 | 0.045213629 | 0.045213629 | 0.045213629 |
| 8x256 | val | greedy | original | 3 | distinct_per_story | ref | 5 | 5 | 0.043566233 | 0.043566233 | 0.043566233 |
| 8x256 | val | greedy | original | 3 | occurrence | ref | 5 | 5 | 0.040782718 | 0.040782718 | 0.040782718 |
| 8x256 | val | greedy | original | 4 | distinct_global | ref | 5 | 5 | 0.14504586 | 0.14504586 | 0.14504586 |
| 8x256 | val | greedy | original | 4 | distinct_per_story | ref | 5 | 5 | 0.14631691 | 0.14631691 | 0.14631691 |
| 8x256 | val | greedy | original | 4 | occurrence | ref | 5 | 5 | 0.14105448 | 0.14105448 | 0.14105448 |
| 8x256 | val | greedy | original | 5 | distinct_global | ref | 5 | 5 | 0.28139002 | 0.28139002 | 0.28139002 |
| 8x256 | val | greedy | original | 5 | distinct_per_story | ref | 5 | 5 | 0.28888245 | 0.28888245 | 0.28888245 |
| 8x256 | val | greedy | original | 5 | occurrence | ref | 5 | 5 | 0.27946261 | 0.27946261 | 0.27946261 |
| 8x256 | val | temp1 | generation | 2 | distinct_global | ref | 5 | 5 | 0.027401431 | 0.030677727 | 0.024511375 |
| 8x256 | val | temp1 | generation | 2 | distinct_per_story | ref | 5 | 5 | 0.01743167 | 0.021000445 | 0.0159352 |
| 8x256 | val | temp1 | generation | 2 | occurrence | ref | 5 | 5 | 0.016999813 | 0.019396338 | 0.015390806 |
| 8x256 | val | temp1 | generation | 3 | distinct_global | ref | 5 | 5 | 0.10751896 | 0.12658087 | 0.10838768 |
| 8x256 | val | temp1 | generation | 3 | distinct_per_story | ref | 5 | 5 | 0.095585585 | 0.11675247 | 0.097563433 |
| 8x256 | val | temp1 | generation | 3 | occurrence | ref | 5 | 5 | 0.096643409 | 0.11414293 | 0.09805914 |
| 8x256 | val | temp1 | generation | 4 | distinct_global | ref | 5 | 5 | 0.30407125 | 0.32029467 | 0.30212721 |
| 8x256 | val | temp1 | generation | 4 | distinct_per_story | ref | 5 | 5 | 0.29141695 | 0.31416569 | 0.28785803 |
| 8x256 | val | temp1 | generation | 4 | occurrence | ref | 5 | 5 | 0.29621169 | 0.31176174 | 0.29493892 |
| 8x256 | val | temp1 | generation | 5 | distinct_global | ref | 5 | 5 | 0.53937693 | 0.54657619 | 0.53377248 |
| 8x256 | val | temp1 | generation | 5 | distinct_per_story | ref | 5 | 5 | 0.53052227 | 0.54162867 | 0.51635859 |
| 8x256 | val | temp1 | generation | 5 | occurrence | ref | 5 | 5 | 0.5359408 | 0.54237634 | 0.52982056 |
| 8x256 | val | temp1 | original | 2 | distinct_global | ref | 5 | 5 | 0.0065532844 | 0.0065532844 | 0.0065532844 |
| 8x256 | val | temp1 | original | 2 | distinct_per_story | ref | 5 | 5 | 0.0047525622 | 0.0047525622 | 0.0047525622 |
| 8x256 | val | temp1 | original | 2 | occurrence | ref | 5 | 5 | 0.00402955 | 0.00402955 | 0.00402955 |
| 8x256 | val | temp1 | original | 3 | distinct_global | ref | 5 | 5 | 0.045213629 | 0.045213629 | 0.045213629 |
| 8x256 | val | temp1 | original | 3 | distinct_per_story | ref | 5 | 5 | 0.043566233 | 0.043566233 | 0.043566233 |
| 8x256 | val | temp1 | original | 3 | occurrence | ref | 5 | 5 | 0.040782718 | 0.040782718 | 0.040782718 |
| 8x256 | val | temp1 | original | 4 | distinct_global | ref | 5 | 5 | 0.14504586 | 0.14504586 | 0.14504586 |
| 8x256 | val | temp1 | original | 4 | distinct_per_story | ref | 5 | 5 | 0.14631691 | 0.14631691 | 0.14631691 |
| 8x256 | val | temp1 | original | 4 | occurrence | ref | 5 | 5 | 0.14105448 | 0.14105448 | 0.14105448 |
| 8x256 | val | temp1 | original | 5 | distinct_global | ref | 5 | 5 | 0.28139002 | 0.28139002 | 0.28139002 |
| 8x256 | val | temp1 | original | 5 | distinct_per_story | ref | 5 | 5 | 0.28888245 | 0.28888245 | 0.28888245 |
| 8x256 | val | temp1 | original | 5 | occurrence | ref | 5 | 5 | 0.27946261 | 0.27946261 | 0.27946261 |
| 4x368 | train_original_v1 | greedy | generation | 2 | distinct_global | shallow_backbone | 5 | 5 | 0.0045212766 | 0.0028638375 | 0.0042227501 |
| 4x368 | train_original_v1 | greedy | generation | 2 | distinct_per_story | shallow_backbone | 5 | 5 | 0.0027418243 | 0.0021133032 | 0.0025652238 |
| 4x368 | train_original_v1 | greedy | generation | 2 | occurrence | shallow_backbone | 5 | 5 | 0.0021179356 | 0.0013649336 | 0.0019931997 |
| 4x368 | train_original_v1 | greedy | generation | 3 | distinct_global | shallow_backbone | 5 | 5 | 0.024703892 | 0.025632262 | 0.025265285 |
| 4x368 | train_original_v1 | greedy | generation | 3 | distinct_per_story | shallow_backbone | 5 | 5 | 0.020736862 | 0.023744124 | 0.022877949 |
| 4x368 | train_original_v1 | greedy | generation | 3 | occurrence | shallow_backbone | 5 | 5 | 0.017472664 | 0.020354316 | 0.019100724 |
| 4x368 | train_original_v1 | greedy | generation | 4 | distinct_global | shallow_backbone | 5 | 5 | 0.089697145 | 0.09983486 | 0.090420119 |
| 4x368 | train_original_v1 | greedy | generation | 4 | distinct_per_story | shallow_backbone | 5 | 5 | 0.083273309 | 0.098222941 | 0.090064462 |
| 4x368 | train_original_v1 | greedy | generation | 4 | occurrence | shallow_backbone | 5 | 5 | 0.075932049 | 0.090469525 | 0.07996158 |
| 4x368 | train_original_v1 | greedy | generation | 5 | distinct_global | shallow_backbone | 5 | 5 | 0.20293001 | 0.22024234 | 0.20181095 |
| 4x368 | train_original_v1 | greedy | generation | 5 | distinct_per_story | shallow_backbone | 5 | 5 | 0.19508906 | 0.2235846 | 0.20362891 |
| 4x368 | train_original_v1 | greedy | generation | 5 | occurrence | shallow_backbone | 5 | 5 | 0.1981317 | 0.21059415 | 0.18896585 |
| 4x368 | train_original_v1 | greedy | original | 2 | distinct_global | shallow_backbone | 5 | 5 | 0 | 0 | 0 |
| 4x368 | train_original_v1 | greedy | original | 2 | distinct_per_story | shallow_backbone | 5 | 5 | 0 | 0 | 0 |
| 4x368 | train_original_v1 | greedy | original | 2 | occurrence | shallow_backbone | 5 | 5 | 0 | 0 | 0 |
| 4x368 | train_original_v1 | greedy | original | 3 | distinct_global | shallow_backbone | 5 | 5 | 0 | 0 | 0 |
| 4x368 | train_original_v1 | greedy | original | 3 | distinct_per_story | shallow_backbone | 5 | 5 | 0 | 0 | 0 |
| 4x368 | train_original_v1 | greedy | original | 3 | occurrence | shallow_backbone | 5 | 5 | 0 | 0 | 0 |
| 4x368 | train_original_v1 | greedy | original | 4 | distinct_global | shallow_backbone | 5 | 5 | 0 | 0 | 0 |
| 4x368 | train_original_v1 | greedy | original | 4 | distinct_per_story | shallow_backbone | 5 | 5 | 0 | 0 | 0 |
| 4x368 | train_original_v1 | greedy | original | 4 | occurrence | shallow_backbone | 5 | 5 | 0 | 0 | 0 |
| 4x368 | train_original_v1 | greedy | original | 5 | distinct_global | shallow_backbone | 5 | 5 | 0 | 0 | 0 |
| 4x368 | train_original_v1 | greedy | original | 5 | distinct_per_story | shallow_backbone | 5 | 5 | 0 | 0 | 0 |
| 4x368 | train_original_v1 | greedy | original | 5 | occurrence | shallow_backbone | 5 | 5 | 0 | 0 | 0 |
| 4x368 | train_original_v1 | temp1 | generation | 2 | distinct_global | shallow_backbone | 5 | 5 | 0.02467132 | 0.034667074 | 0.03034659 |
| 4x368 | train_original_v1 | temp1 | generation | 2 | distinct_per_story | shallow_backbone | 5 | 5 | 0.016627856 | 0.022883063 | 0.020776644 |
| 4x368 | train_original_v1 | temp1 | generation | 2 | occurrence | shallow_backbone | 5 | 5 | 0.015700857 | 0.022011971 | 0.019386927 |
| 4x368 | train_original_v1 | temp1 | generation | 3 | distinct_global | shallow_backbone | 5 | 5 | 0.10751088 | 0.13023455 | 0.12008118 |
| 4x368 | train_original_v1 | temp1 | generation | 3 | distinct_per_story | shallow_backbone | 5 | 5 | 0.099082286 | 0.12223717 | 0.11251934 |
| 4x368 | train_original_v1 | temp1 | generation | 3 | occurrence | shallow_backbone | 5 | 5 | 0.098006471 | 0.1187366 | 0.10920837 |
| 4x368 | train_original_v1 | temp1 | generation | 4 | distinct_global | shallow_backbone | 5 | 5 | 0.30120872 | 0.32970905 | 0.31601823 |
| 4x368 | train_original_v1 | temp1 | generation | 4 | distinct_per_story | shallow_backbone | 5 | 5 | 0.29063372 | 0.32725114 | 0.31048524 |
| 4x368 | train_original_v1 | temp1 | generation | 4 | occurrence | shallow_backbone | 5 | 5 | 0.29437823 | 0.32260287 | 0.30905512 |
| 4x368 | train_original_v1 | temp1 | generation | 5 | distinct_global | shallow_backbone | 5 | 5 | 0.53758713 | 0.568755 | 0.53615855 |
| 4x368 | train_original_v1 | temp1 | generation | 5 | distinct_per_story | shallow_backbone | 5 | 5 | 0.52616671 | 0.57348088 | 0.53629464 |
| 4x368 | train_original_v1 | temp1 | generation | 5 | occurrence | shallow_backbone | 5 | 5 | 0.534378 | 0.56522171 | 0.53266332 |
| 4x368 | train_original_v1 | temp1 | original | 2 | distinct_global | shallow_backbone | 5 | 5 | 0 | 0 | 0 |
| 4x368 | train_original_v1 | temp1 | original | 2 | distinct_per_story | shallow_backbone | 5 | 5 | 0 | 0 | 0 |
| 4x368 | train_original_v1 | temp1 | original | 2 | occurrence | shallow_backbone | 5 | 5 | 0 | 0 | 0 |
| 4x368 | train_original_v1 | temp1 | original | 3 | distinct_global | shallow_backbone | 5 | 5 | 0 | 0 | 0 |
| 4x368 | train_original_v1 | temp1 | original | 3 | distinct_per_story | shallow_backbone | 5 | 5 | 0 | 0 | 0 |
| 4x368 | train_original_v1 | temp1 | original | 3 | occurrence | shallow_backbone | 5 | 5 | 0 | 0 | 0 |
| 4x368 | train_original_v1 | temp1 | original | 4 | distinct_global | shallow_backbone | 5 | 5 | 0 | 0 | 0 |
| 4x368 | train_original_v1 | temp1 | original | 4 | distinct_per_story | shallow_backbone | 5 | 5 | 0 | 0 | 0 |
| 4x368 | train_original_v1 | temp1 | original | 4 | occurrence | shallow_backbone | 5 | 5 | 0 | 0 | 0 |
| 4x368 | train_original_v1 | temp1 | original | 5 | distinct_global | shallow_backbone | 5 | 5 | 0 | 0 | 0 |
| 4x368 | train_original_v1 | temp1 | original | 5 | distinct_per_story | shallow_backbone | 5 | 5 | 0 | 0 | 0 |
| 4x368 | train_original_v1 | temp1 | original | 5 | occurrence | shallow_backbone | 5 | 5 | 0 | 0 | 0 |
| 4x368 | val | greedy | generation | 2 | distinct_global | shallow_backbone | 5 | 5 | 0.0049816466 | 0.004491018 | 0.0038472108 |
| 4x368 | val | greedy | generation | 2 | distinct_per_story | shallow_backbone | 5 | 5 | 0.0029470301 | 0.0027591566 | 0.0020539212 |
| 4x368 | val | greedy | generation | 2 | occurrence | shallow_backbone | 5 | 5 | 0.0025502072 | 0.0029399412 | 0.0017241379 |
| 4x368 | val | greedy | generation | 3 | distinct_global | shallow_backbone | 5 | 5 | 0.021867807 | 0.025933448 | 0.020707965 |
| 4x368 | val | greedy | generation | 3 | distinct_per_story | shallow_backbone | 5 | 5 | 0.018332636 | 0.023593055 | 0.017691727 |
| 4x368 | val | greedy | generation | 3 | occurrence | shallow_backbone | 5 | 5 | 0.016969176 | 0.020055178 | 0.014302326 |
| 4x368 | val | greedy | generation | 4 | distinct_global | shallow_backbone | 5 | 5 | 0.078706957 | 0.088156842 | 0.082268856 |
| 4x368 | val | greedy | generation | 4 | distinct_per_story | shallow_backbone | 5 | 5 | 0.070435585 | 0.087962927 | 0.074559498 |
| 4x368 | val | greedy | generation | 4 | occurrence | shallow_backbone | 5 | 5 | 0.076864618 | 0.085692836 | 0.070470588 |
| 4x368 | val | greedy | generation | 5 | distinct_global | shallow_backbone | 5 | 5 | 0.1926871 | 0.21073708 | 0.19717506 |
| 4x368 | val | greedy | generation | 5 | distinct_per_story | shallow_backbone | 5 | 5 | 0.17797134 | 0.21449754 | 0.1842055 |
| 4x368 | val | greedy | generation | 5 | occurrence | shallow_backbone | 5 | 5 | 0.19909999 | 0.21335646 | 0.19297619 |
| 4x368 | val | greedy | original | 2 | distinct_global | shallow_backbone | 5 | 5 | 0.0065532844 | 0.0065532844 | 0.0065532844 |
| 4x368 | val | greedy | original | 2 | distinct_per_story | shallow_backbone | 5 | 5 | 0.0047525622 | 0.0047525622 | 0.0047525622 |
| 4x368 | val | greedy | original | 2 | occurrence | shallow_backbone | 5 | 5 | 0.00402955 | 0.00402955 | 0.00402955 |
| 4x368 | val | greedy | original | 3 | distinct_global | shallow_backbone | 5 | 5 | 0.045213629 | 0.045213629 | 0.045213629 |
| 4x368 | val | greedy | original | 3 | distinct_per_story | shallow_backbone | 5 | 5 | 0.043566233 | 0.043566233 | 0.043566233 |
| 4x368 | val | greedy | original | 3 | occurrence | shallow_backbone | 5 | 5 | 0.040782718 | 0.040782718 | 0.040782718 |
| 4x368 | val | greedy | original | 4 | distinct_global | shallow_backbone | 5 | 5 | 0.14504586 | 0.14504586 | 0.14504586 |
| 4x368 | val | greedy | original | 4 | distinct_per_story | shallow_backbone | 5 | 5 | 0.14631691 | 0.14631691 | 0.14631691 |
| 4x368 | val | greedy | original | 4 | occurrence | shallow_backbone | 5 | 5 | 0.14105448 | 0.14105448 | 0.14105448 |
| 4x368 | val | greedy | original | 5 | distinct_global | shallow_backbone | 5 | 5 | 0.28139002 | 0.28139002 | 0.28139002 |
| 4x368 | val | greedy | original | 5 | distinct_per_story | shallow_backbone | 5 | 5 | 0.28888245 | 0.28888245 | 0.28888245 |
| 4x368 | val | greedy | original | 5 | occurrence | shallow_backbone | 5 | 5 | 0.27946261 | 0.27946261 | 0.27946261 |
| 4x368 | val | temp1 | generation | 2 | distinct_global | shallow_backbone | 5 | 5 | 0.027048034 | 0.027382083 | 0.026560883 |
| 4x368 | val | temp1 | generation | 2 | distinct_per_story | shallow_backbone | 5 | 5 | 0.019550914 | 0.017968744 | 0.018230915 |
| 4x368 | val | temp1 | generation | 2 | occurrence | shallow_backbone | 5 | 5 | 0.016791403 | 0.01734162 | 0.016543921 |
| 4x368 | val | temp1 | generation | 3 | distinct_global | shallow_backbone | 5 | 5 | 0.1130799 | 0.12369279 | 0.10631109 |
| 4x368 | val | temp1 | generation | 3 | distinct_per_story | shallow_backbone | 5 | 5 | 0.10630293 | 0.11057857 | 0.098366915 |
| 4x368 | val | temp1 | generation | 3 | occurrence | shallow_backbone | 5 | 5 | 0.10230575 | 0.11148238 | 0.095371669 |
| 4x368 | val | temp1 | generation | 4 | distinct_global | shallow_backbone | 5 | 5 | 0.30021015 | 0.32503414 | 0.28449342 |
| 4x368 | val | temp1 | generation | 4 | distinct_per_story | shallow_backbone | 5 | 5 | 0.29754222 | 0.31391074 | 0.27963617 |
| 4x368 | val | temp1 | generation | 4 | occurrence | shallow_backbone | 5 | 5 | 0.29387595 | 0.31679624 | 0.27712946 |
| 4x368 | val | temp1 | generation | 5 | distinct_global | shallow_backbone | 5 | 5 | 0.52886813 | 0.54434601 | 0.50802318 |
| 4x368 | val | temp1 | generation | 5 | distinct_per_story | shallow_backbone | 5 | 5 | 0.52668186 | 0.5358486 | 0.5045152 |
| 4x368 | val | temp1 | generation | 5 | occurrence | shallow_backbone | 5 | 5 | 0.5260818 | 0.53999587 | 0.50413497 |
| 4x368 | val | temp1 | original | 2 | distinct_global | shallow_backbone | 5 | 5 | 0.0065532844 | 0.0065532844 | 0.0065532844 |
| 4x368 | val | temp1 | original | 2 | distinct_per_story | shallow_backbone | 5 | 5 | 0.0047525622 | 0.0047525622 | 0.0047525622 |
| 4x368 | val | temp1 | original | 2 | occurrence | shallow_backbone | 5 | 5 | 0.00402955 | 0.00402955 | 0.00402955 |
| 4x368 | val | temp1 | original | 3 | distinct_global | shallow_backbone | 5 | 5 | 0.045213629 | 0.045213629 | 0.045213629 |
| 4x368 | val | temp1 | original | 3 | distinct_per_story | shallow_backbone | 5 | 5 | 0.043566233 | 0.043566233 | 0.043566233 |
| 4x368 | val | temp1 | original | 3 | occurrence | shallow_backbone | 5 | 5 | 0.040782718 | 0.040782718 | 0.040782718 |
| 4x368 | val | temp1 | original | 4 | distinct_global | shallow_backbone | 5 | 5 | 0.14504586 | 0.14504586 | 0.14504586 |
| 4x368 | val | temp1 | original | 4 | distinct_per_story | shallow_backbone | 5 | 5 | 0.14631691 | 0.14631691 | 0.14631691 |
| 4x368 | val | temp1 | original | 4 | occurrence | shallow_backbone | 5 | 5 | 0.14105448 | 0.14105448 | 0.14105448 |
| 4x368 | val | temp1 | original | 5 | distinct_global | shallow_backbone | 5 | 5 | 0.28139002 | 0.28139002 | 0.28139002 |
| 4x368 | val | temp1 | original | 5 | distinct_per_story | shallow_backbone | 5 | 5 | 0.28888245 | 0.28888245 | 0.28888245 |
| 4x368 | val | temp1 | original | 5 | occurrence | shallow_backbone | 5 | 5 | 0.27946261 | 0.27946261 | 0.27946261 |

| configuration | track | decoding | role | k | estimator | seed_664 | seed_665 | status | mean | sd |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 14x192 | train_original_v1 | greedy | generation | 2 | distinct_global | 0.001980198 | 0.0027262814 | complete | 0.0028528694 | 0.00091670864 |
| 14x192 | train_original_v1 | greedy | generation | 2 | distinct_per_story | 0.0014149319 | 0.0016700592 | complete | 0.0018619055 | 0.00051762121 |
| 14x192 | train_original_v1 | greedy | generation | 2 | occurrence | 0.00088300221 | 0.0011946134 | complete | 0.0012100952 | 0.00038809244 |
| 14x192 | train_original_v1 | greedy | generation | 3 | distinct_global | 0.024673951 | 0.02543235 | complete | 0.025110593 | 0.0013086193 |
| 14x192 | train_original_v1 | greedy | generation | 3 | distinct_per_story | 0.022607229 | 0.022184249 | complete | 0.022150655 | 0.001790589 |
| 14x192 | train_original_v1 | greedy | generation | 3 | occurrence | 0.018080357 | 0.017676768 | complete | 0.018136624 | 0.0010153284 |
| 14x192 | train_original_v1 | greedy | generation | 4 | distinct_global | 0.084675632 | 0.086746303 | complete | 0.088423869 | 0.0033454579 |
| 14x192 | train_original_v1 | greedy | generation | 4 | distinct_per_story | 0.082336998 | 0.080719564 | complete | 0.084040356 | 0.0038627851 |
| 14x192 | train_original_v1 | greedy | generation | 4 | occurrence | 0.085440181 | 0.075488455 | complete | 0.079625837 | 0.0037572165 |
| 14x192 | train_original_v1 | greedy | generation | 5 | distinct_global | 0.1923971 | 0.20181914 | complete | 0.20225504 | 0.0059115442 |
| 14x192 | train_original_v1 | greedy | generation | 5 | distinct_per_story | 0.1893047 | 0.19469136 | complete | 0.19749417 | 0.0054499406 |
| 14x192 | train_original_v1 | greedy | generation | 5 | occurrence | 0.20205479 | 0.19387068 | complete | 0.19812766 | 0.0049947475 |
| 14x192 | train_original_v1 | greedy | original | 2 | distinct_global | 0 | 0 | complete | 0 | 0 |
| 14x192 | train_original_v1 | greedy | original | 2 | distinct_per_story | 0 | 0 | complete | 0 | 0 |
| 14x192 | train_original_v1 | greedy | original | 2 | occurrence | 0 | 0 | complete | 0 | 0 |
| 14x192 | train_original_v1 | greedy | original | 3 | distinct_global | 0 | 0 | complete | 0 | 0 |
| 14x192 | train_original_v1 | greedy | original | 3 | distinct_per_story | 0 | 0 | complete | 0 | 0 |
| 14x192 | train_original_v1 | greedy | original | 3 | occurrence | 0 | 0 | complete | 0 | 0 |
| 14x192 | train_original_v1 | greedy | original | 4 | distinct_global | 0 | 0 | complete | 0 | 0 |
| 14x192 | train_original_v1 | greedy | original | 4 | distinct_per_story | 0 | 0 | complete | 0 | 0 |
| 14x192 | train_original_v1 | greedy | original | 4 | occurrence | 0 | 0 | complete | 0 | 0 |
| 14x192 | train_original_v1 | greedy | original | 5 | distinct_global | 0 | 0 | complete | 0 | 0 |
| 14x192 | train_original_v1 | greedy | original | 5 | distinct_per_story | 0 | 0 | complete | 0 | 0 |
| 14x192 | train_original_v1 | greedy | original | 5 | occurrence | 0 | 0 | complete | 0 | 0 |
| 14x192 | train_original_v1 | temp1 | generation | 2 | distinct_global | 0.030241644 | 0.027250996 | complete | 0.03024177 | 0.0023664634 |
| 14x192 | train_original_v1 | temp1 | generation | 2 | distinct_per_story | 0.022519984 | 0.019476821 | complete | 0.022039418 | 0.0020984563 |
| 14x192 | train_original_v1 | temp1 | generation | 2 | occurrence | 0.019609665 | 0.01739042 | complete | 0.01939133 | 0.0017011753 |
| 14x192 | train_original_v1 | temp1 | generation | 3 | distinct_global | 0.12548698 | 0.11986532 | complete | 0.12426599 | 0.0048951807 |
| 14x192 | train_original_v1 | temp1 | generation | 3 | distinct_per_story | 0.12274532 | 0.11112951 | complete | 0.11807174 | 0.0043519911 |
| 14x192 | train_original_v1 | temp1 | generation | 3 | occurrence | 0.11510319 | 0.10972979 | complete | 0.11347462 | 0.0051566927 |
| 14x192 | train_original_v1 | temp1 | generation | 4 | distinct_global | 0.33823387 | 0.31993654 | complete | 0.33147321 | 0.0092953718 |
| 14x192 | train_original_v1 | temp1 | generation | 4 | distinct_per_story | 0.33694898 | 0.31202809 | complete | 0.32877165 | 0.0099737447 |
| 14x192 | train_original_v1 | temp1 | generation | 4 | occurrence | 0.3313447 | 0.31402471 | complete | 0.32491893 | 0.0093559107 |
| 14x192 | train_original_v1 | temp1 | generation | 5 | distinct_global | 0.58341351 | 0.56198695 | complete | 0.56967399 | 0.010408734 |
| 14x192 | train_original_v1 | temp1 | generation | 5 | distinct_per_story | 0.58487536 | 0.55502375 | complete | 0.56932174 | 0.010880633 |
| 14x192 | train_original_v1 | temp1 | generation | 5 | occurrence | 0.57992352 | 0.56015945 | complete | 0.56697744 | 0.010090091 |
| 14x192 | train_original_v1 | temp1 | original | 2 | distinct_global | 0 | 0 | complete | 0 | 0 |
| 14x192 | train_original_v1 | temp1 | original | 2 | distinct_per_story | 0 | 0 | complete | 0 | 0 |
| 14x192 | train_original_v1 | temp1 | original | 2 | occurrence | 0 | 0 | complete | 0 | 0 |
| 14x192 | train_original_v1 | temp1 | original | 3 | distinct_global | 0 | 0 | complete | 0 | 0 |
| 14x192 | train_original_v1 | temp1 | original | 3 | distinct_per_story | 0 | 0 | complete | 0 | 0 |
| 14x192 | train_original_v1 | temp1 | original | 3 | occurrence | 0 | 0 | complete | 0 | 0 |
| 14x192 | train_original_v1 | temp1 | original | 4 | distinct_global | 0 | 0 | complete | 0 | 0 |
| 14x192 | train_original_v1 | temp1 | original | 4 | distinct_per_story | 0 | 0 | complete | 0 | 0 |
| 14x192 | train_original_v1 | temp1 | original | 4 | occurrence | 0 | 0 | complete | 0 | 0 |
| 14x192 | train_original_v1 | temp1 | original | 5 | distinct_global | 0 | 0 | complete | 0 | 0 |
| 14x192 | train_original_v1 | temp1 | original | 5 | distinct_per_story | 0 | 0 | complete | 0 | 0 |
| 14x192 | train_original_v1 | temp1 | original | 5 | occurrence | 0 | 0 | complete | 0 | 0 |
| 14x192 | val | greedy | generation | 2 | distinct_global | 0.0038493264 | 0.0060723158 | complete | 0.0046577945 | 0.001563952 |
| 14x192 | val | greedy | generation | 2 | distinct_per_story | 0.0024345758 | 0.0043767403 | complete | 0.0031450461 | 0.0011994675 |
| 14x192 | val | greedy | generation | 2 | occurrence | 0.002199736 | 0.0026411357 | complete | 0.0021745074 | 0.00065955786 |
| 14x192 | val | greedy | generation | 3 | distinct_global | 0.021494193 | 0.024610052 | complete | 0.023050594 | 0.001857258 |
| 14x192 | val | greedy | generation | 3 | distinct_per_story | 0.019116141 | 0.0214957 | complete | 0.019897213 | 0.0010102989 |
| 14x192 | val | greedy | generation | 3 | occurrence | 0.016347865 | 0.025369979 | complete | 0.019026187 | 0.0038296434 |
| 14x192 | val | greedy | generation | 4 | distinct_global | 0.080981232 | 0.078092707 | complete | 0.080309232 | 0.0037842804 |
| 14x192 | val | greedy | generation | 4 | distinct_per_story | 0.074177108 | 0.074506282 | complete | 0.075070622 | 0.0022972675 |
| 14x192 | val | greedy | generation | 4 | occurrence | 0.075123707 | 0.077416451 | complete | 0.076773422 | 0.0049283302 |
| 14x192 | val | greedy | generation | 5 | distinct_global | 0.19335722 | 0.18424309 | complete | 0.18710068 | 0.0051335674 |
| 14x192 | val | greedy | generation | 5 | distinct_per_story | 0.18275022 | 0.18357714 | complete | 0.18278305 | 0.0024890965 |
| 14x192 | val | greedy | generation | 5 | occurrence | 0.19699727 | 0.19153295 | complete | 0.19193356 | 0.0060740484 |
| 14x192 | val | greedy | original | 2 | distinct_global | 0.0065532844 | 0.0065532844 | complete | 0.0065532844 | 0 |
| 14x192 | val | greedy | original | 2 | distinct_per_story | 0.0047525622 | 0.0047525622 | complete | 0.0047525622 | 0 |
| 14x192 | val | greedy | original | 2 | occurrence | 0.00402955 | 0.00402955 | complete | 0.00402955 | 0 |
| 14x192 | val | greedy | original | 3 | distinct_global | 0.045213629 | 0.045213629 | complete | 0.045213629 | 0 |
| 14x192 | val | greedy | original | 3 | distinct_per_story | 0.043566233 | 0.043566233 | complete | 0.043566233 | 0 |
| 14x192 | val | greedy | original | 3 | occurrence | 0.040782718 | 0.040782718 | complete | 0.040782718 | 0 |
| 14x192 | val | greedy | original | 4 | distinct_global | 0.14504586 | 0.14504586 | complete | 0.14504586 | 0 |
| 14x192 | val | greedy | original | 4 | distinct_per_story | 0.14631691 | 0.14631691 | complete | 0.14631691 | 0 |
| 14x192 | val | greedy | original | 4 | occurrence | 0.14105448 | 0.14105448 | complete | 0.14105448 | 0 |
| 14x192 | val | greedy | original | 5 | distinct_global | 0.28139002 | 0.28139002 | complete | 0.28139002 | 0 |
| 14x192 | val | greedy | original | 5 | distinct_per_story | 0.28888245 | 0.28888245 | complete | 0.28888245 | 0 |
| 14x192 | val | greedy | original | 5 | occurrence | 0.27946261 | 0.27946261 | complete | 0.27946261 | 0 |
| 14x192 | val | temp1 | generation | 2 | distinct_global | 0.029990628 | 0.027571751 | complete | 0.030012303 | 0.0030116057 |
| 14x192 | val | temp1 | generation | 2 | distinct_per_story | 0.019411001 | 0.018058416 | complete | 0.020578544 | 0.0025344816 |
| 14x192 | val | temp1 | generation | 2 | occurrence | 0.018547141 | 0.01720495 | complete | 0.018764145 | 0.0020992665 |
| 14x192 | val | temp1 | generation | 3 | distinct_global | 0.11915812 | 0.11909835 | complete | 0.11920191 | 0.0042466234 |
| 14x192 | val | temp1 | generation | 3 | distinct_per_story | 0.11038371 | 0.11070554 | complete | 0.110646 | 0.0050223313 |
| 14x192 | val | temp1 | generation | 3 | occurrence | 0.10768631 | 0.10803943 | complete | 0.10786981 | 0.0041760944 |
| 14x192 | val | temp1 | generation | 4 | distinct_global | 0.31287787 | 0.31203363 | complete | 0.31552777 | 0.0041069041 |
| 14x192 | val | temp1 | generation | 4 | distinct_per_story | 0.30712156 | 0.30599934 | complete | 0.30868835 | 0.0060888234 |
| 14x192 | val | temp1 | generation | 4 | occurrence | 0.30585106 | 0.3051648 | complete | 0.30807595 | 0.0041237224 |
| 14x192 | val | temp1 | generation | 5 | distinct_global | 0.54481652 | 0.53927193 | complete | 0.54560832 | 0.0039139252 |
| 14x192 | val | temp1 | generation | 5 | distinct_per_story | 0.53936226 | 0.53825338 | complete | 0.5403798 | 0.0067119141 |
| 14x192 | val | temp1 | generation | 5 | occurrence | 0.54068842 | 0.53657018 | complete | 0.5418276 | 0.0033400885 |
| 14x192 | val | temp1 | original | 2 | distinct_global | 0.0065532844 | 0.0065532844 | complete | 0.0065532844 | 0 |
| 14x192 | val | temp1 | original | 2 | distinct_per_story | 0.0047525622 | 0.0047525622 | complete | 0.0047525622 | 0 |
| 14x192 | val | temp1 | original | 2 | occurrence | 0.00402955 | 0.00402955 | complete | 0.00402955 | 0 |
| 14x192 | val | temp1 | original | 3 | distinct_global | 0.045213629 | 0.045213629 | complete | 0.045213629 | 0 |
| 14x192 | val | temp1 | original | 3 | distinct_per_story | 0.043566233 | 0.043566233 | complete | 0.043566233 | 0 |
| 14x192 | val | temp1 | original | 3 | occurrence | 0.040782718 | 0.040782718 | complete | 0.040782718 | 0 |
| 14x192 | val | temp1 | original | 4 | distinct_global | 0.14504586 | 0.14504586 | complete | 0.14504586 | 0 |
| 14x192 | val | temp1 | original | 4 | distinct_per_story | 0.14631691 | 0.14631691 | complete | 0.14631691 | 0 |
| 14x192 | val | temp1 | original | 4 | occurrence | 0.14105448 | 0.14105448 | complete | 0.14105448 | 0 |
| 14x192 | val | temp1 | original | 5 | distinct_global | 0.28139002 | 0.28139002 | complete | 0.28139002 | 0 |
| 14x192 | val | temp1 | original | 5 | distinct_per_story | 0.28888245 | 0.28888245 | complete | 0.28888245 | 0 |
| 14x192 | val | temp1 | original | 5 | occurrence | 0.27946261 | 0.27946261 | complete | 0.27946261 | 0 |
| 8x256 | train_original_v1 | greedy | generation | 2 | distinct_global | 0.0029745809 | 0.0045785079 | complete | 0.0036006276 | 0.00082913908 |
| 8x256 | train_original_v1 | greedy | generation | 2 | distinct_per_story | 0.0025707302 | 0.0027540165 | complete | 0.0023200946 | 0.00046500816 |
| 8x256 | train_original_v1 | greedy | generation | 2 | occurrence | 0.0014282314 | 0.0021131721 | complete | 0.0016209284 | 0.00039103892 |
| 8x256 | train_original_v1 | greedy | generation | 3 | distinct_global | 0.028119508 | 0.028234887 | complete | 0.027494881 | 0.0016978602 |
| 8x256 | train_original_v1 | greedy | generation | 3 | distinct_per_story | 0.0280074 | 0.023191012 | complete | 0.024695738 | 0.0024321849 |
| 8x256 | train_original_v1 | greedy | generation | 3 | occurrence | 0.020115635 | 0.019838441 | complete | 0.020297201 | 0.0018163434 |
| 8x256 | train_original_v1 | greedy | generation | 4 | distinct_global | 0.097112462 | 0.096176645 | complete | 0.094622415 | 0.0025061433 |
| 8x256 | train_original_v1 | greedy | generation | 4 | distinct_per_story | 0.098993173 | 0.088411713 | complete | 0.091122156 | 0.0058087698 |
| 8x256 | train_original_v1 | greedy | generation | 4 | occurrence | 0.098512558 | 0.082832412 | complete | 0.087423639 | 0.0089938565 |
| 8x256 | train_original_v1 | greedy | generation | 5 | distinct_global | 0.20809414 | 0.21848157 | complete | 0.21218084 | 0.0052632288 |
| 8x256 | train_original_v1 | greedy | generation | 5 | distinct_per_story | 0.20955789 | 0.20555314 | complete | 0.20821069 | 0.0068186968 |
| 8x256 | train_original_v1 | greedy | generation | 5 | occurrence | 0.21686003 | 0.2090533 | complete | 0.20668484 | 0.0087664517 |
| 8x256 | train_original_v1 | greedy | original | 2 | distinct_global | 0 | 0 | complete | 0 | 0 |
| 8x256 | train_original_v1 | greedy | original | 2 | distinct_per_story | 0 | 0 | complete | 0 | 0 |
| 8x256 | train_original_v1 | greedy | original | 2 | occurrence | 0 | 0 | complete | 0 | 0 |
| 8x256 | train_original_v1 | greedy | original | 3 | distinct_global | 0 | 0 | complete | 0 | 0 |
| 8x256 | train_original_v1 | greedy | original | 3 | distinct_per_story | 0 | 0 | complete | 0 | 0 |
| 8x256 | train_original_v1 | greedy | original | 3 | occurrence | 0 | 0 | complete | 0 | 0 |
| 8x256 | train_original_v1 | greedy | original | 4 | distinct_global | 0 | 0 | complete | 0 | 0 |
| 8x256 | train_original_v1 | greedy | original | 4 | distinct_per_story | 0 | 0 | complete | 0 | 0 |
| 8x256 | train_original_v1 | greedy | original | 4 | occurrence | 0 | 0 | complete | 0 | 0 |
| 8x256 | train_original_v1 | greedy | original | 5 | distinct_global | 0 | 0 | complete | 0 | 0 |
| 8x256 | train_original_v1 | greedy | original | 5 | distinct_per_story | 0 | 0 | complete | 0 | 0 |
| 8x256 | train_original_v1 | greedy | original | 5 | occurrence | 0 | 0 | complete | 0 | 0 |
| 8x256 | train_original_v1 | temp1 | generation | 2 | distinct_global | 0.03047968 | 0.027791729 | complete | 0.027584736 | 0.0019152421 |
| 8x256 | train_original_v1 | temp1 | generation | 2 | distinct_per_story | 0.021681333 | 0.017929608 | complete | 0.019886062 | 0.0018261265 |
| 8x256 | train_original_v1 | temp1 | generation | 2 | occurrence | 0.019641516 | 0.017862908 | complete | 0.017683259 | 0.0013429532 |
| 8x256 | train_original_v1 | temp1 | generation | 3 | distinct_global | 0.11977186 | 0.11451382 | complete | 0.11733955 | 0.003829449 |
| 8x256 | train_original_v1 | temp1 | generation | 3 | distinct_per_story | 0.11319677 | 0.10906814 | complete | 0.11237867 | 0.0048416818 |
| 8x256 | train_original_v1 | temp1 | generation | 3 | occurrence | 0.10958012 | 0.10464484 | complete | 0.10713254 | 0.0036531435 |
| 8x256 | train_original_v1 | temp1 | generation | 4 | distinct_global | 0.31541821 | 0.30532465 | complete | 0.3175221 | 0.008078514 |
| 8x256 | train_original_v1 | temp1 | generation | 4 | distinct_per_story | 0.3126977 | 0.30682232 | complete | 0.31874558 | 0.0088396811 |
| 8x256 | train_original_v1 | temp1 | generation | 4 | occurrence | 0.30920259 | 0.29891125 | complete | 0.31116808 | 0.0082417625 |
| 8x256 | train_original_v1 | temp1 | generation | 5 | distinct_global | 0.54078449 | 0.5386938 | complete | 0.55213332 | 0.012048723 |
| 8x256 | train_original_v1 | temp1 | generation | 5 | distinct_per_story | 0.54157979 | 0.54256099 | complete | 0.5571889 | 0.013840593 |
| 8x256 | train_original_v1 | temp1 | generation | 5 | occurrence | 0.53876012 | 0.53563883 | complete | 0.54919683 | 0.011905625 |
| 8x256 | train_original_v1 | temp1 | original | 2 | distinct_global | 0 | 0 | complete | 0 | 0 |
| 8x256 | train_original_v1 | temp1 | original | 2 | distinct_per_story | 0 | 0 | complete | 0 | 0 |
| 8x256 | train_original_v1 | temp1 | original | 2 | occurrence | 0 | 0 | complete | 0 | 0 |
| 8x256 | train_original_v1 | temp1 | original | 3 | distinct_global | 0 | 0 | complete | 0 | 0 |
| 8x256 | train_original_v1 | temp1 | original | 3 | distinct_per_story | 0 | 0 | complete | 0 | 0 |
| 8x256 | train_original_v1 | temp1 | original | 3 | occurrence | 0 | 0 | complete | 0 | 0 |
| 8x256 | train_original_v1 | temp1 | original | 4 | distinct_global | 0 | 0 | complete | 0 | 0 |
| 8x256 | train_original_v1 | temp1 | original | 4 | distinct_per_story | 0 | 0 | complete | 0 | 0 |
| 8x256 | train_original_v1 | temp1 | original | 4 | occurrence | 0 | 0 | complete | 0 | 0 |
| 8x256 | train_original_v1 | temp1 | original | 5 | distinct_global | 0 | 0 | complete | 0 | 0 |
| 8x256 | train_original_v1 | temp1 | original | 5 | distinct_per_story | 0 | 0 | complete | 0 | 0 |
| 8x256 | train_original_v1 | temp1 | original | 5 | occurrence | 0 | 0 | complete | 0 | 0 |
| 8x256 | val | greedy | generation | 2 | distinct_global | 0.0041972718 | 0.0042253521 | complete | 0.0038234072 | 0.00088225195 |
| 8x256 | val | greedy | generation | 2 | distinct_per_story | 0.0025835352 | 0.0020840078 | complete | 0.0019919065 | 0.00044047874 |
| 8x256 | val | greedy | generation | 2 | occurrence | 0.0018350728 | 0.0020054264 | complete | 0.0016620409 | 0.00041431003 |
| 8x256 | val | greedy | generation | 3 | distinct_global | 0.024361755 | 0.021855966 | complete | 0.022627371 | 0.0023227631 |
| 8x256 | val | greedy | generation | 3 | distinct_per_story | 0.020468571 | 0.019320215 | complete | 0.019003428 | 0.0015872748 |
| 8x256 | val | greedy | generation | 3 | occurrence | 0.018099548 | 0.021368032 | complete | 0.017296675 | 0.0030109401 |
| 8x256 | val | greedy | generation | 4 | distinct_global | 0.085841215 | 0.0850246 | complete | 0.083425096 | 0.0058856336 |
| 8x256 | val | greedy | generation | 4 | distinct_per_story | 0.079060496 | 0.086844538 | complete | 0.078301112 | 0.0069288478 |
| 8x256 | val | greedy | generation | 4 | occurrence | 0.075360958 | 0.093512142 | complete | 0.078532619 | 0.011682136 |
| 8x256 | val | greedy | generation | 5 | distinct_global | 0.19746255 | 0.20034717 | complete | 0.19508088 | 0.012177725 |
| 8x256 | val | greedy | generation | 5 | distinct_per_story | 0.18944823 | 0.2033028 | complete | 0.18825034 | 0.012021636 |
| 8x256 | val | greedy | generation | 5 | occurrence | 0.1817318 | 0.22233093 | complete | 0.19614423 | 0.01987133 |
| 8x256 | val | greedy | original | 2 | distinct_global | 0.0065532844 | 0.0065532844 | complete | 0.0065532844 | 0 |
| 8x256 | val | greedy | original | 2 | distinct_per_story | 0.0047525622 | 0.0047525622 | complete | 0.0047525622 | 0 |
| 8x256 | val | greedy | original | 2 | occurrence | 0.00402955 | 0.00402955 | complete | 0.00402955 | 0 |
| 8x256 | val | greedy | original | 3 | distinct_global | 0.045213629 | 0.045213629 | complete | 0.045213629 | 0 |
| 8x256 | val | greedy | original | 3 | distinct_per_story | 0.043566233 | 0.043566233 | complete | 0.043566233 | 0 |
| 8x256 | val | greedy | original | 3 | occurrence | 0.040782718 | 0.040782718 | complete | 0.040782718 | 0 |
| 8x256 | val | greedy | original | 4 | distinct_global | 0.14504586 | 0.14504586 | complete | 0.14504586 | 0 |
| 8x256 | val | greedy | original | 4 | distinct_per_story | 0.14631691 | 0.14631691 | complete | 0.14631691 | 0 |
| 8x256 | val | greedy | original | 4 | occurrence | 0.14105448 | 0.14105448 | complete | 0.14105448 | 0 |
| 8x256 | val | greedy | original | 5 | distinct_global | 0.28139002 | 0.28139002 | complete | 0.28139002 | 0 |
| 8x256 | val | greedy | original | 5 | distinct_per_story | 0.28888245 | 0.28888245 | complete | 0.28888245 | 0 |
| 8x256 | val | greedy | original | 5 | occurrence | 0.27946261 | 0.27946261 | complete | 0.27946261 | 0 |
| 8x256 | val | temp1 | generation | 2 | distinct_global | 0.025820071 | 0.03034134 | complete | 0.027750389 | 0.0027212795 |
| 8x256 | val | temp1 | generation | 2 | distinct_per_story | 0.018379178 | 0.021175342 | complete | 0.018784367 | 0.0022770312 |
| 8x256 | val | temp1 | generation | 2 | occurrence | 0.016289315 | 0.01876466 | complete | 0.017368186 | 0.001678782 |
| 8x256 | val | temp1 | generation | 3 | distinct_global | 0.11224256 | 0.1190161 | complete | 0.11474923 | 0.0080190964 |
| 8x256 | val | temp1 | generation | 3 | distinct_per_story | 0.10597471 | 0.10662346 | complete | 0.10449993 | 0.0084319269 |
| 8x256 | val | temp1 | generation | 3 | occurrence | 0.10154228 | 0.10688906 | complete | 0.10345537 | 0.0071623349 |
| 8x256 | val | temp1 | generation | 4 | distinct_global | 0.31166471 | 0.30269658 | complete | 0.30817088 | 0.0077861076 |
| 8x256 | val | temp1 | generation | 4 | distinct_per_story | 0.30932402 | 0.28755133 | complete | 0.2980632 | 0.012697576 |
| 8x256 | val | temp1 | generation | 4 | occurrence | 0.3051982 | 0.29356061 | complete | 0.30033423 | 0.007845904 |
| 8x256 | val | temp1 | generation | 5 | distinct_global | 0.53683427 | 0.52348038 | complete | 0.53600805 | 0.008450707 |
| 8x256 | val | temp1 | generation | 5 | distinct_per_story | 0.53650994 | 0.50773074 | complete | 0.52655004 | 0.01414545 |
| 8x256 | val | temp1 | generation | 5 | occurrence | 0.53387591 | 0.51862666 | complete | 0.53212805 | 0.0088066955 |
| 8x256 | val | temp1 | original | 2 | distinct_global | 0.0065532844 | 0.0065532844 | complete | 0.0065532844 | 0 |
| 8x256 | val | temp1 | original | 2 | distinct_per_story | 0.0047525622 | 0.0047525622 | complete | 0.0047525622 | 0 |
| 8x256 | val | temp1 | original | 2 | occurrence | 0.00402955 | 0.00402955 | complete | 0.00402955 | 0 |
| 8x256 | val | temp1 | original | 3 | distinct_global | 0.045213629 | 0.045213629 | complete | 0.045213629 | 0 |
| 8x256 | val | temp1 | original | 3 | distinct_per_story | 0.043566233 | 0.043566233 | complete | 0.043566233 | 0 |
| 8x256 | val | temp1 | original | 3 | occurrence | 0.040782718 | 0.040782718 | complete | 0.040782718 | 0 |
| 8x256 | val | temp1 | original | 4 | distinct_global | 0.14504586 | 0.14504586 | complete | 0.14504586 | 0 |
| 8x256 | val | temp1 | original | 4 | distinct_per_story | 0.14631691 | 0.14631691 | complete | 0.14631691 | 0 |
| 8x256 | val | temp1 | original | 4 | occurrence | 0.14105448 | 0.14105448 | complete | 0.14105448 | 0 |
| 8x256 | val | temp1 | original | 5 | distinct_global | 0.28139002 | 0.28139002 | complete | 0.28139002 | 0 |
| 8x256 | val | temp1 | original | 5 | distinct_per_story | 0.28888245 | 0.28888245 | complete | 0.28888245 | 0 |
| 8x256 | val | temp1 | original | 5 | occurrence | 0.27946261 | 0.27946261 | complete | 0.27946261 | 0 |
| 4x368 | train_original_v1 | greedy | generation | 2 | distinct_global | 0.0030395137 | 0.0028438469 | complete | 0.003498245 | 0.00080818397 |
| 4x368 | train_original_v1 | greedy | generation | 2 | distinct_per_story | 0.0017212778 | 0.0022220108 | complete | 0.002272728 | 0.00039927779 |
| 4x368 | train_original_v1 | greedy | generation | 2 | occurrence | 0.001634343 | 0.0013273802 | complete | 0.0016875584 | 0.00035891783 |
| 4x368 | train_original_v1 | greedy | generation | 3 | distinct_global | 0.025334839 | 0.027487352 | complete | 0.025684726 | 0.0010621442 |
| 4x368 | train_original_v1 | greedy | generation | 3 | distinct_per_story | 0.023844438 | 0.026006355 | complete | 0.023441946 | 0.0019016492 |
| 4x368 | train_original_v1 | greedy | generation | 3 | occurrence | 0.019497687 | 0.020520337 | complete | 0.019389145 | 0.0012226016 |
| 4x368 | train_original_v1 | greedy | generation | 4 | distinct_global | 0.097960316 | 0.089807243 | complete | 0.093543937 | 0.0049396113 |
| 4x368 | train_original_v1 | greedy | generation | 4 | distinct_per_story | 0.099634466 | 0.087885325 | complete | 0.091816101 | 0.0069583216 |
| 4x368 | train_original_v1 | greedy | generation | 4 | occurrence | 0.097014925 | 0.078150117 | complete | 0.084305639 | 0.0090332409 |
| 4x368 | train_original_v1 | greedy | generation | 5 | distinct_global | 0.22676093 | 0.20457048 | complete | 0.21126294 | 0.011449719 |
| 4x368 | train_original_v1 | greedy | generation | 5 | distinct_per_story | 0.22593556 | 0.20653479 | complete | 0.21095458 | 0.013312228 |
| 4x368 | train_original_v1 | greedy | generation | 5 | occurrence | 0.22583915 | 0.19469137 | complete | 0.20364445 | 0.014721688 |
| 4x368 | train_original_v1 | greedy | original | 2 | distinct_global | 0 | 0 | complete | 0 | 0 |
| 4x368 | train_original_v1 | greedy | original | 2 | distinct_per_story | 0 | 0 | complete | 0 | 0 |
| 4x368 | train_original_v1 | greedy | original | 2 | occurrence | 0 | 0 | complete | 0 | 0 |
| 4x368 | train_original_v1 | greedy | original | 3 | distinct_global | 0 | 0 | complete | 0 | 0 |
| 4x368 | train_original_v1 | greedy | original | 3 | distinct_per_story | 0 | 0 | complete | 0 | 0 |
| 4x368 | train_original_v1 | greedy | original | 3 | occurrence | 0 | 0 | complete | 0 | 0 |
| 4x368 | train_original_v1 | greedy | original | 4 | distinct_global | 0 | 0 | complete | 0 | 0 |
| 4x368 | train_original_v1 | greedy | original | 4 | distinct_per_story | 0 | 0 | complete | 0 | 0 |
| 4x368 | train_original_v1 | greedy | original | 4 | occurrence | 0 | 0 | complete | 0 | 0 |
| 4x368 | train_original_v1 | greedy | original | 5 | distinct_global | 0 | 0 | complete | 0 | 0 |
| 4x368 | train_original_v1 | greedy | original | 5 | distinct_per_story | 0 | 0 | complete | 0 | 0 |
| 4x368 | train_original_v1 | greedy | original | 5 | occurrence | 0 | 0 | complete | 0 | 0 |
| 4x368 | train_original_v1 | temp1 | generation | 2 | distinct_global | 0.025280899 | 0.031488698 | complete | 0.029290916 | 0.0042505493 |
| 4x368 | train_original_v1 | temp1 | generation | 2 | distinct_per_story | 0.018397598 | 0.022032036 | complete | 0.020143439 | 0.002592324 |
| 4x368 | train_original_v1 | temp1 | generation | 2 | occurrence | 0.016292869 | 0.020364956 | complete | 0.018751516 | 0.0026920701 |
| 4x368 | train_original_v1 | temp1 | generation | 3 | distinct_global | 0.11444051 | 0.12837913 | complete | 0.12012925 | 0.0095100604 |
| 4x368 | train_original_v1 | temp1 | generation | 3 | distinct_per_story | 0.1100189 | 0.1174606 | complete | 0.11226366 | 0.0087368754 |
| 4x368 | train_original_v1 | temp1 | generation | 3 | occurrence | 0.10535406 | 0.11793462 | complete | 0.10984802 | 0.0087353727 |
| 4x368 | train_original_v1 | temp1 | generation | 4 | distinct_global | 0.31193235 | 0.32492909 | complete | 0.31675949 | 0.011181577 |
| 4x368 | train_original_v1 | temp1 | generation | 4 | distinct_per_story | 0.31119817 | 0.31300902 | complete | 0.31051546 | 0.01305806 |
| 4x368 | train_original_v1 | temp1 | generation | 4 | occurrence | 0.30709227 | 0.31855129 | complete | 0.31033596 | 0.011008861 |
| 4x368 | train_original_v1 | temp1 | generation | 5 | distinct_global | 0.54636278 | 0.55111854 | complete | 0.5479964 | 0.013151271 |
| 4x368 | train_original_v1 | temp1 | generation | 5 | distinct_per_story | 0.55298032 | 0.53979828 | complete | 0.54574417 | 0.018231915 |
| 4x368 | train_original_v1 | temp1 | generation | 5 | occurrence | 0.54485119 | 0.54808192 | complete | 0.54503923 | 0.013071449 |
| 4x368 | train_original_v1 | temp1 | original | 2 | distinct_global | 0 | 0 | complete | 0 | 0 |
| 4x368 | train_original_v1 | temp1 | original | 2 | distinct_per_story | 0 | 0 | complete | 0 | 0 |
| 4x368 | train_original_v1 | temp1 | original | 2 | occurrence | 0 | 0 | complete | 0 | 0 |
| 4x368 | train_original_v1 | temp1 | original | 3 | distinct_global | 0 | 0 | complete | 0 | 0 |
| 4x368 | train_original_v1 | temp1 | original | 3 | distinct_per_story | 0 | 0 | complete | 0 | 0 |
| 4x368 | train_original_v1 | temp1 | original | 3 | occurrence | 0 | 0 | complete | 0 | 0 |
| 4x368 | train_original_v1 | temp1 | original | 4 | distinct_global | 0 | 0 | complete | 0 | 0 |
| 4x368 | train_original_v1 | temp1 | original | 4 | distinct_per_story | 0 | 0 | complete | 0 | 0 |
| 4x368 | train_original_v1 | temp1 | original | 4 | occurrence | 0 | 0 | complete | 0 | 0 |
| 4x368 | train_original_v1 | temp1 | original | 5 | distinct_global | 0 | 0 | complete | 0 | 0 |
| 4x368 | train_original_v1 | temp1 | original | 5 | distinct_per_story | 0 | 0 | complete | 0 | 0 |
| 4x368 | train_original_v1 | temp1 | original | 5 | occurrence | 0 | 0 | complete | 0 | 0 |
| 4x368 | val | greedy | generation | 2 | distinct_global | 0.0040910253 | 0.0059263077 | complete | 0.0046674417 | 0.00082456476 |
| 4x368 | val | greedy | generation | 2 | distinct_per_story | 0.0020615556 | 0.0031048694 | complete | 0.0025853066 | 0.00049691519 |
| 4x368 | val | greedy | generation | 2 | occurrence | 0.001910017 | 0.0029673591 | complete | 0.0024183325 | 0.0005768855 |
| 4x368 | val | greedy | generation | 3 | distinct_global | 0.02557876 | 0.025302176 | complete | 0.023878031 | 0.0024101726 |
| 4x368 | val | greedy | generation | 3 | distinct_per_story | 0.02152633 | 0.022023444 | complete | 0.020633438 | 0.0025217088 |
| 4x368 | val | greedy | generation | 3 | occurrence | 0.018876019 | 0.019113235 | complete | 0.017863187 | 0.0022843086 |
| 4x368 | val | greedy | generation | 4 | distinct_global | 0.088744289 | 0.083425721 | complete | 0.084260533 | 0.0042068748 |
| 4x368 | val | greedy | generation | 4 | distinct_per_story | 0.081114683 | 0.078125521 | complete | 0.078439643 | 0.0066533436 |
| 4x368 | val | greedy | generation | 4 | occurrence | 0.079358196 | 0.075851219 | complete | 0.077647492 | 0.005545302 |
| 4x368 | val | greedy | generation | 5 | distinct_global | 0.20644656 | 0.19856209 | complete | 0.20112158 | 0.0073157322 |
| 4x368 | val | greedy | generation | 5 | distinct_per_story | 0.20111689 | 0.19112885 | complete | 0.19378402 | 0.014419254 |
| 4x368 | val | greedy | generation | 5 | occurrence | 0.19947391 | 0.19547676 | complete | 0.20007666 | 0.0078937645 |
| 4x368 | val | greedy | original | 2 | distinct_global | 0.0065532844 | 0.0065532844 | complete | 0.0065532844 | 0 |
| 4x368 | val | greedy | original | 2 | distinct_per_story | 0.0047525622 | 0.0047525622 | complete | 0.0047525622 | 0 |
| 4x368 | val | greedy | original | 2 | occurrence | 0.00402955 | 0.00402955 | complete | 0.00402955 | 0 |
| 4x368 | val | greedy | original | 3 | distinct_global | 0.045213629 | 0.045213629 | complete | 0.045213629 | 0 |
| 4x368 | val | greedy | original | 3 | distinct_per_story | 0.043566233 | 0.043566233 | complete | 0.043566233 | 0 |
| 4x368 | val | greedy | original | 3 | occurrence | 0.040782718 | 0.040782718 | complete | 0.040782718 | 0 |
| 4x368 | val | greedy | original | 4 | distinct_global | 0.14504586 | 0.14504586 | complete | 0.14504586 | 0 |
| 4x368 | val | greedy | original | 4 | distinct_per_story | 0.14631691 | 0.14631691 | complete | 0.14631691 | 0 |
| 4x368 | val | greedy | original | 4 | occurrence | 0.14105448 | 0.14105448 | complete | 0.14105448 | 0 |
| 4x368 | val | greedy | original | 5 | distinct_global | 0.28139002 | 0.28139002 | complete | 0.28139002 | 0 |
| 4x368 | val | greedy | original | 5 | distinct_per_story | 0.28888245 | 0.28888245 | complete | 0.28888245 | 0 |
| 4x368 | val | greedy | original | 5 | occurrence | 0.27946261 | 0.27946261 | complete | 0.27946261 | 0 |
| 4x368 | val | temp1 | generation | 2 | distinct_global | 0.028729282 | 0.034585966 | complete | 0.028861249 | 0.0032998927 |
| 4x368 | val | temp1 | generation | 2 | distinct_per_story | 0.020604964 | 0.023382117 | complete | 0.019947531 | 0.0021936425 |
| 4x368 | val | temp1 | generation | 2 | occurrence | 0.018026844 | 0.022198619 | complete | 0.018180482 | 0.002317358 |
| 4x368 | val | temp1 | generation | 3 | distinct_global | 0.10840198 | 0.12668719 | complete | 0.11563459 | 0.0091222171 |
| 4x368 | val | temp1 | generation | 3 | distinct_per_story | 0.10369663 | 0.11518858 | complete | 0.10682672 | 0.0064350056 |
| 4x368 | val | temp1 | generation | 3 | occurrence | 0.097754032 | 0.11497585 | complete | 0.10437794 | 0.0085450529 |
| 4x368 | val | temp1 | generation | 4 | distinct_global | 0.29342362 | 0.32296197 | complete | 0.30522466 | 0.018036227 |
| 4x368 | val | temp1 | generation | 4 | distinct_per_story | 0.28865904 | 0.3100686 | complete | 0.29796335 | 0.014348252 |
| 4x368 | val | temp1 | generation | 4 | occurrence | 0.28619966 | 0.31470429 | complete | 0.29774112 | 0.017491654 |
| 4x368 | val | temp1 | generation | 5 | distinct_global | 0.51773554 | 0.55021013 | complete | 0.5298366 | 0.017669202 |
| 4x368 | val | temp1 | generation | 5 | distinct_per_story | 0.51806952 | 0.53646819 | complete | 0.52431667 | 0.013391826 |
| 4x368 | val | temp1 | generation | 5 | occurrence | 0.51438377 | 0.54602304 | complete | 0.52612389 | 0.017390751 |
| 4x368 | val | temp1 | original | 2 | distinct_global | 0.0065532844 | 0.0065532844 | complete | 0.0065532844 | 0 |
| 4x368 | val | temp1 | original | 2 | distinct_per_story | 0.0047525622 | 0.0047525622 | complete | 0.0047525622 | 0 |
| 4x368 | val | temp1 | original | 2 | occurrence | 0.00402955 | 0.00402955 | complete | 0.00402955 | 0 |
| 4x368 | val | temp1 | original | 3 | distinct_global | 0.045213629 | 0.045213629 | complete | 0.045213629 | 0 |
| 4x368 | val | temp1 | original | 3 | distinct_per_story | 0.043566233 | 0.043566233 | complete | 0.043566233 | 0 |
| 4x368 | val | temp1 | original | 3 | occurrence | 0.040782718 | 0.040782718 | complete | 0.040782718 | 0 |
| 4x368 | val | temp1 | original | 4 | distinct_global | 0.14504586 | 0.14504586 | complete | 0.14504586 | 0 |
| 4x368 | val | temp1 | original | 4 | distinct_per_story | 0.14631691 | 0.14631691 | complete | 0.14631691 | 0 |
| 4x368 | val | temp1 | original | 4 | occurrence | 0.14105448 | 0.14105448 | complete | 0.14105448 | 0 |
| 4x368 | val | temp1 | original | 5 | distinct_global | 0.28139002 | 0.28139002 | complete | 0.28139002 | 0 |
| 4x368 | val | temp1 | original | 5 | distinct_per_story | 0.28888245 | 0.28888245 | complete | 0.28888245 | 0 |
| 4x368 | val | temp1 | original | 5 | occurrence | 0.27946261 | 0.27946261 | complete | 0.27946261 | 0 |


