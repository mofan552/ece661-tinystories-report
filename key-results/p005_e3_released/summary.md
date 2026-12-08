# P005 E3: subgroup token loss, released TinyStories models (val, 21,990 stories)

Metric: per-story NLL in nats per token over the first 512 tokens; the first token is excluded; token-weighted. Not comparable to the training-time dev loss, which uses packed contexts. Groups: `e3_groups_v1.json` (K*=5598; length tercile edges at 137 and 168 words). Code 5d5d10f, Duke run `eval-20261109-token-loss`, 2026-11-09.

| model | all | common-only stories | rare-containing stories | common tokens | rare observed | unseen in train | EOS |
|---|---|---|---|---|---|---|---|
| released_1m | 2.206 | 2.068 | 2.331 | 2.187 | 7.116 | 16.91 | 0.170 |
| released_3m | 1.769 | 1.645 | 1.881 | 1.755 | 5.419 | 14.37 | 0.165 |
| released_8m | 1.455 | 1.354 | 1.547 | 1.444 | 4.387 | 13.37 | 0.145 |
| released_28m | 1.280 | 1.186 | 1.365 | 1.270 | 3.822 | 11.78 | 0.103 |
| released_33m | 1.281 | 1.190 | 1.364 | 1.271 | 3.853 | 12.27 | 0.153 |
| released_1layer_21m | 1.616 | 1.502 | 1.720 | 1.607 | 3.998 | 5.60 | 0.541 |
| released_2layers_33m | 1.379 | 1.283 | 1.466 | 1.371 | 3.491 | 4.19 | 0.570 |

Counts (identical for all models): 21,990 stories = 11,448 common-only + 10,542 rare-containing; 4,619,045 targets; 553 stories truncated at 512 tokens; 21,437 EOS targets; 89 unseen-in-train targets in 50 stories.

## Observations (descriptive; released models only)

- Loss falls monotonically from 1M to 28M; 33M is level with 28M (1.281 vs 1.280).
- In every model, rare-containing stories cost about 0.17–0.26 nats more than common-only stories. Most of the gap comes from the rare tokens themselves (3.5–7.1 nats vs 1.3–2.2 for common tokens).
- **1Layer-21M and 2Layers-33M differ in kind**: unseen-token NLL is 5.6/4.2 (vs 11.8–16.9 for the others) and EOS NLL is 0.54/0.57 (vs 0.10–0.17). The same pipeline scored all 7 models, so this points to different training data or EOS conventions for these two checkpoints not a scoring bug. Evidence so far: neither repo has a model card; 1Layer-21M's `config.json` `_name_or_path` is `.../trainer_textbook/checkpoint-28000/`, a different training pipeline from TinyStories-33M (`EleutherAI/gpt-neo-125M`). This supports but does not prove a different training setup. Treat them as a separate family in comparisons.

Per-model tidy tables: `<model>/summary.csv` (60 rows: 24 cells plus marginals). Full manifests (636 KB each) stay on Duke; their SHA256s are in `provenance.json`.
