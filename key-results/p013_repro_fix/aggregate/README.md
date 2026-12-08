# Aggregation outputs (`p013_summary.md`, `.json`, `*.csv`)

Produced by `tools/aggregate/p013.py` (Duke job 14026045). `ARCHIVE_INDEX.json` records the commit identifiers. The `comparison_source.directory` field in `p013_summary.json` is stored as a relative path; `ARCHIVE_INDEX.json` (`redactions`) records the original file's hash.

## "Affected cells" in `p013_summary.md`
The census section lists 17 "affected cells". The list is a union over all four generation arms (PDF, ASCII, ASCII + BOS, ASCII + top-10K): it holds every printed cell where, on at least one arm, the strict and quote-unified rules give different results. The per-arm rows are in `../census/typography_only.csv`, which has 43 cell/arm rows: 14 ASCII, 11 ASCII + BOS, 14 ASCII + top-10K and 4 PDF. The supplement's count of 14 typography-only cells refers to the ASCII arm only. Both counts come from the same file, so they do not conflict.
