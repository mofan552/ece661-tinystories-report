# Exact E2 overlap metrics

This stage consumes **completed generation artifacts**, not prompts plus raw
model outputs. It checks `manifest.json`, both `e2_*.jsonl` checksums and ordered
item IDs, and the shared parent `e2_samples.json`. It never loads a model.
The CLI defaults to a write-free preview; real `--apply` requires a Duke compute
allocation, the xtmp project root and an explicitly supplied committed SHA.
No implicit corpus downloads or Git operations occur.

## Metric contract

- Normalization: `rouge_score==0.1.2`, `DefaultTokenizer(use_stemmer=False)`.
  ASCII normalization follows that library, rather than Python `\w+`.
- Membership precision uses distinct tuples; clipped precision retains counts.
  Generation is always the precision denominator. F1 uses both directions.
  With no k-grams, clipped precision/F1 is zero. Membership precision/F1 is
  undefined (`nan`, `undefined=1`); `value_zero_filled` reports zero for these
  eligible rows. Exclusions remain NaN in both columns. Manifests report
  `undefined_count`, genuine empty generation counts and exclusions separately,
  with finite and zero-filled weighted means and explicit denominators.
- Fig 14: generated continuation versus its original continuation, k=2, both
  forms. The original role also supplies the self-reference baseline.
- Fig 15: leave-one-out maximum F1, k=2, **within one model, training run, sample
  set and decoding**. Original continuations have a separate neighbour set.
  Undefined pairs are counted and excluded from maxima; a query without any
  defined pair remains undefined in membership; an empty clipped query scores
  zero. Pre-generation exclusions are removed from neighbour sets. No seeds or
  decoding modes are pooled.
- Fig 16: log10(corpus occurrences / total corpus k-gram occurrences), or -10
  for an absent gram, k=2..5. CSV has one row per distinct query tuple, with
  `weight` equal to that tuple's occurrence count in the query. Plot histograms
  using these weights; this is equivalent to one observation per occurrence.
  Original-continuation baselines use the same procedure. Grams never cross
  story boundaries.
- Fig 17: exact maxima and argmax for k=2,3, both forms. Queries include the
  generated and original continuations. All models search full cleaned train
  and original V1; filtering and matched-random models additionally search their own registered subset.
  Empty/short queries retain clipped max 0, undefined membership and explicit
  undefined counts. Ties select the lowest zero-based story position **in that target corpus**;
  `story_id` preserves its stable identity. No approximate candidate stage.

CSV filenames are
`runs/eval-<date>-overlap/<model>/<train_cleaned|val|train_original_v1>_<greedy|temp1>/metrics.csv`.
Both original and generated roles appear in each file. `run_seed` means training
seed; `prompt_seed` remains the generation sampling seed. Training-subset membership of each prefix story,
exclusions and truncation flags are preserved. Source/corpus labels distinguish
`paper_original_v1`, `cleaned_cross_model` and `own_subset`; report them separately.
The aggregation tools produce plots, seed summaries and t intervals.

## Exact external tables

`ngram_tables.build_tables(factory, directory, identity)` uses a replayable
story factory. A word-only vocabulary maps strings to nonnegative int32 IDs.
Each gram is stored as a structured tuple of k IDs, **never a bare hash**.
Bounded occurrence chunks undergo `np.unique(..., return_counts=True)`, followed
by a bounded-fan-in heap merge of mmap runs. Duplicate keys have counts summed.
The `.npy` keys/counts are sorted, exact, and queried with `searchsorted`;
unknown words map to -1 and cannot collide with stored keys.

Duke outputs live at `eval/ngram/<corpus>/{vocabulary.json,k[2-5]_{keys,counts}.npy,manifest.json}`.
Corpora: `cleaned_train`, `original_v1_train`, `train_topk`, and
`train_random_s661` through `train_random_s665`. Input identities are checked
against the pinned data config and the preprocessing and subset manifests. Completed k tables are
checksum-verified and reused. An interrupted unfinished k is rebuilt; previous
completed k stages survive. A changed source requires a fresh index directory;
corrupt registered outputs fail closed.

## Duke submission examples

Set `TS_GIT_SHA` and `TS_CODE_DIR` for the deployed snapshot and submit from the
login gateway. Both wrappers request 32 CPUs and 128G on the `compsci-gpu`
partition without a GPU allocation.

```bash
sbatch code/main/jobs/eval_ngram_index.sbatch --corpus all

# Benchmark first: use the actual full story count from the matching index manifest.
# Benchmark directory must be dedicated; run.json records this benchmark invocation.
sbatch code/main/jobs/eval_overlap.sbatch benchmark \
  --queries /cluster/storage/userid/ece661_tinystories/runs/eval-20261109-generate/released_1m/e2_greedy.jsonl \
  --benchmark 100 50000 --total-stories FULL_CORPUS_STORY_COUNT \
  --out /cluster/storage/userid/ece661_tinystories/runs/eval-20261109-benchmark/benchmark.json

# Replace MODEL_KEY with one exact generation model directory name; repeat per run.
# Arrays must have contiguous, zero-based IDs and step 1.
sbatch --array=0-7 code/main/jobs/eval_overlap.sbatch \
  /cluster/storage/userid/ece661_tinystories/runs/eval-20261109-generate MODEL_KEY \
  --stage compute --run-id eval-20261109-overlap

# Submit after all eight compute partitions complete successfully.
sbatch code/main/jobs/eval_overlap.sbatch \
  /cluster/storage/userid/ece661_tinystories/runs/eval-20261109-generate MODEL_KEY \
  --stage reduce --shard-count 8 --run-id eval-20261109-overlap
```

Without arrays, `--stage all` computes and reduces a single partition. Every
partition scans the source stream, tokenizing only its assigned story positions
(`position % shard_count`). Each group/corpus/k/partition is independently
checkpointed; restart verifies identity and payload hashes before skipping it.
An interrupted unfinished partition restarts that partition, not other finished
work. Reduction rejects missing, duplicate, incompatible or corrupt shards and
incomplete corpus coverage. CSV publication is atomic and checksum-registered.
To use another shard count/size, choose a fresh overlap run ID.

The benchmark uses the first 100 eligible continuations from the supplied JSONL,
scans exactly 50,000 stories per k, and records wall time plus **process lifetime
peak RSS**, including imports. Extrapolation is linear for the same query count;
it is an estimate, not a measured full run. Real corpus, long continuations,
query overlap and filesystem costs must be measured on Duke. Do not use the
small synthetic timing as a production runtime prediction.

## Memory model

Let S=story shard size (default 4096), B=query batch (32), U=query tuple union,
V=word vocabulary, and M=matched story/tuple pairs in one shard. Search keeps
O(U + query counts + S story text + M postings + B*S) memory. Two int64 overlap
buffers use `2*32*4096*8 = 2,097,152` bytes. A compact posting's index/count arrays
use about 12M bytes, with additional Python construction/object overhead. Rows
are released after each shard. Two million stories increase scan time, not a
2M-by-query resident matrix. Subset selection additionally holds exact selected
story IDs (O(subset size)); vocabulary and input-page caching also consume RAM.

External sort memory is O(V + chunk_size*k + merge_fan_in + merge_buffer), plus
NumPy sorting workspace and mmap pages. At one million occurrences, raw keys
use 8–20 MB for k=2..5 and int64 counts use up to 8 MB; `np.unique` needs extra
working arrays. Scratch/final disk is proportional to distinct tuples and merge
levels, and can be large for all eight corpora. The implementation is CPU
streaming; requesting 32 CPUs does not imply a 32-way speedup of the Python heap
merge. Actual RSS, scratch capacity and extrapolated time are benchmark checks.

Synthetic tests compare both forms with brute force and the pinned ROUGE scorer,
exercise ties, source-including original baselines, empty outputs, external
merge boundaries, shard resume/reduction, generation integrity and tidy CSVs.
Published overlap metrics are in `key-results/p005_reproduction/overlap_per_run.csv`.

Metric/shard identities use the v2 empty policy and reject older cached results;
use a fresh overlap run directory after this revision.

## E3 subgroup token NLL

`token_loss.py` evaluates all **21,990 official val stories**, independently,
using the validation token stream and the same tokenizer as training. It
excludes each story's first token, scores positions 1 through 511 at most, and
never appends a replacement EOS at a truncated boundary. Right padding is masked
and never enters the loss, cache or denominator. The model is in eval mode;
logits, cross entropy and all sums use float32. No training is performed.

`references/eval/e3_groups_v1.yaml` specifies K*=5598, EOS, full-story group rules,
512-token context and val whitespace-word terciles. It pins the validation and
cleaned-train source hashes from the local manifest. The published freeze in
`key-results/p005_e3_released/e3_groups_v1.json` records the rank and count hashes
and length tercile edges of 137 and 168 words.
The Duke preflight verifies the actual rank/count/max-rank/report hashes against
**both** manifest registrations, validates the current cleaned-train provenance
and exact zero-based training vocabulary ranks, then atomically freezes those hashes and
val quantiles in `$TS_ROOT/runs/e3_groups_v1.json` **before scoring**. Every model
and later evaluation run uses this same freeze; source or policy drift fails.
Terciles use NumPy linear quantiles, with ties assigned to the right; duplicate
edges retain empty strata. Story groups use the entire untruncated story,
including rare or unseen tokens beyond position 511, excluding terminal EOS.

Each model directory is
`$TS_ROOT/runs/<run_id>/<model_key>/`. Its `summary.csv` has 24
story×target×tercile cells and 36 marginal rows (60 rows total). `all` selects a
marginal on any axis. Mean NLL is token-weighted, natural log, with blank means
for empty cells; `story_count` counts distinct stories **contributing a scored
target to that row**. Story counts across different target groups are not additive.
The manifest separately counts first-token exclusions, truncated stories/tokens,
scored EOS and EOS lost to truncation. EOS and unseen-in-cleaned-train targets
are disjoint; unseen overrides rank, and structural EOS overrides count zero.

E3 measures per-story NLL over each story's first 512 tokens, excluding its first
token, with token-weighted aggregation. Training-time dev loss uses packed
contexts and defines a different metric; the two must not be compared directly.

Caches contain `nll.npy` (float16), `offsets.npy` (N+1 target offsets),
`target_ids.npy`, story IDs, whitespace lengths, full-story max ranks and frozen
group assignments. `group_sums.npy` (float32 per story and target group) and
`group_counts.npy` retain sufficient statistics so `summarize(load_cache(path))`
reproduces the original table **exactly**, without float16 rounding of the
published sums. `regroup_cache(cache, ranks, counts, k, eos, length_edges)` can
change K/length strata without loading weights. Newly regrouped token sums use
the cached float16 NLL and therefore include its quantization; original frozen
summary sums retain float32 precision. The manifest binds rank/count array hashes
and EOS; regrouping rejects changes to any of these. Public `load_cache` requires
a completed manifest and verifies every registered batch and output checksum
before returning arrays with this provenance. Bare arrays are not verified caches.

Durable `batches/batch_<first_story>.npz` files allow interrupted GPU passes to
restart from the first uncommitted batch. Each batch and final output has a
registered SHA256. A model marked done is skipped only after checking all output
hashes and complete coverage, **before loading its weights**. Changed checkpoint,
source, SHA, policy or execution parameters require a fresh run ID; corrupt
registered outputs fail closed. Final cache/CSV publication can resume from the
batch files without a GPU pass. Orphan unregistered batches may be recomputed.
The parent and each model have `run.json`; manifests bind the supplied committed
SHA, actual local/released weight hashes, data/rank hashes, tokenizer proof and
counts. Released models reuse round-two checks of exact vocab mapping, ordered
BPE merges and EOS. GPT2-XL is excluded.

Offline planning (write-free):

```bash
PYTHONPATH=code/main .venv/bin/python -m tinystories.eval.token_loss all
```

For submission on Duke, set `TS_CODE_DIR` and `TS_GIT_SHA` for the deployed snapshot. The wrapper requests one A5000 and configures all HF caches at xtmp.
The matrix has exactly the seven released TinyStories models and 35 final runs.

```bash
sbatch code/main/jobs/eval_token_loss.sbatch released_1m \
  --run-id eval-20261109-token-loss
# Or score every eligible model sequentially in one allocation:
sbatch code/main/jobs/eval_token_loss.sbatch all --run-id eval-20261109-token-loss
```

CLI execution is dry-run by default; `--apply` additionally requires an allocated
Duke SLURM GPU, a compute-node identifier, the xtmp root and a supplied 40-character
committed SHA and explicit `--run-id`. The sbatch wrapper requires `--run-id` or
`TS_RUN_ID` (the CLI argument takes precedence) and passes the value unchanged;
reuse it across requeues, including after midnight. A verified completed model
also repairs a stale model `run.json` to `done` before being skipped. Caches from
before rank/count/EOS provenance was registered require a fresh run ID.
No Git operation or corpus download is performed by this stage.
Published E3 results are in `key-results/p005_e3_released/summary.md` for the released
models and in the architecture and vocabulary-filtering `e3_overall.csv` tables for the trained models.

## Paper-only generation and printed likelihood

`generate --sets e1_paper` uses the original 24 paper prompts. The set
`e1_paper_ascii` uses the ASCII copy bound by `references/eval/freeze_p013.json`.
Both use E1's fp32 greedy 64-token cap and EOS stop. Add `--bos` to prepend
50256, or `--vocab-mask top10k` to restrict the next-token distribution.
The options can be combined. Each paper arm writes standard E1 records to
`$TS_ROOT/runs/<run-id>/outputs/<model>/<set>[__bos][__top10k]/e1.jsonl`.
Its adjacent manifest records the set, BOS setting, vocabulary and input
hashes. Original sets keep their previous defaults and publication paths.

`printed_likelihood --boundary-rule joint_encoding_v2` enables the repaired
diagnostic. Its defaults are `--quotes as_printed --separator B1 --vocab-mask full`
with BOS off. Use `--quotes ascii` to change the four typographic quotes in
both texts. B1 inserts one space except before a leading comma. B2 uses a
blank line for f9_05, f9_06, f11_01, f11_03 and f11_05. B3 also inserts a
period and a blank line for f9_07. All tokens after the original prompt token count in the joint BPE sequence
are scored, including separator tokens. A changed prompt token sequence is
flagged. For B2 and B3, printed rows also report the post-separator span:
a token overlapping continuation text belongs to that span. Post-separator
first-divergence indices start at zero within that span.

The primary arm reads original E1 IDs from
`--greedy-dir/<model>/e1.jsonl`. The Duke default for `--greedy-dir` is
`$TS_ROOT/runs/eval-20261109-generate-v2`; an operator can supply the
staged historical `outputs` directory instead. Each other arm requires
`--generation-root/<model>/<set>[__bos][__top10k]/{e1.jsonl,manifest.json}`.
The default root is `$TS_ROOT/runs/eval-20261203-p013-generate/outputs`.
The likelihood job verifies completion, row count, file hash, snapshot SHA,
model identity, frozen prompts and exact decoding variant. Controls are scored
under the prefix used for generation, up to the printed target count or EOS.

Plain-PDF, BOS and top-10K generations for the eight printed columns supply
greedy controls for the matching likelihood arms. The prefix census compares
the historical PDF outputs with the registered ASCII, ASCII+BOS and
ASCII+top-10K arms. The regenerated plain-PDF outputs also supply the
byte-identity check.

Top-10K jobs read `data/processed/token_counts.npy` on Duke and check both
count registrations in the processed manifest. Frequency ties use ascending
token ID. Structural EOS is added to the 10,000 lexical IDs. The manifest
contains the count SHA-256, the source training-stream identity and the
allowed IDs. A masked-out target has probability zero, log-probability
`-inf`, a blank rank, and contributes zero to top-5 and argmax shares.
Cell and column means use supported tokens only; an empty mean is blank.
Median non-argmax rank uses ranked non-argmax targets. The column CSV records
`out_of_mask_tokens` and `out_of_mask_cells`. GPT2-XL under this
TinyStories-frequency mask has `mask_out_of_domain=True`.

The likelihood directory is
`$TS_ROOT/runs/<run-id>/outputs/<quotes>_<separator>_bos_<off|on>_<vocab>/`.
Each arm writes resumable state, a manifest, three CSVs and `gate.json`.
The column CSV has one row per column, source and `cell_scope`:
`all` includes 24 cells; `excluding_editorial` removes `f10_r05_c03`
from its column for both sources. Every metric is recomputed in each
scope. Fully-argmax shares use nonempty spans. Token and cell rows carry
`has_editorial_marker`. The `post_sep_*` metrics apply to B2/B3 printed
rows. In the primary
arm, strict word prefixes are recomputed from the stored E1 JSONL. The gate
checks the actual target IDs and every argmax, records failing cell IDs and
blocks score publication on a mismatch. For the canonical figure input it
also checks the expected 21 strict matches. Other arms mark the gate
`not_applicable`. Omitting the boundary flag selects the historical
independent-encoding rule.

The generation and likelihood wrappers accept `--p013-matrix` with a
one-based SLURM array index. Set `TS_CODE_DIR` and `TS_GIT_SHA` to the
deployed snapshot path and its full SHA. Generation rows 1–64 cover all
eight prompt/BOS/vocabulary combinations for each of eight released columns,
including GPT2-XL. Rows 65–94 regenerate both plain prompt sets for the 15
trained models. Likelihood rows 1–24 each score the eight columns. This
submission sequence lets the own-model rows run independently of likelihood.

```bash
jobs="$TS_CODE_DIR/code/main/jobs"
gate=$(sbatch --parsable --export=ALL --array=1 --time=02:00:00 \
  "$jobs/eval_printed_likelihood.sbatch" --p013-matrix)
released=$(sbatch --parsable --export=ALL --array=1-64%4 --dependency="afterok:${gate%%;*}" \
  "$jobs/eval_generate.sbatch" --p013-matrix)
sbatch --parsable --export=ALL --array=65-94%4 --dependency="afterok:${gate%%;*}" \
  "$jobs/eval_generate.sbatch" --p013-matrix
sbatch --parsable --export=ALL --array=2-24%4 --time=02:00:00 --dependency="afterok:${released%%;*}" \
  "$jobs/eval_printed_likelihood.sbatch" --p013-matrix
```
