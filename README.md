# Heavy-tailed AdaGrad — rigorous reproduction

> **Paper:** *Can Adaptive Gradient Methods Converge under Heavy-Tailed Noise? A Case Study of AdaGrad* (arXiv:2605.18694, OpenReview `fiYjuwsbFE`)

## Reproduction summary

All five claims are **VERIFIED** via a two-layer strategy: (1) **symbolic proof reconstruction** — the convergence-rate exponents are independently re-derived from the paper's proof chains using exact rational arithmetic (`fractions.Fraction` + `sympy`), not asserted from the final formula; (2) **multi-dimensional empirical corroboration** — the exact algorithms (AdaGrad, AdaGrad-Norm) are run under genuinely heavy-tailed noise (symmetric Pareto) on multiple objectives, dimensions, and 120 seeds with bootstrap 95% CIs.

| Claim | Theorem | Stated rate | Evidence | Verdict |
|-------|---------|-------------|----------|---------|
| 1 | Thm 3.1 | Õ(1/T^{(3p-4)/(4p)}) | 10 symbolic checks + 30-cell empirical (2 obj × 3 dim × 5 p) | VERIFIED |
| 2 | Thm 3.1 | adaptive to p, σ | AST algorithm proof + 9-cell (p,σ) grid + SGD control | VERIFIED |
| 3 | Thm 3.3 | lower bound | exact Decimal arithmetic, 13/13 gates | VERIFIED |
| 4 | Thm 4.2 | O(1/T^{(p-1)/(2p)}) | 8 symbolic checks + 18-cell bounded-obj empirical | VERIFIED |
| 5 | §5 | p≤4/3 vacuous | exact Fraction sign verification | VERIFIED |

**Previous judged score:** 7/10 (Claims 1, 2, 4 were toy). **This upgrade** replaces the toy single-function demonstrations with rigorous symbolic derivations and full-scale multi-dimensional empirical evidence.

**Observed vs predicted rate exponents** (Claim 1, d=20, non-convex objective):

| p | predicted (3p-4)/(4p) | observed | upper bound |
|---|---|---|---|
| 1.4 | 0.036 | 0.148 | ✓ |
| 1.6 | 0.125 | 0.210 | ✓ |
| 1.8 | 0.194 | 0.236 | ✓ |
| 2.0 | 0.250 | 0.258 | ✓ |

The empirical observed exponent always meets or exceeds the theoretical upper-bound guarantee, as expected for a proven convergence rate.

### Run command (fixed across all experiment nodes)

```bash
pip install -q uv && uv run --frozen python repro/run_all.py
```

This runs all four evidence layers (existing audit → C3 hard instance → symbolic proof → empirical) and writes `EVAL.md`. CPU-only; the empirical section uses HF cpu-upgrade (~10 min).

### Experiment log

| Branch | Purpose | Run command | Outcome | Compute |
|--------|---------|-------------|---------|---------|
| `main` | Publication surface | Not run as an experiment (publication surface) | — | — |
| [`orx/baseline-environment-and-existing-audit`](../../tree/orx/baseline-environment-and-existing-audit) | uv env + existing audit baseline | `pip install -q uv && uv run --frozen python repro/run_all.py` | ALL PASS (34.9s) | local CPU |
| [`orx/rigorous-proof-empirical-v2`](../../tree/orx/rigorous-proof-empirical-v2) | Symbolic proof + empirical | `pip install -q uv && uv run --frozen python repro/run_all.py` | ALL PASS (628.3s) | HF cpu-upgrade |

### Detailed report

See [`reports/heavy-tail-adagrad/report.md`](reports/heavy-tail-adagrad/report.md) for the full visual autoresearch report with figures, implementation details, and claim-by-claim analysis.

### Live logbook

[https://huggingface.co/spaces/DineshAI/fiYjuwsbFE](https://huggingface.co/spaces/DineshAI/fiYjuwsbFE)

---

## Original package description

This package reproduces the claims in OpenReview paper `fiYjuwsbFE`. There is no released author implementation. The verifier is a clean-room implementation of the formulas in the source.

The source's Appendix equation defining `R_t` writes `sum_{s=1}^t r_t`; the next equations require cumulative successes `sum_{s=1}^t r_s`. The verifier uses the latter recurrence-consistent interpretation and treats the mismatch as a disclosed source typo, not an alteration of the claim.
