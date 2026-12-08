# Plot local training runs

Reusable offline plotting and summary CLI for already-pulled run results. It reads
local files only; it does not train, evaluate, fetch data, or contact Duke.
Requires Python 3.10+, matplotlib and PyYAML (available in the project `.venv`).

## Usage

From the project root:

```bash
.venv/bin/python tools/plot_runs/plot_runs.py \
  --runs runs/pilot-20261109-ref runs/pilot-20261109-deep_narrow runs/pilot-20261109-shallow_wide \
  --labels ref deep_narrow shallow_wide --x tokens \
  --out key-results/p004_pilot_50m
```

`--runs` accepts one or more directories. `--labels` is optional and must have one
label per run; defaults are directory names. `--x tokens` is the default and the
only supported x axis. The output directory is created when needed; rerunning
replaces the three generated artifacts. Input run files are never modified.

## Inputs

Each run directory contains:

- `metrics.jsonl` (required): JSON objects with nonnegative numeric `tokens`.
  Rows with `kind: "eval"` contain `dev_loss` and/or `val_loss`; other rows
  (including rows without `kind`) contain `train_loss`, `tokens_per_sec`, and/or
  `peak_mem_gb`. Missing metric values are allowed; supplied values must be finite.
  Missing, empty, or malformed metrics fail with a clear path-specific error.
- `config.yaml` (required): `model.n_layer`, `model.d_model`, and `model.n_head`.
  Flat configurations with those same top-level keys are also accepted.
- `final_metrics.json` (optional): wall seconds read from `wall_seconds`,
  `elapsed_seconds`, or the training logger's `session_elapsed_seconds`, in that
  priority order. The latter measures the final session, not all resumed sessions.

## Outputs

- `loss_curves.png`: Agg-rendered development loss (solid) and faint training loss,
  with one shared color per run and a labeled legend. Tokens use a logarithmic
  axis. Token-zero observations cannot appear on this axis and are omitted from
  the figure; they remain eligible for the summary. Validation loss is tabulated.
- `summary.csv` and `summary.md`: identical values with these columns:

| Column | Definition |
| --- | --- |
| `run_id` | Input directory name |
| `label` | Supplied label or run id |
| `final_tokens` | Maximum token count across metric rows |
| `final_dev_loss` | Latest available eval `dev_loss` by token count |
| `final_val_loss` | Latest available eval `val_loss` by token count |
| `median_tokens_per_sec` | Median available throughput after skipping the first five non-eval rows in file order |
| `peak_mem_gb` | Maximum reported memory across all non-eval rows, including warmup |
| `wall_seconds` | Optional final metrics timing, as described above |
| `n_layer`, `d_model`, `n_head` | Model dimensions from `config.yaml` |

Unavailable values are empty cells, including throughput when there are no
measurements after the five-row warmup. Losses are the most recent measured
evaluations, which can precede `final_tokens` in an unfinished run. Numeric values
are written without deliberate rounding in both tables.

## Synthetic contract tests

```bash
.venv/bin/python -m pytest -q tests/test_plot_runs.py
```
