# P012 backbone control

2026-11-16 follow-up after analysis of the first 35 runs.

Status: complete. Published-value check: passed.
Published runtime check: passed.
E3 independent-story validation NLL, all/all/all marginal, nats/token.

| Configuration minus reference | Pairs | Mean | 90% CI | 95% CI | 97.5% CI | Classification |
|---|---:|---:|---|---|---|---|
| deep_narrow | 5/5 | -0.013518920036501037 | [-0.0158532918823521, -0.011184548190649976] | [-0.016559126925051633, -0.01047871314795044] | [-0.017346388901065542, -0.009691451171936533] | equivalent |
| shallow_wide | 5/5 | 0.04133960591420953 | [0.038844210075966557, 0.0438350017524525] | [0.03808968682759508, 0.04458952500082398] | [0.03724811985014731, 0.04543109197827175] | worse |
| deep_backbone | 5/5 | 0.06482978624369325 | [0.056700654940452594, 0.0729589175469339] | [0.05424268075320775, 0.07541689173417875] | [0.0515011483857573, 0.0781584241016292] | worse |
| shallow_backbone | 5/5 | -0.033326304463368525 | [-0.0361901865828626, -0.030462422343874453] | [-0.03705612761179176, -0.02959648131494529] | [-0.03802196580953691, -0.028630643117200143] | unresolved |

New contrasts: 97.5% paired-t CI strictly inside, below, or above +/-0.03 nats.
Existing contrasts: published: 90% CI strictly inside +/-0.03; 95% CI wholly beyond a margin.

Exploratory interaction: (delta_deep_backbone - delta_shallow_backbone) - (delta_deep_narrow - delta_shallow_wide); n=5/5; mean=0.15301461665777233; 90% CI [0.14651070070670286, 0.1595185326088418]. No confirmatory interaction claim.

Whole-job SLURM ElapsedRaw / 3600, including startup, periodic evaluation and checkpoints on shared A5000 nodes. All ledger-bound attempts are summed only when every elapsed value is known; unknown is never zero-filled. Active/unresolved attempts remain pending. Session log duration is never substituted. Historical jobs each had one attempt.

All 25 runs and per-seed differences are in per_run.csv and contrasts.csv.
Every recorded attempt is in attempts.csv; unknown elapsed seconds are written as unknown.
Judge grades and overlap values are separate descriptive outputs; this build does not compute them.
