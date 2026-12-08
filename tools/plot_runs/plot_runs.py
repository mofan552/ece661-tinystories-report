"""Plot and summarize already-pulled training metrics without running experiments."""

import argparse
import csv
import json
import math
import os
import statistics
import tempfile
from pathlib import Path

import yaml

COLUMNS = [
    "run_id", "label", "final_tokens", "final_dev_loss", "final_val_loss",
    "median_tokens_per_sec", "peak_mem_gb", "wall_seconds", "n_layer", "d_model", "n_head",
]
METRICS = ("train_loss", "dev_loss", "val_loss", "tokens_per_sec", "peak_mem_gb")


def is_number(value):
    """Return whether value is a finite real JSON number, excluding booleans."""
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def read_metrics(run):
    """Read a run's JSONL metrics; return validated rows or raise a path-specific error."""
    path = run / "metrics.jsonl"
    if not path.is_file():
        raise ValueError(f"No metrics: {path} is missing")
    rows = []
    for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError as error:
            raise ValueError(f"{path}:{line_number}: invalid JSON: {error.msg}") from error
        if not isinstance(row, dict) or not is_number(row.get("tokens")) or row["tokens"] < 0:
            raise ValueError(f"{path}:{line_number}: expected an object with nonnegative tokens")
        for key in METRICS:
            if row.get(key) is not None and not is_number(row[key]):
                raise ValueError(f"{path}:{line_number}: {key} must be a finite number")
        rows.append(row)
    if not rows or not any(any(row.get(key) is not None for key in METRICS) for row in rows):
        raise ValueError(f"No metrics: {path} has no metric rows")
    return rows


def last_value(rows, key):
    """Return the latest measured field by token count, or blank when unavailable."""
    candidates = [row for row in rows if row.get(key) is not None]
    return sorted(candidates, key=lambda row: row["tokens"])[-1][key] if candidates else ""


def summarize(run, label, rows):
    """Combine metric rows, model config, and optional final timing into one CSV row."""
    config_path = run / "config.yaml"
    config = yaml.safe_load(config_path.read_text(encoding="utf-8"))
    if not isinstance(config, dict) or not isinstance(config.get("model", config), dict):
        raise ValueError(f"{config_path}: expected a model configuration mapping")
    model = config.get("model", config)
    for key in ("n_layer", "d_model", "n_head"):
        if key not in model:
            raise ValueError(f"{config_path}: missing {key}")
    train = [row for row in rows if row.get("kind") != "eval"]
    evaluation = [row for row in rows if row.get("kind") == "eval"]
    speeds = [row["tokens_per_sec"] for row in train[5:] if row.get("tokens_per_sec") is not None]
    memory = [row["peak_mem_gb"] for row in train if row.get("peak_mem_gb") is not None]
    final_path = run / "final_metrics.json"
    final = json.loads(final_path.read_text(encoding="utf-8")) if final_path.exists() else {}
    if not isinstance(final, dict):
        raise ValueError(f"{final_path}: expected an object")
    wall_seconds = next((final[key] for key in (
        "wall_seconds", "elapsed_seconds", "session_elapsed_seconds"
    ) if final.get(key) is not None), "")
    if wall_seconds != "" and (not is_number(wall_seconds) or wall_seconds < 0):
        raise ValueError(f"{final_path}: wall seconds must be a finite nonnegative number")
    return dict(zip(COLUMNS, [
        run.name, label, max(row["tokens"] for row in rows),
        last_value(evaluation, "dev_loss"), last_value(evaluation, "val_loss"),
        statistics.median(speeds) if speeds else "", max(memory) if memory else "",
        wall_seconds, model["n_layer"], model["d_model"], model["n_head"],
    ], strict=True))


def write_tables(summaries, output):
    """Write identical summary values to CSV and escaped Markdown in output."""
    with (output / "summary.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(summaries)
    lines = ["| " + " | ".join(COLUMNS) + " |", "| " + " | ".join(["---"] * len(COLUMNS)) + " |"]
    for row in summaries:
        values = [str(row[key]).replace("|", "\\|").replace("\n", "<br>") for key in COLUMNS]
        lines.append("| " + " | ".join(values) + " |")
    (output / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def plot_losses(runs, labels, output):
    """Render positive-token dev and train curves to an Agg PNG, one color per run."""
    # Keep matplotlib's cache writable even in a sandboxed local checkout.
    os.environ.setdefault("MPLCONFIGDIR", str(Path(tempfile.gettempdir()) / "ece661_plot_runs_mpl"))
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    with plt.style.context("seaborn-v0_8-whitegrid"):
        figure, axis = plt.subplots(figsize=(10, 6), layout="constrained")
        colors = plt.get_cmap("tab10" if len(runs) <= 10 else "tab20")
        for index, (rows, label) in enumerate(zip(runs, labels, strict=True)):
            for key, evaluation, alpha in (("dev_loss", True, 1.0), ("train_loss", False, 0.3)):
                points = sorted(
                    (row["tokens"], row[key]) for row in rows
                    if (row.get("kind") == "eval") == evaluation
                    and row["tokens"] > 0 and row.get(key) is not None
                )
                if points:
                    tokens, losses = zip(*points, strict=True)
                    axis.plot(tokens, losses, color=colors(index % colors.N), alpha=alpha,
                              linewidth=2 if evaluation else 1, linestyle="-",
                              marker="o" if len(points) == 1 else None,
                              label=f"{label} ({'dev' if evaluation else 'train'})")
        axis.set(xscale="log", xlabel="Tokens (log scale)", ylabel="Loss",
                 title="Training and development loss")
        axis.grid(True, which="major", alpha=0.3)
        if axis.lines:
            axis.legend(frameon=True, fontsize=9, ncol=2 if len(axis.lines) > 4 else 1)
        figure.savefig(output / "loss_curves.png", dpi=180)
        plt.close(figure)


def main(argv=None):
    """Parse optional argv, generate artifacts from local runs, and return exit status."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runs", nargs="+", type=Path, required=True, help="Local run directories")
    parser.add_argument("--out", type=Path, required=True, help="Directory for generated artifacts")
    parser.add_argument("--labels", nargs="+", help="One label per run; defaults to run ids")
    parser.add_argument("--x", choices=["tokens"], default="tokens", help="Log-scaled x axis")
    args = parser.parse_args(argv)
    labels = args.labels if args.labels is not None else [run.name for run in args.runs]
    if len(labels) != len(args.runs):
        parser.error("--labels must have exactly one entry per directory in --runs")
    try:
        rows = [read_metrics(run) for run in args.runs]
        summaries = [summarize(run, label, metrics) for run, label, metrics in
                     zip(args.runs, labels, rows, strict=True)]
        args.out.mkdir(parents=True, exist_ok=True)
        plot_losses(rows, labels, args.out)
        write_tables(summaries, args.out)
    except (OSError, ValueError, yaml.YAMLError) as error:
        parser.exit(1, f"error: {error}\n")
    for filename in ("loss_curves.png", "summary.csv", "summary.md"):
        print(f"Wrote {args.out / filename}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
