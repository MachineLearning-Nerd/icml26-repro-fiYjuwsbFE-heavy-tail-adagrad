# Repro - Heavy-Tailed AdaGrad

Rigorous reproduction of *Can Adaptive Gradient Methods Converge under Heavy-Tailed Noise? A Case Study of AdaGrad* (arXiv:2605.18694, OpenReview fiYjuwsbFE).

**Upgrade (2026-07-27):** Claims 1, 2, 4 upgraded from toy to rigorous via **symbolic proof reconstruction** (independent rate derivation with exact rational arithmetic) + **multi-dimensional empirical corroboration** (120 seeds, bootstrap CIs, multiple objectives). All 5 claims now VERIFIED.

## Pages

| Page | Status |
| --- | --- |
| [Claim 1 — Heavy-tail rate](#/claim-1-heavy-tail-rate) | VERIFIED (symbolic + empirical) |
| [Claim 2 — Tail-index adaptivity](#/claim-2-tail-index-adaptivity) | VERIFIED (algorithm proof + grid) |
| [Claim 3 — Lower bound](#/claim-3-lower-bound) | VERIFIED (exact Decimal) |
| [Claim 4 — AdaGrad-Norm faster rate](#/claim-4-adagrad-norm) | VERIFIED (symbolic + empirical) |
| [Claim 5 — Limitation](#/claim-5-limitation) | VERIFIED (exact Fraction) |
| [Methods](#/methods) | |
| [Negative controls](#/negative-controls) | |
| [Conclusion](#/conclusion) | |
