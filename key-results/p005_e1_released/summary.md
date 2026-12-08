# P005 E1: Fig 9–11 style completions, released models (blinded LLM judges)

Items: 54 prompts per model (paper Figs 9–11: 9 factual, 9 reasoning, 6 context-tracking; plus 10 new prompts per category). Greedy decoding, 64 new tokens, stop at EOS. Generation run `eval-20261109-generate-v2` (code 32d3bbe); judging run `runs/eval-20261109-judge_e1_released` (local, code 9389948), 2026-11-09.

Judges: `gemini-3.8-flash-high` and `claude-sonnet-5-5-medium`, blind and independent; disagreements adjudicated by `gemini-4-argon-high`.
Agreement: linear-weighted κ = 0.77 overall (factual 0.82, reasoning 0.70, context tracking 0.76); adjudication rate 16.0% (69/432). Human validation: pending (60-item blind audit sheet generated, not yet graded).

Success rate (success / partial / failure counts):

| model | factual (n=19) | reasoning (n=19) | context tracking (n=16) | repetition rate (mean) |
|---|---|---|---|---|
| released_1m | 5% (1/5/13) | 0% (0/1/18) | 0% (0/1/15) | 0.18 |
| released_3m | 11% (2/5/12) | 0% (0/5/14) | 0% (0/5/11) | 0.09 |
| released_8m | 32% (6/5/8) | 11% (2/9/8) | 12% (2/7/7) | 0.04 |
| released_28m | 58% (11/3/5) | 16% (3/6/10) | 12% (2/6/8) | 0.02 |
| released_33m | 47% (9/6/4) | 26% (5/6/8) | 6% (1/6/9) | 0.03 |
| released_1layer_21m | 11% (2/6/11) | 0% (0/5/14) | 6% (1/3/12) | 0.03 |
| released_2layers_33m | 47% (9/4/6) | 5% (1/7/11) | 19% (3/5/8) | 0.03 |
| gpt2_xl | 0% (0/14/5) | 0% (0/12/7) | 6% (1/10/5) | 0.43 |

## Observations (descriptive; one completion per prompt, so small n)

- Factual success rises with size: 1M 5%, 3M 11%, 8M 32%, 28M 58%, 33M 47%. This matches the paper's qualitative claim that facts emerge with scale.
- Reasoning and context tracking stay weak for every released model (at most 26% and 19%). The 28M/33M models get partial credit more often than the small ones.
- GPT2-XL never stops at EOS within 64 tokens and repeats heavily under greedy decoding (repetition rate 0.43). It earns mostly 'partial'. This is consistent with the paper's point that a large general model is not better on this distribution.
- Paper prompts and new prompts are pooled here. The split, plus confidence intervals, comes in 5d.

Full report (confusion matrices, per-category κ): `report.json`.
