# Status

## Paper

*Can Adaptive Gradient Methods Converge under Heavy-Tailed Noise? A Case Study of AdaGrad* — Zijian Liu, arXiv `2605.18694`, OpenReview `fiYjuwsbFE`.

## Repository

- Intended final name: `MachineLearning-Nerd/icml26-heavy-tail-adagrad`
- Intended URL: <https://github.com/MachineLearning-Nerd/icml26-heavy-tail-adagrad>
- Implementation: clean-room; no author implementation was released
- Maintainer attribution: `MachineLearning-Nerd <MachineLearning-Nerd@users.noreply.github.com>`

## Evidence status

| Area | Status |
|---|---|
| C1, Theorem 3.1 | `VERIFIED_SCOPED` |
| C2, adaptivity | `VERIFIED_SCOPED` |
| C3, lower-bound instance | `VERIFIED_SCOPED` |
| C4, Theorem 4.2 | `VERIFIED_SCOPED_WITH_EMPIRICAL_LIMITS` |
| C5, limitation | `DOCUMENTED_LIMITATION` |
| Overall local gate | `SCOPED_PASS` |
| Strict paper-level gate | `NOT_READY` |

The retained empirical report records 30/30 Claim 1 cells, 9/9 Claim 2 cells, and 17/18 Claim 4 cells passing the stated screens. The raw empirical JSON is not committed and was not regenerated in this clone; it is therefore not counted as fresh-clone evidence.

## Final branch set

`main`, `baseline/environment-audit`, `audit/symbolic-proof-empirical`, and `audit/rigorous-proof-empirical`. Old `orx/*` branches are retired. The branch and identity audit is in [`docs/BRANCH_AUDIT.md`](docs/BRANCH_AUDIT.md).

## Source pin

The audit targets arXiv `2605.18694v1`; source file and recorded tar hashes are in [`docs/SOURCE_MANIFEST.md`](docs/SOURCE_MANIFEST.md). The source Appendix accumulator-index typo is disclosed in the README and claim audit.

## Verification

The fail-closed local gate is [`publication_gate.json`](publication_gate.json). Run it with:

```bash
uv run --frozen python repro/src/publication_gate.py
```
