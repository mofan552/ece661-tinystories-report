# Registration addendum 2 (2026-12-02, before any grading): judge panel

The registration says the new grading session uses the same judges as the original E1. On 2026-12-02 the judging client (Antigravity CLI 1.5.22) no longer offers Gemini 3.8 Flash or Gemini 4 Argon (its model list is served remotely and both are absent); no other access route exists here. The original panel therefore cannot be reproduced.

Panel for this session, fixed before any item is graded:
- Primary judge 1: `gemini-4-neon-high` through the same client and the same isolated, tool-free request text as before (replaces `gemini-3.8-flash-high`).
- Primary judge 2: Claude Sonnet 5.5 through the Claude Code CLI with the same isolation as before (`claude-cli/claude-sonnet-5-5`), unchanged.
- Adjudicator: `gemini-4-carbon-high` (replaces `gemini-4-argon-high`), same rule (resolves prompt-label disagreements).
- Rubric, calibration examples, item text, blinding, shuffling seed, adjudication rule and reporting are unchanged. Each client version is recorded and must stay constant within the session.

Consequences, stated in advance:
- All registered comparisons are within this session and remain valid with the new panel.
- Comparisons with the first session (transitions on byte-identical items) now mix the panel change with session effects; they are reported as such, not as repeatability.
- The panel's validity is checked inside the session by author agreement (weighted kappa on printed items, first session 0.733) and the 80 repeat items; both are reported whatever they show.
