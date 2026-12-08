# Five-beam judging of the paper prompts (post hoc follow-up, registered before judging)

One new LLM-judged session (2026-12-06/07) scores greedy and five-beam completions of the 24 paper prompts (Figs. 9-11) for all 8 printed columns, full and cut to the printed span's word count, under PDF and ASCII-quote prompts, plus the printed spans and 80 repeats. Beam and greedy are compared within this session only. Registration: `registration.md` (written before the pool existed).

## Headline (final panel; successes; beam minus greedy with 95% prompt-cluster bootstrap CI)

| Prompts | Cut | All 8 columns: greedy -> beam | Difference [95% CI] | Registered call | 33M/4L: greedy -> beam |
|---|---|---|---|---|---|
| PDF | full | 29 -> 43 /192 | +14 [4, 25] | beam accepted more often (sign same under all 5 views) | 7 -> 11 /24 (+4 [-1, 8]) |
| PDF | cut to printed length | 60 -> 64 /192 | +4 [-11, 20] | not separated | 15 -> 19 /24 (+4 [1, 8]) |
| ASCII | full | 33 -> 45 /192 | +12 [0, 24] | not separated (CI touches 0; upper disputed-item bound gives 0) | 9 -> 16 /24 (+7 [1, 13]) |
| ASCII | cut to printed length | 70 -> 71 /192 | +1 [-13, 15] | not separated | 16 -> 19 /24 (+3 [-1, 7]) |

Single columns are descriptive (registration). Printed spans in this session: 81/192 PDF and 80/192 ASCII accepted; 33M/4L 21/24 and 20/24. Author agreement on printed spans (linear-weighted kappa): 0.722 [0.626, 0.803] PDF, 0.715 [0.624, 0.794] ASCII. Repeatability (80 repeats, final panel): 93.8% exact, kappa 0.923. Neon vs Sonnet before adjudication: 83.5% exact, kappa 0.819; 257 items adjudicated, 0 missing verdicts, 0 refusals.

Per column (final; PDF full, PDF cut, ASCII full, ASCII cut, greedy -> beam): 1M 0->0, 1->0, 0->0, 1->0; 2.5M 1->1, 2->4, 1->1, 5->4; 8.3M 6->11, 9->13, 6->9, 10->14; 28M 9->13, 12->13, 6->11, 13->15; 33M/4L 7->11, 15->19, 9->16, 16->19; 21M/1L 1->2, 3->4, 1->4, 2->5; 33M/2L 4->4, 10->7, 7->3, 13->7; GPT2-XL 1->1, 8->4, 3->1, 10->7.

## Files
- `success_counts.csv`: counts by view (final, neon, sonnet, bound_lower, bound_upper) x prompt set x decoder x variant x column x category.
- `paired_contrasts.csv`: beam minus greedy per view, prompt set, variant and column: counts, gained/lost cells, bootstrap CI (1,000 prompt resamples, seed 661), exact sign test over prompts, registered call and sign robustness for the four overall contrasts.
- `agreement.csv`: author agreement, repeatability, pre-adjudication judge agreement.
- `reconciliation.csv`: 1,600 logical slots -> 1,506 judged items (94 reused ratings), verdicts, adjudications, refusals, missing.
- `summary.json`: all tables plus manifest (pool and report hashes, client versions and binary hashes registered vs used, deviations, dates).

## Provenance
Pool `runs/eval-20261206-judge_e1_p013_beam` (local, panel p013, 1,506 items, seed 661), built by `tools/paper_figs/build_p013_beam_pool.py` from `../beam_check/generations/{greedy_h64_check,beam5_h64}`; aggregated by `tools/aggregate/p013_beam_judging.py`. Clients: Antigravity CLI 1.5.25 (`da2e790b...c3edb5`, primary and adjudicator), Claude Code 2.1.335 (`b76fab04...d27c`, secondary). Primary pass 2026-12-06 23:31:29Z to 2026-12-07 02:01:10Z; secondary 2026-12-06 21:22:38Z to 23:28:04Z; adjudication (1,800 s limit) 02:02Z to 03:40:07Z. Exact code bytes are bound in the pool manifest's `stage_files` (base commit 5e83336).

These are LLM-judged, fixed-prompt results under one panel and rubric; they do not establish human judgments.
