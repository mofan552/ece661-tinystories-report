# P006/P007: final training-time losses (35 runs, 1.00B tokens each)

Source: Duke `runs/exp-*/metrics.jsonl` (last eval record), pulled 2026-11-09. Training-time dev/val loss uses packed 512-token contexts. It is NOT the E3 per-story metric; see `key-results/p005_e3_*`. Paired seed statistics (df=4) come in the P006/P007 closeout.

| condition | n | dev mean | dev SD | val mean | val SD |
|---|---|---|---|---|---|
| deep_narrow | 5 | 1.5942 | 0.0021 | 1.5653 | 0.0022 |
| ref | 5 | 1.6073 | 0.0050 | 1.5775 | 0.0044 |
| shallow_wide | 5 | 1.6485 | 0.0033 | 1.6181 | 0.0016 |
| ref-rand | 5 | 1.6122 | 0.0049 | 1.5887 | 0.0031 |
| ref-topk | 5 | 1.7478 | 0.0029 | 1.7253 | 0.0018 |
| deep_narrow-topk | 5 | 1.7364 | 0.0034 | 1.7142 | 0.0035 |
| shallow_wide-topk | 5 | 1.7855 | 0.0046 | 1.7638 | 0.0027 |

Per-run values: `final_losses.csv`. All 35 runs have status `done` and 1,000,079,360 tokens.
