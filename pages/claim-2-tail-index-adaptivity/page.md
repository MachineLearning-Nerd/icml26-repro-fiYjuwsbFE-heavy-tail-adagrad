# Claim 2 — adaptivity to tail index and noise level

## Result

`VERIFIED_SCOPED`: the clean-room AdaGrad update does not receive `p` or `sigma` as inputs, and the source-pinned audit checks the claimed rate dependence without treating those proof quantities as algorithm parameters.

## How the claim is produced

- `repro/src/symbolic_proof.py` parses the clean-room update signature and checks four adaptivity facts: no `p`/`sigma` input, monotone rate exponent, the noiseless limit, and the proof-only proxy choice.
- `repro/src/verify_heavy_tail_adagrad.py` runs 768 identical update steps under several tail indices and checks exact trajectory equivalence, while a p-aware mutation produces a nonzero negative-control gap.
- The retained report records one fixed AdaGrad configuration converging in 9/9 `(p,sigma)` cells and an SGD control with a reported 18.6x larger final metric. The raw empirical grid is not present in this clone.

The production chain is:

```text
source algorithm → AST/signature + symbolic checks → evidence JSON → publication gate
                                  ↘ retained empirical report (9-cell grid)
```

The status does not mean that the historical grid was freshly regenerated here; it means the local algorithm/proof contract passes and the report boundary is explicit.
