# Heavy-tailed AdaGrad — scoped audit

Paper: [Can Adaptive Gradient Methods Converge under Heavy-Tailed Noise? A Case Study of AdaGrad](https://arxiv.org/abs/2605.18694), Zijian Liu, OpenReview `fiYjuwsbFE`.

Overall: `VERIFIED_SCOPED_WITH_RETAINED_EMPIRICAL_REPORT`<br>
Strict fresh-clone gate: `NOT_READY`

The local finite and symbolic certificates are reproducible. The empirical tables are retained report evidence; their raw JSON is not committed and the sweep was not regenerated in this clone.

## Pages

| Page | Status |
| --- | --- |
| [Claim 1 — Heavy-tail rate](#/claim-1-heavy-tail-rate) | `VERIFIED_SCOPED` |
| [Claim 2 — Tail-index adaptivity](#/claim-2-tail-index-adaptivity) | `VERIFIED_SCOPED` |
| [Claim 3 — Direct lower-bound instance](#/claim-3-lower-bound) | `VERIFIED_SCOPED` |
| [Claim 4 — AdaGrad-Norm](#/claim-4-adagrad-norm) | `VERIFIED_SCOPED_WITH_EMPIRICAL_LIMITS` |
| [Claim 5 — Limitation](#/claim-5-limitation) | `DOCUMENTED_LIMITATION` |
| [Methods](#/methods) | source and evidence paths |
| [Negative controls](#/negative-controls) | local checks |
| [Conclusion](#/conclusion) | scoped release decision |
