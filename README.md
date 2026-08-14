# ICML 2026 — Heavy-Tailed AdaGrad

Source-pinned clean-room audit for **“Can Adaptive Gradient Methods Converge under Heavy-Tailed Noise? A Case Study of AdaGrad”** by Zijian Liu.

- Paper: [arXiv:2605.18694](https://arxiv.org/abs/2605.18694)
- OpenReview: [`fiYjuwsbFE`](https://openreview.net/forum?id=fiYjuwsbFE)
- Final repository: <https://github.com/MachineLearning-Nerd/icml26-heavy-tail-adagrad>
- Overall status: `VERIFIED_SCOPED_WITH_RETAINED_EMPIRICAL_REPORT`
- Strict paper-level status: `NOT_READY`

This repository is a clean-room implementation because no author implementation was released. It audits the paper’s formulas, proof exponents, one explicit lower-bound instance, and the retained empirical report. It does not present the retained report as a fresh-clone empirical reproduction.

## Claim ledger

| Claim | Paper result | Producer and evidence | Status and boundary |
|---|---|---|---|
| C1 / Theorem 3.1 | AdaGrad rate `Õ(1/T^((3p-4)/(4p)))` for `p > 4/3` | `repro/src/symbolic_proof.py` (10 proof-chain checks), `verify_heavy_tail_adagrad.py` (100,001-point exponent audit), retained report (30 cells) | `VERIFIED_SCOPED`; the 30 empirical cells are report-only and their raw JSON is not committed |
| C2 / Theorem 3.1 | No prior `p` or noise level is required | AST/signature audit, symbolic adaptivity checks, finite negative control, retained 9-cell grid | `VERIFIED_SCOPED`; grid is report-only |
| C3 / Theorem 3.3 / Appendix B.1 | Algorithm-dependent lower-bound construction | `verify_c3_theorem33_hard_instance.py` plus independent `audit_c3_theorem33_hard_instance.py` | `VERIFIED_SCOPED` for one exact `p=3/2` instantiation; not a universal machine-checked proof |
| C4 / Theorem 4.2 | AdaGrad-Norm rate `O(1/T^((p-1)/(2p)))` under bounded-above objective | 8 symbolic proof-chain checks; retained 18-cell report | `VERIFIED_SCOPED_WITH_EMPIRICAL_LIMITS`; report records 17/18 cells passing the upper-bound screen, with `p=1.2,d=1` pre-asymptotic |
| C5 / limitation | Theorem 3.1 is vacuous through `p = 4/3` | `repro/src/verify_c5_limitation.py` with exact `Fraction` arithmetic | `DOCUMENTED_LIMITATION`; this is a proof limitation, not evidence that AdaGrad fails empirically |

The canonical result is [`publication_gate.json`](publication_gate.json). The detailed claim-to-evidence map is in [`docs/CLAIM_AUDIT.md`](docs/CLAIM_AUDIT.md).

## What produces each result

```text
source/main.tex + source/algorithms.tex
        │
        ├─ verify_heavy_tail_adagrad.py ─────── outputs/full_evidence.json
        ├─ symbolic_proof.py ────────────────── repro/outputs/symbolic_proof.json
        ├─ verify_c3_* + audit_c3_* ─────────── outputs/c3_*.json
        ├─ verify_c5_limitation.py ──────────── repro/outputs/claim5_limitation.json
        └─ empirical.py / run_all.py ─────────── EVAL.md + report (retained report)
                                                     │
                                      publication_gate.py ── canonical gate JSON
```

The source Appendix writes the accumulator display as `sum_{s=1}^t r_t`; the following equations require cumulative `sum_{s=1}^t r_s`. The verifier uses the recurrence-consistent reading and records this source typo in every relevant audit.

## Branch map

The old automation-oriented names were normalized as follows:

| Old branch | Final branch | Purpose |
|---|---|---|
| `main` | `main` | publication surface and gate |
| `orx/baseline-environment-and-existing-audit` | `baseline/environment-audit` | environment and finite baseline audit |
| `orx/rigorous-symbolic-proof-and-empirical` | `audit/symbolic-proof-empirical` | symbolic proof reconstruction and retained empirical report |
| `orx/rigorous-proof-empirical-v2` | `audit/rigorous-proof-empirical` | rigorous proof/empirical audit history |

The final public repository has no `orx/*` branches. See [`docs/BRANCH_AUDIT.md`](docs/BRANCH_AUDIT.md) for original tips, purposes, and verification evidence.

## Reproduce the local gate

The following commands are lightweight and do not run the expensive empirical sweep:

```bash
uv run --frozen python -m unittest discover -s repro/tests -v
uv run --frozen python repro/src/verify_heavy_tail_adagrad.py --output outputs/full_evidence.json
uv run --frozen python repro/src/symbolic_proof.py --output repro/outputs/symbolic_proof.json
uv run --frozen python repro/src/verify_c3_theorem33_hard_instance.py
uv run --frozen python repro/src/audit_c3_theorem33_hard_instance.py
uv run --frozen python repro/src/verify_c5_limitation.py
uv run --frozen python repro/src/publication_gate.py
```

`publication_gate.py` is fail-closed: it checks source pins, all local certificates, the independent C3 audit, and the explicit empirical boundary. It writes identical canonical copies to `publication_gate.json`, `outputs/publication_gate.json`, and `outputs/RELEASE_CANDIDATE_READY.json`.

The full empirical producer is available but optional and expensive:

```bash
uv run --frozen python repro/run_all.py
```

It uses `T=100000`, 120 seeds, two Claim 1 objectives, three dimensions, the adaptivity grid, and the Claim 4 grid. The committed [`repro/outputs/empirical_report_snapshot.json`](repro/outputs/empirical_report_snapshot.json) deliberately records that the historical report is retained rather than regenerated in this clone.

## Source and reproduction limits

- The verifier pins the arXiv v1 source bundle by the hashes in [`docs/SOURCE_MANIFEST.md`](docs/SOURCE_MANIFEST.md). The source tar itself is not present in this clone.
- The official arXiv record may contain a later revision; this audit does not silently mix revisions.
- No author code was released; implementation choices are documented as clean-room transcriptions.
- Empirical figures and tables are retained evidence, not raw-data-backed fresh-clone evidence. Claim 4 has one explicit pre-asymptotic exception.
- The previous judged score was `7/10`; this repository does not claim a new external score.

## Citation

```bibtex
@article{liu2026adaptive,
  title         = {Can Adaptive Gradient Methods Converge under Heavy-Tailed Noise? A Case Study of AdaGrad},
  author        = {Liu, Zijian},
  journal       = {arXiv preprint arXiv:2605.18694},
  year          = {2026}
}
```

## Thank you

Thank you to **Zijian Liu** for making the paper and its mathematical construction available for study. This audit is an independent educational reproduction and is not affiliated with or endorsed by the author.

## Repository guide

- [`STATUS.md`](STATUS.md) — current handoff and verification status
- [`EVAL.md`](EVAL.md) — generated proof and retained-report details
- [`reports/heavy-tail-adagrad/report.md`](reports/heavy-tail-adagrad/report.md) — visual research report
- [`docs/PUBLICATION_GATE.md`](docs/PUBLICATION_GATE.md) — gate contract and interpretation
- [`outputs/README.md`](outputs/README.md) — legacy versus canonical evidence files
