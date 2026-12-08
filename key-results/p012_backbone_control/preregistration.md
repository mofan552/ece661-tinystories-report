# Backbone-matched architecture follow-up

Designed on 2026-11-16 after the first 35 runs had been analysed. This is a
follow-up to inspected results, not an independently preregistered original study.

The 8x256 reference has 6,312,448 non-embedding and 19,702,528 total parameters.
The new 14x192 control has 6,220,416 non-embedding parameters (-1.46% versus
reference) and 16,262,976 total. The new 4x368 control has 6,515,808 non-embedding
parameters (+3.22%) and 25,764,048 total. Residual matching error is retained.
Both use 16 heads (head dimensions 12 and 23). Only layer count and model width
change from `code/main/configs/main_ref.yaml`; attention pattern, optimizer,
learning-rate schedule, batch size, tokenizer, full training data, paired data-order
schedule, implementation and single RTX A5000 setup stay identical.

Ten runs: each new configuration with seeds 661-665. Use the terminal
1,000,079,360-token checkpoint (the existing discrete-step 1B-token budget),
without validation-based checkpoint selection or retuning. Evaluate with the
same frozen E3 validation groups, K=5,598 partition and all/all/all NLL marginal.

The two primary contrasts are Delta_D = NLL(14x192) - NLL(8x256) and
Delta_S = NLL(4x368) - NLL(8x256), paired by the five training seeds. Report
each seed difference, the mean, and paired-t intervals with df=4. The tolerance
is +/-0.03 nats. Each primary decision uses a 97.5% CI: equivalent (E) only
when wholly inside the tolerance, better (B) only when wholly below -0.03,
worse (W) only when wholly above +0.03, otherwise unresolved (U). Touching a
margin is unresolved. These two intervals give at least 95% simultaneous
coverage under the interval assumptions. Display 90% and 95% CIs as well.
Keep historical contrasts under their published rule: 90% CI for equivalence,
95% CI for a meaningful increase/decrease; do not relabel their decisions.

The paired interaction (Delta_14x192 - Delta_4x368) -
(Delta_14x224 - Delta_4x304), with mean and 90% CI, is exploratory.
Different significance decisions do not themselves establish an interaction.

Secondary descriptive endpoints are whole-job SLURM wall-clock time and the
existing judge-free overlap statistics, using unchanged tracks, decoding and
definitions. Generate all 24 paper plus 30 new prompts, and the same story
beginnings, draws and caps. Judge-graded evaluation is optional and separately
scheduled: if run, grade both controls and the reference together in one
version-fixed, blinded, interleaved cohort with the existing rubric and
adjudication rule. Reuse compatible reference generations or regenerate from
the existing reference checkpoints. Compare grades only within that cohort,
including paper/new-prompt breakdowns, never against historical judge versions.

| Backbone-matched pattern | Allowed conclusion | Forbidden conclusion |
| --- | --- | --- |
| Deep **E**, shallow **W** | The original practical pattern also holds under approximate backbone matching. | Depth alone causes the pattern, or deeper is meaningfully better. |
| Deep **E**, shallow **E** | Both controls are equivalent to the reference within the chosen tolerance; the original shallow penalty is not reproduced. | Backbone count entirely explains the original penalty, or depth has no effect. |
| Deep **B**, shallow **W** | A meaningful deep-model gain appears under backbone matching, alongside a persistent shallow penalty. | Both matching conventions establish a meaningful deep advantage. |
| Deep **B**, shallow **E** | The deep control improves NLL meaningfully, while the shallow control matches the reference practically. | Deep architectures are universally superior, or embedding effects have been eliminated. |
| Deep **W** and/or shallow **B** | At least one original directional ranking reverses for the new configuration. | Matching convention causally reverses the effect of depth alone. |
| Either contrast **U** | That contrast remains unresolved; interpret any resolved contrast separately. | Nonsignificance establishes equivalence, or further seeds should be added until a preferred answer appears. |

The evidence concerns configurations with approximately equal non-embedding
parameter count, not equal total parameters, embedding/output size, functional
capacity, FLOPs or architecture-specific tuned training. Width and computation
also change: this is not a depth-only intervention. The existing deep result
was practically equivalent, not an established practically important gain.

Report every failure and seed. After a failed run, preserve its evidence and
rerun that same configuration and seed once from scratch. Report both attempts
and their elapsed cost. If the retry fails, report the unresolved seed and
incomplete contrast; never drop a seed silently. Add no outcome-dependent
extra seeds or configurations. Keep the filtering follow-up unchanged.

The commit that adds this file is recorded as the code version in every run record of this follow-up; no training job is submitted from an earlier commit.
