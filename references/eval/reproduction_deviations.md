# Reproduction deviations

| Component | Paper / requested comparison | This reconstruction |
|---|---|---|
| E1 | Figs 9–11 qualitative continuations, mostly temperature 0 | Greedy, 64 new tokens, EOS only; all 7 releases plus GPT2-XL and 35 runs |
| Missing panels | Instruct models elsewhere in paper | Instruct panels omitted; no claim of their reproduction |
| E2 prefix | Approximately 40%, unit not specified | floor(0.4 × whitespace words), exact character offsets |
| E2 decoding | Not fully specified | Greedy primary; unfiltered temperature-1 sensitivity, per-prompt seed |
| E2 corpus | Original TinyStories V1 | Separate original-V1 train track and cleaned train/val comparison tracks; provenance pinned to the training data manifest |
| Context | Different released model capacities | Common 512-token ceiling; no prefix clipping; explicit exclusions/caps |
| C9 | Ten draws per evaluation beginning | Fifty beginnings × three draws × 42 models = 6,300 completions before exclusions |
| C9 cap | Story completion | Up to 400 new tokens, further limited by common context ceiling |
| Judge | Paper GPT-4 | Flash and Sonnet with Argon adjudication; grammar/creativity/consistency and explicit plot score. Paper-prompt follow-up session (P013): Gemini 4 Neon and Sonnet with Gemini 4 Carbon adjudication (preregistration addendum 2) |
| Judge fallback | Tool-free independent grading | Empty plan response permits only a temporary verdict-file write in accept-edits; CLI cannot prove tool denial |
| Human validation | Human grading | No human judge audit was completed |
| Prompt novelty | New prompts | Frozen before generation; lexical six-word screen and nearest matches, not proof of novelty |
| Metrics / statistics | Figs 14–17, five-seed inference | Per-run overlap metrics and condition summaries are published in `key-results/p005_reproduction/` |
