# Claim 4 — Theorem 4.2, AdaGrad-Norm

## Result

`VERIFIED_SCOPED_WITH_EMPIRICAL_LIMITS`: the source-pinned symbolic reconstruction derives

```text
O(1 / T^((p - 1)/(2p)))   for 1 < p <= 2,
```

under the paper’s bounded-above objective assumption. Eight local proof-chain checks pass, including the telescope condition and the `p>1` positivity threshold.

## How the claim is produced

`repro/src/symbolic_proof.py` reconstructs the Theorem 4.2 exponent from the `T^(1/p)` noise term, division by `T`, and the square-root step. It writes `repro/outputs/symbolic_proof.json`, which is checked by `publication_gate.py`.

The retained empirical report records 18 cells. Seventeen satisfy the upper-bound screen. The explicit exception is `p=1.2,d=1`: observed `0.0676`, predicted `0.0833`, CI `[0.0590, 0.0794]`, reported as pre-asymptotic. The raw empirical JSON is not committed and this grid was not rerun in a fresh clone.

![Claim 4 rate versus p](claim4_rate_vs_p.png)

The bounded-objective assumption is material: the proof’s telescope requires an upper bound on `f`. This page therefore does not describe the retained report as 18/18 empirical verification.
