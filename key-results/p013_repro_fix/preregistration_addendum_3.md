# Registration addendum 3 (2026-12-02, before any grading): status of the addenda, a crossed display check, and reporting rules

## Status of the addenda
The original registration file remains byte-identical. Addenda 1-3 amend or clarify the protocol after the first census and the first likelihood runs were inspected and before any follow-up grading. Addendum 1 records implementation decisions and their measured consequences; addendum 2 replaces unavailable evaluators; this addendum adds one check and fixes reporting rules. The study remains a post hoc follow-up to the original evaluation. A deterministic rerun verifies computational reproducibility; it supplies no new independent observations.

Chronology (all on 2026-12-02): registration committed (ed80aba) before any job; first jobs on commit 61c2043 (gate, generation, 24 likelihood arms, census v1) seen; code reviews; addendum 1 (no census flag changed by the boundary fix); judge models found unavailable; addendum 2; this addendum; then the frozen final commit, the rerun and the only grading session.

## Wording corrections to addendum 2 and the registration
- Replace "the printed-text pair bounds the judge-view part" by: "Printed-text pairs measure joint prompt-and-completion typography sensitivity on the published completions. Generated PDF-versus-ASCII contrasts combine changes in generated text with changes in its presentation to judges. No numerical bound or subtraction correction is inferred from the printed-text comparison."
- Replace "All registered comparisons are within this session and remain valid with the new panel" by: "Primary contrasts are estimated within the new session under the replacement panel; their interpretation is conditional on this panel and rubric. Cross-session transitions describe combined evaluator and session changes."
- The sentence cut is called a punctuation-based cut.

## Added check: crossed display (released columns, full outputs, 14 changed prompts)
Each released column's full output generated from the ASCII prompt is also graded displayed with the PDF prompt, and each full output generated from the PDF prompt is also graded displayed with the ASCII prompt (8 x 14 x 2 = 224 extra presentations). This crosses generation prompt with displayed prompt, so differences in generated text (same display) and in display (same completion bytes) are reported separately, with their interaction. Scope: released columns, full outputs, changed prompts only.

## Reporting rules (fixed now)
- Report finite-set census results first; the sign test is a description of the 12 opening-quote prompts, and "not consistent" means "did not meet the registered criterion".
- Every judged comparison is reported under each primary judge separately and under the final panel; disputed-item sensitivity is shown.
- A reconciliation table goes from logical slots (1,786 study presentations + 80 repeats + 224 crossed presentations) to unique texts, judge calls, reused ratings, missing judgments and each analysis denominator; reused ratings keep each logical cell's weight.
- Repeat agreement is scoped to released full outputs on unchanged prompts.
- Top-10K: report impossible-sequence counts (printed cells containing an out-of-mask token) next to the finite-token diagnostic; the allowed-ID set, counting corpus and tie rule are archived.
- Cross-session transitions on byte-identical items: reported for Sonnet alone and for the final panel, as combined evaluator-and-session change.
- The 20 filtering/control and 10 follow-up architecture models keep only original-protocol paper-prompt numbers; captions say so.
- A human-labelled rubric check is not possible within this team's time; the separate human audit sheet remains open for teammates.
- The grading pool binds the SHA-256 of the registration and all addenda.
