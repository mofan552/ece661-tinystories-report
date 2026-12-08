# Frozen evaluation inputs and generation

`freeze_v1.json` binds all five YAML inputs before real generation. There are
24 paper prompts (9 factual, 9 reasoning, 6 context tracking), 30 new E1 prompts,
54 E1 rubrics, 50 C9 beginnings (44 verbatim upstream + 6 new), and independent
calibration (3 examples per E1 category; 3 per C9 score category). Physical line
numbers refer to `pdftotext -layout` output, counting newline characters rather
than treating form feeds as extra lines. Wrapped words are dehyphenated and
layout whitespace is collapsed. Quotation glyphs/case/punctuation are preserved.
The freeze records no manual color verification of the extracted prompts or rubric targets.

Generation is Duke-only and dry-run-safe:

```bash
PYTHONPATH=code/main .venv/bin/python -m tinystories.eval.generate all --sets e1,e2,c9
# Example submission on Duke from the deployed snapshot:
# sbatch --export=ALL,TS_GIT_SHA=<40-char-sha> code/main/jobs/eval_generate.sbatch released_1m --sets e1,e2,c9 --run-id eval-20261109-generate
```

All eight released Hugging Face revisions are pinned to immutable 40-character
commit SHAs in `code/main/configs/eval_models.yaml`. Loading a floating/TODO revision fails. The registry
includes all 35 matrix runs and reads their trusted `final/state.pt`, validating
effective training config hashes and subsets; checkpoint weights are not HF
`save_pretrained` directories. GPT2-XL is E1-only. Its tokenizer comes from the
same pinned GPT2-XL revision. For every other released model, its tokenizer is loaded at the model revision
and its sorted token-to-ID mapping hash, ordered BPE merges hash and EOS ID
are verified against the pinned training tokenizer before loading weights. Our
checkpoints use that pinned tokenizer. The verification is stored in the
generation manifest; GPT2-XL has a separate E1-only identity.
`matrix_eval_generate.txt` provides one model per job. The job uses A5000, fp32,
8 CPUs and HF caches on xtmp. Use batch size 1 if measured GPU RAM requires it;
no GPU RAM/runtime claim was measured locally.

Before any generation, the job verifies corpus/subset source hashes and screens
all **36 new prompts** (including C9 additions) against cleaned train and val.
`contamination_report.json` retains six-word hits, count totals, separate explicit
boilerplate hits, full normalized-prompt hits and the nearest three texts per
split. The gate blocks a single-story 12-word overlap, at least 30% coverage
of prompt six-word span positions by one story, or a whole normalized-prompt
substring. Boilerplate never masks those conditions. Weak formulaic six-word
hits are retained without blocking. The v2 gate identity rejects old screen
caches; use a fresh run after reviewing blocked matches. A lexical screen is not proof of
novelty. A failed overlap gate prompted a correction before generation.

All models share seed-661 E2 reservoir ID lists: 100 cleaned train + 100 cleaned
val + 100 ORIGINAL V1 train stories. Exact whitespace-word 40% prefixes preserve
source character offsets. Vocabulary-filtering subset memberships map cleaned IDs through source IDs;
original source stories absent from cleaned train are false for every subset.
Exclusions are retained, not silently replaced. The shared list and corpus hashes
are immutable within a run and protected by a lock across parallel model jobs.
The V1 source revision is inherited from the pinned training data manifest/config;
no data download occurs in this evaluator.

E1 greedy gets 64 new tokens, EOS only. E2 greedy/temp1 use
`min(256, 512-prefix_tokens)`; full prefixes are never truncated. C9 uses 3 draws
(seeds 0/1/2) and at most `min(400, 512-prefix_tokens)` new tokens. Per-item
sampling generators are independent of batch composition. All controls, token
IDs/counts, stop reason, reference length, context cap flags and actual length
truncation are recorded. Decoding explicitly uses `skip_special_tokens=True`
and `clean_up_tokenization_spaces=False`; genuine empty generations are counted
separately from exclusions in output entries; metrics score `completion`, not prefix+continuation.
Completed outputs skip only after exact expected IDs, row counts, input identity
and output hashes verify. Partial output+manifest publication has a recoverable
staged transaction; corrupt/stale files fail closed instead of being overwritten.
Shared and per-model `run.json` record command, SHA, seed, remote directory and
status; the shared record aggregates only jobs requested so far.

See `tools/judge/README.md` for local grading and `reproduction_deviations.md`
for the reconstruction boundaries. The published E1, E2 and C9 results are in
`key-results/p005_reproduction/`. No human judge audit was completed.
