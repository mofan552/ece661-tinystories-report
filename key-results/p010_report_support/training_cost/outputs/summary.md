# P010 recorded training cost

Expected runs: 35; complete input triplets: 35. Descriptive only; shared-cluster noise limits speed comparisons.

training_wall_seconds: unavailable: metrics.jsonl train rows have no step timestamps; run.json updated is only a status update; no elapsed-time estimate from tokens/s or file times. GPU type and number of restarts: unavailable; the inspected schema does not record either. Never infer restarts from --resume.

Speed = median of recorded tokens_per_sec over kind=train rows only. Trainer log intervals can include evaluation/checkpoint work; pure optimizer throughput is not separable. Repeated logged steps are retained; they do not establish restart counts.

session_elapsed_seconds is the final_metrics.json last-session elapsed value, not total training wall time; evaluation/checkpoint work is included and earlier sessions are unavailable. session_tokens_per_sec is recorded session throughput.

Ranges/means below describe observed values; CSV n fields give available seeds out of 5. Ratios are condition mean / full-data ref mean and require 5 available seeds on both sides. Unavailable values are never zero-filled or estimated.

| Condition | Speed n/5 | Median step tokens/s mean [min, max] | Ratio to ref | Analytical FLOPs/token mean |
|---|---:|---|---|---|
| ref | 5/5 | 102601.42271660695 [101735.18216355745, 104006.58471715606] | 1.0 | 124506624.0 |
| deep_narrow | 5/5 | 73583.37255847851 [73183.11508449713, 74012.84645405192] | 0.7171769222120971 | 132764352.0 |
| shallow_wide | 5/5 | 117636.88738090744 [117304.38519820529, 118190.51685681647] | 1.1465424578548935 | 123964512.0 |
| ref-topk | 5/5 | 91860.75646793527 [91255.6660539638, 92972.57249319178] | 0.8953165953815453 | 124506624.0 |
| deep_narrow-topk | 5/5 | 66861.33647697496 [63709.64636629999, 70990.38658323727] | 0.6516609098262812 | 132764352.0 |
| shallow_wide-topk | 5/5 | 113068.43670864851 [106154.31998574945, 117836.59562814895] | 1.1020162656121473 | 123964512.0 |
| ref-rand | 5/5 | 96006.95539197906 [91426.3589188359, 102197.83804401716] | 0.9357273305766693 | 124506624.0 |

Analytical FLOPs/token are copied from architecture_parameters.csv, never computed from measured throughput. Definitions are retained per run; these are not measured FLOPs. Missing run records, metrics, final metrics or analytical tables are recorded in manifest.json.
