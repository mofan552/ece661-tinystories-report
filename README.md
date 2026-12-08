# The Cost of Vocabulary Filtering in TinyStories

Code and aggregated results for the ECE 661 (Duke, Fall 2026) final project of Group 7: Jackel Li, Ruxin Xue and Yuhang Sun. The report and its supplementary material are submitted separately.

## Contents

| Path | Contents |
|---|---|
| `code/main/` | Data preparation, vocabulary filtering, training and evaluation code, configurations and Slurm job scripts |
| `code/scratch/` | Helper scripts for report tables and single checks |
| `tools/` | Result aggregation, LLM judging, checks of the paper's Figures 9–11 and the penalty-location analysis |
| `delivery/report/figures/make_figures.py` | Renderer for the report's figures and tables |
| `references/` | Frozen prompts, rubrics and evaluation configuration |
| `key-results/` | Aggregated results behind the numbers in the report |

## Pipeline

1. Prepare data with `code/main/jobs/prepare_data.sbatch` and build the training subsets with `code/main/jobs/filter_data.sbatch`.
2. Train with `code/main/jobs/train.sbatch`.
3. Generate continuations with `code/main/jobs/eval_generate.sbatch`.
4. Judge the continuations with `tools/judge/judge.py`.
5. Aggregate results with `tools/aggregate/aggregate.py`.
6. Render figures and tables with `delivery/report/figures/make_figures.py`.

## Install

Python 3.12:

```
python -m pip install torch==2.11.0 --index-url https://download.pytorch.org/whl/cpu
python -m pip install -r code/main/requirements.txt pymupdf==2.1
```

## Notes

- Training, generation and judging ran on a Slurm GPU cluster. Model weights, the tokenized corpus, per-run logs and raw generation and judging outputs are not in this repository.
- The personal cluster storage root is written as `/cluster/storage/userid` throughout. Recorded SHA-256 digests refer to the files as published here.
- The provenance tables in `key-results/p005_reproduction`, `key-results/p006_architecture` and `key-results/p007_vocab_filtering` list four design notes by name and SHA-256; the notes themselves are not included.
- This repository is a single snapshot of the final code. Commit identifiers printed in the supplement refer to the development history.
- License: MIT (`LICENSE`).
