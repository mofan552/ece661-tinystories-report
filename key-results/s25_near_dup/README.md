# S25 near-duplicate leakage check

Evaluation only: no training, no new model outputs. This check is post hoc and unregistered, and every row carries `status = "post hoc, unregistered"`.

The question is whether training stories that are near copies of validation stories could explain part of the top-K-minus-random loss differences. Such copies would bias the comparison in one direction. Top-K drops every near copy that contains a rare token. A matched random subset keeps each story with the probability that top-K keeps stories in the same length and family-size cell, which is one half overall at 50% retention. For copies with only common tokens the pattern reverses.

Data cleaning removed 6,601 training stories that exactly matched a validation story after lowercasing and whitespace collapsing (`key-results/p011_retention_curve/data_evidence/manifest.json`, `dedup`). This check looks for what cleaning could not catch: near copies, including copies that differ only in punctuation, case or a few words.

## Method

- **Similarity.** Jaccard similarity of word 5-gram sets. Text is lowercased and split by `[a-z0-9]+(?:'[a-z]+)?`, which drops punctuation and non-ASCII characters; a story shorter than 5 words is a single shingle. Shingles are compared as CRC32 hashes. Dropping characters and hash collisions can only raise similarity, so both make the check conservative.
- **Thresholds.** The primary threshold is 0.8, set in the code that ran (`PRIMARY` in `tools/aggregate/near_dup.py` at b50f19d). It is the Jaccard cutoff on word 5-grams used by Lee et al. (2022); our LSH banding is more permissive than theirs. Sensitivity thresholds are 0.5, 0.7 and 0.9, and the results are identical at 0.7, 0.8 and 0.9.
- **Full search.** All 21,990 validation stories were searched against all 2,091,561 cleaned training stories (`stories_train.jsonl`, SHA-256 `cd9d0b2a…`, see `summary.json`).
  - The search uses MinHash LSH with 256 permutations in 64 bands of 4 rows. Under ideal MinHash, a pair at Jaccard 0.5 becomes a candidate with probability 0.98, and a pair at 0.7 or above with probability near 1.
  - Every candidate was verified by exact Jaccard, and pairs at 0.5 or above were kept. 33,815 candidate pairs were checked.
  - Duke jobs 14126805 (64 CPU shards) and 14126806 (aggregate).
- **Exhaustive check on a sample.** 2,000 validation stories were sampled at random (seed 661) and given the exact Jaccard against every training story, without LSH. The job checked that all 2,091,561 training lines were read. Code `tools/aggregate/near_dup_exact.py` at 9bfedf2 (PR #20); Duke jobs 14127038 (64 CPU shards) and 14127039 (aggregate).
- **Retention and loss.** The job counts how many of a flagged story's near copies each run's training subset kept, read from the subset ID lists. It then recomputes the E3 contrasts with flagged stories excluded. Its all-story point estimates reproduce `key-results/s25_work_checks/own_k.csv` and `bootstrap.csv` to 1e-9, and the job fails otherwise.

## Results

| Threshold | Validation stories with a training near copy | Training pairs |
|---|---|---|
| 0.5 | 1 (common-only) | 1 |
| 0.7 | 0 | 0 |
| 0.8 (primary) | 0 | 0 |
| 0.9 | 0 | 0 |

**The single pair** (Jaccard 0.67; `extra/near_dup_pairs.csv`) is two story openings, not a copied story.

- Validation story `val-00009884`: 13 words, "Once upon a time, there was a boy named Timmy. Timmy loved to".
- Training story `train-01092699`: 10 words, "Once upon a time, there was a boy named Timmy."
- The training story is kept by every top-K, random and full-data run at every retention, so it cannot produce any top-K-minus-random difference (`retained.csv`: paired difference 0).

**Exhaustive sample.** For each sampled validation story, the closest training story has Jaccard median 0.045, 90th percentile 0.102, 99th percentile 0.150 and maximum 0.224. No sampled story reaches 0.3, which independently confirms the absence of near copies in the sample. Because no sampled pair reaches 0.5, the sample cannot test LSH recall on real data. Recall rests on the banding probability above and on the planted-copy tests (`tests/test_near_dup.py`).

**Prevalence bound.** The sample bounds how common near neighbours can be. If 0.15% or more of validation stories had a training neighbour at Jaccard 0.3 or above, a 2,000-story sample would show none with probability below 5%.

**Effect on the contrasts.** Excluding the one flagged story changes no contrast by more than 1.1e-6 nats per target (`contrasts.csv`, threshold 0.5).

| 50% retention, top-K minus random | All stories | Flagged story excluded |
|---|---|---|
| Overall | +0.126525 | +0.126525 |
| Common-only | -0.00766 | -0.00766 |
| Rare-containing | +0.24794 | +0.24794 |

At 0.7 and above nothing is excluded, and the retention table has no rare-containing pairs at any threshold.

## Reading

At the level of shared word 5-grams, the cleaned training pool contains no near copies of validation stories, so near-copy leakage cannot account for the top-K-minus-random differences. Undetected neighbours in the 0.3 to 0.5 band are bounded at 0.15% of stories. To move the overall +0.1265 by even 10%, those stories would need a top-K-minus-random gap of about 8.5 nats per target.

**Edited copies.** Replacing a word that occurs m times changes at most 5m of a story's n distinct shingles, so the copy keeps Jaccard of at least (n − 5m)/(n + 5m).

- Validation stories have a median of 147 shingles; the 10th percentile is 109, and only 1 story has fewer than 15 and 4 fewer than 45 (`extra/val_shingle_sizes.json`).
- At n = 147, one replaced word gives at least 0.93, and six replaced occurrences give at least 0.66. Both are found with probability at least 0.98.
- Heavier rewrites fall in the 0.3 to 0.5 band, which only the exhaustive sample measures, and it found none.

**Not covered.** Overlap that shares a plot but not wording, such as paraphrases or retellings, would need a semantic similarity measure. That was not run.

## Files

- `val_flags.csv`: one row per validation story. `max_jaccard` is the maximum over LSH-verified pairs at or above 0.5 (0 means none, not zero overlap). It also gives near-copy counts per threshold, `story_max_rank` and the group at K = 5,598.
- `retained.csv`: per threshold, tag, group, arm and seed, the near-copy pairs kept by that run's training subset.
- `contrasts.csv`: per threshold, contrast, metric and variant (`all`, `exclude_flagged`, `flagged_only`), with five-seed paired-t statistics.
- `summary.json`: inputs with SHA-256, counts and primary-threshold rows.
- `exact_sample/exact_sample.csv` and `exact_sample/exact_summary.json`: the exhaustive 2,000-story check. `lsh_max_jaccard` uses the same convention as `max_jaccard` above.
- `extra/near_dup_pairs.csv` (the one pair with both texts) and `extra/val_shingle_sizes.json` (validation shingle-set sizes). These were produced by `extra/nd_extra.py`, run as Duke job 14127151 with the 9bfedf2 code on the path.

SHA-256 of the main files matches the Duke copies in `runs/eval-20261207-near-dup/aggregate/` and `runs/eval-20261207-near-dup-exact/exact_aggregate/`:

```
c22a28cb771afd8e598ff324d403a47434430041219e12ccc7db96a72ef17aba  contrasts.csv
2ef9c9b51f83cfe7bfe958b2a7ab36afec19276afbb14fd5f6ad6081bc4cab7c  retained.csv
c042edc589b2f31bd2b941ed2f8b7b08552307678b201d8e49319206bcffc49b  val_flags.csv
936ce09237b4ead470f8dea8c415eed83cf6b12017ec25d17f3afdc8d4ee45e0  summary.json
43a2ddd4677e51a27fcb82a75abb135bf74de770296106c0481c3fcfec518955  exact_sample/exact_sample.csv
5eb65ef2257c18d88d91d42d3e87ded9390fc30ed1a5b4aad751c28f3cb7aece  exact_sample/exact_summary.json
```

Reference: Lee, K., Ippolito, D., Nystrom, A., Zhang, C., Eck, D., Callison-Burch, C., and Carlini, N. (2022). Deduplicating Training Data Makes Language Models Better. ACL 2022.
