# Paper-prompt sensitivity analysis

| Prefix rule | PDF | ASCII | ASCII + BOS | ASCII + top-10K |
|---|---:|---:|---:|---:|
| strict | 21/192 | 21/192 | 19/192 | 21/192 |
| quote_unified | 25/192 | 35/192 | 30/192 | 35/192 |
| boundary | 41/192 | 51/192 | 49/192 | 51/192 |

The strict rule compares the printed text as printed, so on ASCII arms a typographic quote difference counts as a mismatch; the quote-unified row is the typography-independent comparison.
Affected cells: f10_r05_c02, f10_r05_c04, f10_r05_c05, f10_r07_c05, f11_r03_c02, f11_r03_c05, f11_r05_c03, f11_r05_c05, f11_r06_c01, f11_r06_c03, f11_r06_c05, f11_r06_c07, f9_r05_c02, f9_r06_c03, f9_r08_c02, f9_r08_c03, f9_r08_c05.

Opening-quote prompts: 8 positive, 0 negative, 4 tied. Exact two-sided p = 0.0078125 (consistent).
Unchanged completions with identical bytes: 230/230.
Original PDF completions reproduced: 552/552.
The sign test describes the 12 opening-quote prompts. “Not consistent” means “did not meet the registered criterion”.

| Configuration | Prompt arm | Mean successes / 24 |
|---|---|---:|
| 14x224 | pdf | 2 |
| 14x224 | ascii | 2.8 |
| 8x256 | pdf | 1.8 |
| 8x256 | ascii | 2 |
| 4x304 | pdf | 2.8 |
| 4x304 | ascii | 2.4 |

This post hoc follow-up uses the protocol amended after the first census and likelihood runs were inspected and before follow-up grading. The deterministic rerun checks computational reproducibility and supplies no new independent observations.
Printed-text pairs measure joint prompt-and-completion typography sensitivity on the published completions. Generated PDF-versus-ASCII contrasts combine changes in generated text with changes in its presentation to judges. No numerical bound or subtraction correction is inferred from the printed-text comparison.
The 20 filtering/control and 10 follow-up architecture models retain only original-protocol paper-prompt numbers. The human audit sheet remains open for teammates.
The displayed success tables use final panel ratings.

| Column | Prompt arm | Printed | Full | Word cut | Punctuation-based cut |
|---|---|---:|---:|---:|---:|
| GPT2-XL (1.5B) | pdf | 8/24 | 1/24 | 6/24 | 9/24 |
| GPT2-XL (1.5B) | ascii | 8/24 | 2/24 | 9/24 | 12/24 |
| 21M 1 layer | pdf | 6/24 | 1/24 | 3/24 | 3/24 |
| 21M 1 layer | ascii | 6/24 | 1/24 | 2/24 | 2/24 |
| 1M 8 layers | pdf | 0/24 | 0/24 | 1/24 | 1/24 |
| 1M 8 layers | ascii | 0/24 | 0/24 | 1/24 | 1/24 |
| 28M 8 layers | pdf | 16/24 | 10/24 | 11/24 | 11/24 |
| 28M 8 layers | ascii | 16/24 | 9/24 | 12/24 | 13/24 |
| 33M 2 layers | pdf | 13/24 | 4/24 | 8/24 | 10/24 |
| 33M 2 layers | ascii | 13/24 | 5/24 | 11/24 | 10/24 |
| 33M 4 layers | pdf | 21/24 | 6/24 | 15/24 | 14/24 |
| 33M 4 layers | ascii | 21/24 | 9/24 | 17/24 | 18/24 |
| 2.5M 8 layers | pdf | 4/24 | 1/24 | 2/24 | 3/24 |
| 2.5M 8 layers | ascii | 4/24 | 1/24 | 5/24 | 5/24 |
| 8.3M 8 layers | pdf | 13/24 | 6/24 | 8/24 | 8/24 |
| 8.3M 8 layers | ascii | 13/24 | 7/24 | 9/24 | 11/24 |

Primary likelihood gate: 21 strict prefixes passed. The summary covers 24 registered likelihood variants.
Pre-adjudication weighted kappa (excluding repeats): 0.8742387766603028 over 1907 scored pairs.

The GPT2-XL top-10K rows are out of domain. The mask uses token frequencies from the cleaned TinyStories training corpus. Ties favor the lower token ID. EOS is included.
Reconciliation: 1786 study, 80 repeat and 224 crossed slots produced 1987 blinded items and 1840 distinct prompt/completion texts. Judge item calls count distinct singleton assignments with a verdict or an archived attempt. Reused ratings retain their logical-cell weight.
Masked likelihood rows pair finite-token diagnostics with impossible printed sequence counts. Crossed-display effects are ASCII-minus-PDF success counts on jointly scored pairs. The interaction compares generation effects at ASCII versus PDF display on complete quartets.

| Judge | First-session PDF presentation | Byte-identical / scheduled | Defined label pairs | Agreements |
|---|---|---:|---:|---:|
| Sonnet alone | printed | 192/192 | 192 | 177 |
| Sonnet alone | word_cut | 192/192 | 192 | 163 |
| Sonnet alone | full | 552/552 | 552 | 466 |
| Final panel | printed | 192/192 | 192 | 184 |
| Final panel | word_cut | 192/192 | 192 | 178 |
| Final panel | full | 552/552 | 552 | 507 |

Judge panel p013: primary gemini-4-neon-high, secondary claude-cli/claude-sonnet-5-5, adjudicator gemini-4-carbon-high.
Primary contrasts are estimated within the new session under the replacement panel; their interpretation is conditional on this panel and rubric. Cross-session transitions describe combined evaluator and session changes.
For released printed texts, the all panel includes 80 shared pairs. The changed panel contains 112 pairs per arm.
Author versus final weighted kappa (ascii printed, all): 0.7209926224010732 over 192/192 pairs.
Author versus final weighted kappa (ascii printed, changed): 0.7162007520026157 over 112/112 pairs.
Author versus final weighted kappa (pdf printed, all): 0.7311225632982299 over 192/192 pairs.
Author versus final weighted kappa (pdf printed, changed): 0.7332895385120709 over 112/112 pairs.
Within-session repeats (released full outputs on unchanged prompts): 76 agreements among 80 defined pairs, 80 scheduled.
gemini-4-neon-high: single (1.5.23, request limit: 300s).
claude-cli/claude-sonnet-5-5: single (2.1.335 (Claude Code), request limit: not recorded).
gemini-4-carbon-high: single (1.5.23, request limit: 1800s).
Post-freeze patch: key-results/p013_repro_fix/deviation_2_patch.json (SHA-256: f018e399686bb62f15a7b6d8903f7829184af173a89d7ec1192ac0d72b0ededc).

Released counts use success/defined. Refusals and the scheduled denominators are recorded in the four-way table.

The [numerical summary](p013_summary.json) includes all cell, gate and likelihood rows.

- [p013_released_contrasts.csv](p013_released_contrasts.csv)
- [p013_own_contrasts.csv](p013_own_contrasts.csv)
- [p013_released_fourway.csv](p013_released_fourway.csv)
- [p013_own_e1.csv](p013_own_e1.csv)
- [p013_transition_pairs.csv](p013_transition_pairs.csv)
- [p013_author_agreement.csv](p013_author_agreement.csv)
- [p013_crossed_display.csv](p013_crossed_display.csv)
- [p013_transitions.csv](p013_transitions.csv)
- [p013_reliability.csv](p013_reliability.csv)
- [p013_reconciliation.csv](p013_reconciliation.csv)
