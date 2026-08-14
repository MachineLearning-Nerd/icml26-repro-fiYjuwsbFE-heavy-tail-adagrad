# Heavy-tailed AdaGrad — audit index

Audit of [*Can Adaptive Gradient Methods Converge under Heavy-Tailed Noise? A Case Study of AdaGrad*](https://arxiv.org/abs/2605.18694) by Zijian Liu (`fiYjuwsbFE`).

**Overall:** `VERIFIED_SCOPED_WITH_RETAINED_EMPIRICAL_REPORT`<br>
**Strict fresh-clone gate:** `NOT_READY`

The local certificates are reproducible. The historical empirical report is retained, but its raw JSON is not committed and was not regenerated in this clone.

| Page | Status |
| --- | --- |
| [Claim 1 — Heavy-tail rate](#/claim-1-heavy-tail-rate) | `VERIFIED_SCOPED` |
| [Claim 2 — Tail-index adaptivity](#/claim-2-tail-index-adaptivity) | `VERIFIED_SCOPED` |
| [Claim 3 — Direct hard instance](#/claim-3-hard-function) | `VERIFIED_SCOPED` |
| [Claim 3 — Historical lower-bound page](#/claim-3-lower-bound) | historical locator |
| [Claim 4 — AdaGrad-Norm rate](#/claim-4-adagrad-norm) | `VERIFIED_SCOPED_WITH_EMPIRICAL_LIMITS` |
| [Claim 5 — Limitation](#/claim-5-limitation) | `DOCUMENTED_LIMITATION` |
| [Methods](#/methods) | source and evidence paths |
| [Negative controls](#/negative-controls) | local tests and rejected mutations |
| [Conclusion](#/conclusion) | scoped release decision |

See the repository [README](https://github.com/MachineLearning-Nerd/icml26-heavy-tail-adagrad) for the citation, thank-you note, branch map, and exact reproduction commands.
