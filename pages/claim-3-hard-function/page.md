# Claim 3 — direct Theorem 3.3 / Appendix B.1 hard instance

## Result

`VERIFIED_SCOPED`: one exact theorem instantiation passes both the direct certificate and an independent audit. This is evidence for the constructed instance, not a universal machine-checked proof of every theorem parameter.

Source scope: Section 3.2, Theorem 3.3, Appendix B Theorem B.1, Equations (19)–(29), and Lemmas B.3–B.4 of [arXiv:2605.18694](https://arxiv.org/abs/2605.18694).

## Exact configuration

```text
p=3/2, Delta=L=gamma=1, epsilon=1/50, sigma=1/25,
lambda=2/25, x1=0, q=1/4, T*=4699, horizon=9396.
```

Equation (19) gives `q=1/4` exactly. The verifier checks the hard function, all knot gradients, piecewise smoothness and nonconvexity, the unbiased oracle and p-moment budget, the updated-accumulator trajectory, the event probability, and the Equation (28)–(29) chain. Six fail-sensitive negative controls must also trigger.

## Producers

```bash
uv run --frozen python repro/src/verify_c3_theorem33_hard_instance.py
uv run --frozen python repro/src/audit_c3_theorem33_hard_instance.py
```

- Direct result: `outputs/c3_theorem33_hard_instance.json`
- Independent result: `outputs/c3_theorem33_hard_instance_audit.json`
- The independent audit reimplements the checks in binary64 without importing the verifier.

The source Appendix accumulator display contains the disclosed `r_t`/`r_s` indexing typo; the recurrence-consistent interpretation is used and recorded.
