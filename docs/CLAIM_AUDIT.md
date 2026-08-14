# Claim audit

This document separates what is checked in a fresh clone from what is only preserved from the earlier empirical run.

| Claim | Paper scope | Producer | Fresh-clone evidence | Retained empirical evidence | Final interpretation |
|---|---|---|---|---|---|
| C1 / Theorem 3.1 | Coordinate-wise AdaGrad, `p > 4/3`, rate `Õ(1/T^((3p-4)/(4p)))` | `repro/src/symbolic_proof.py`; `repro/src/verify_heavy_tail_adagrad.py` | 10 symbolic proof-chain checks; 100001-point exponent/sign audit with zero sign mismatches | 30/30 reported cells | `VERIFIED_SCOPED`; empirical raw JSON absent |
| C2 / Theorem 3.1 | No prior tail index or noise scale | `symbolic_proof.py`; `verify_heavy_tail_adagrad.py` | Algorithm signature excludes `p`/`sigma`; 768-step trajectory equivalence; p-aware negative control gap | 9/9 reported grid cells and SGD control | `VERIFIED_SCOPED`; grid is report-only |
| C3 / Theorem 3.3 and Appendix B.1 | One-dimensional algorithm-dependent lower-bound construction | `verify_c3_theorem33_hard_instance.py`; `audit_c3_theorem33_hard_instance.py` | Exact `p=3/2`, `q=1/4`, `T*=4699`, horizon 9396; hard function, oracle, trajectory, event, Eq. 28/29, and negative controls; independent binary64 audit | Not needed for the direct certificate | `VERIFIED_SCOPED`; one explicit instantiation, not a universal proof checker |
| C4 / Theorem 4.2 | Scalar AdaGrad-Norm under a bounded-above objective, rate `O(1/T^((p-1)/(2p)))` | `repro/src/symbolic_proof.py` | 8 symbolic proof-chain checks, including bounded-objective assumption | 17/18 reported cells; `p=1.2,d=1` observed `0.0676` versus predicted `0.0833`, CI `[0.0590,0.0794]`, reported pre-asymptotic | `VERIFIED_SCOPED_WITH_EMPIRICAL_LIMITS` |
| C5 / limitation | Theorem 3.1 exponent is nonpositive through `p=4/3` | `repro/src/verify_c5_limitation.py` | Exact rational sign checks at seven p values; all checks pass | No empirical result is required to establish the proof limitation | `DOCUMENTED_LIMITATION`; not an empirical-failure claim |

## Evidence production paths

- `source/main.tex` and `source/algorithms.tex` are the pinned paper inputs.
- `verify_heavy_tail_adagrad.py` produces `outputs/full_evidence.json` for finite algebra, algorithm-input, and lower-bound audits.
- `symbolic_proof.py` reconstructs the C1, C2, and C4 proof exponents and writes `repro/outputs/symbolic_proof.json`.
- The C3 verifier writes `outputs/c3_theorem33_hard_instance.json`; the independent auditor writes `outputs/c3_theorem33_hard_instance_audit.json` and checks the verifier’s bytes and stdout determinism.
- `verify_c5_limitation.py` writes `repro/outputs/claim5_limitation.json`.
- `empirical.py` and `run_all.py` are the empirical producers. Their historical report is retained in `EVAL.md` and `reports/heavy-tail-adagrad/report.md`; `repro/outputs/empirical_report_snapshot.json` explicitly marks the raw JSON as unavailable in this clone.
- `publication_gate.py` reruns only the local certificates and validates the empirical boundary. It does not claim that the retained report was freshly regenerated.

## What the evidence does not establish

The finite checks do not constitute a formal proof assistant verification of every line of the paper. The symbolic script reconstructs exponent and inequality chains. The C3 script checks one exact parameterized hard instance. The retained empirical report is not raw-data-backed in this clone. These scope limits are part of the result, not errors to hide.
