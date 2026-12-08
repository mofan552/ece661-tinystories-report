# Paper-cell diagnostics

All five CLIs preview by default; `--apply` writes files. Extraction is document
parsing, and pool construction makes no model calls. Only the existing judge CLI
grades the prepared pools.

- `extract_fig9_11.py`: pages 13–15; all filled rectangular continuation cells,
  printed headers, row prompt prefix match, raw text/RGB/bbox/page, explicit legend
  table and dominant colour clusters. Unknown colours remain `unmapped`.
  Readable text joins layout whitespace, normalizes NFKC and repairs letter
  hyphenation at line breaks; raw PDF text is retained. It writes the cells JSON,
  a count summary and 2× rendered page PNGs. `pymupdf==2.1` is already pinned in
  `requirements-dev.txt`.
- `build_pool.py --directory <pool>`: seed 661 shuffle; whitelisted public fields
  and 0600 private key. The key retains column, prompt, paper label and source cell.
  Unmatched prompts are recorded/excluded; unknown paper colours can still be judged
  but do not enter paper-label agreement. It reuses `judge.publish_preparation`.
  `judge.prepare` itself requires a complete, manifest-bound 54-prompt E1 generation
  set, so a paper-only subset cannot use that entry point without inventing inputs.
  Frozen prompt/rubric/calibration assets and judge implementation remain unchanged.
- `compare.py --directory <pool> --out <out>`: reads complete dual reports/verdicts
  and recomputes final labels without invoking models, rejects stale final rows,
  verifies the original E1 generation manifest/freeze/decoding, and writes:
  `agreement.csv`, `confusion.csv`, `column_success.csv`, `output_matches.csv`,
  `span_lengths.csv`, `summary.md`, `manifest.json`. Agreement is paper × rater;
  failure/partial/success have linear ordinal weights. CIs resample prompt clusters
  with all linked columns, 1000 times, seed 661, reporting undefined draws.

- `build_truncated_pool.py --directory <pool>` builds a blind pool from each model’s
  saved continuation, retaining at most as many whitespace tokens as its paired
  printed cell contains.
- `compare_truncated.py --directory <pool> --out <out>` reads saved verdicts and
  compares four labels per cell: the paper’s label, the judges’ label for the
  printed text, and their labels for the model’s length-matched and full continuations.
  It writes `transitions.csv`, `column_success_4way.csv`, `summary.md` and `manifest.json`.

Column correspondences are explicit in
`references/eval/paper_fig_columns_v1.yaml`; 2.5M→3M and 8.3M→8M are flagged
size-name mismatches, not claims of identical artifacts. GPT2-XL is a separately
identified evaluated comparator. Unknown/null mappings stay unmapped.

Exact match and LCP use whitespace tokens, preserving punctuation/case. Literal
string equality is also exported. Span-length means use the same paired subset and
whitespace units; model token counts are separate. The own output is capped at 64
model tokens and may stop at EOS. These length comparisons do not establish the
causal effect of rescoring a truncated own output. Refusals/unknown paper labels
have explicit denominators and are never converted to failures.

Pool/comparison resume requires identical input hashes and validates outputs;
changed inputs require a fresh directory. Judge resume uses its unchanged guards.
The pool manifest states required runtime agy 1.5.4 and Claude CLI 2.1.321; operator
preflight checks enforce those versions before requests.
The inherited judge report contains historical amendments from the original judging pools; that
history does not describe this new pool. Its actual runtime segments and the
paper-cell comparison manifest provide this pool's provenance.

Tests use tiny synthetic PDFs/corpora and suite-installed fake `agy`/`claude`, with
the existing launch guard. No diagnostic corpus statistics or real judge requests
are part of local implementation validation.
