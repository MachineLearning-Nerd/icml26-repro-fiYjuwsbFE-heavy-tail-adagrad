# Claim 1 — Theorem 3.1

## Result

`VERIFIED_SCOPED`: the source-pinned local audit reconstructs the rate

```text
Õ(1 / T^((3p - 4)/(4p)))   for p in (4/3, 2].
```

This status covers the proof-exponent reconstruction and finite algebraic audit. The historical empirical report records 30/30 cells satisfying the upper-bound screen, but the raw empirical JSON is not committed and was not regenerated in this clone.

## How the claim is produced

1. `source/main.tex` and `source/algorithms.tex` provide the pinned paper formulas.
2. `repro/src/symbolic_proof.py` tracks the Appendix-A powers of `T` using exact rational arithmetic and checks 10 proof-chain identities.
3. `repro/src/verify_heavy_tail_adagrad.py` checks 100,001 exponent/sign cells, including the `p=4/3` boundary and a bad-threshold negative control.
4. `repro/outputs/symbolic_proof.json` and `outputs/full_evidence.json` are consumed by the fail-closed publication gate.

The key audited identity is `1/p - 3/4 = -(3p-4)/(4p)`. The generalized proxy stepsize improves on the naive proxy by `(2-p)/(4p)`.

## Retained report boundary

The earlier report used two objectives, three dimensions, five tail indices, 120 seeds, and bootstrap intervals. It reports 30/30 cells aligned with the upper-bound screen. Treat those numbers as retained report evidence, not a fresh-clone result.

![Claim 1 rate versus p](claim1_rate_vs_p.png)

The finite audit does not prove every line of the theorem in a proof assistant; it reconstructs the stated exponent chain and checks its declared algebraic conditions.
