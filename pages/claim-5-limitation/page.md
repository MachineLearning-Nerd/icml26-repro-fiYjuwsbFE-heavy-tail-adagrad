# Claim 5 — documented limitation

## Result

`DOCUMENTED_LIMITATION`: Theorem 3.1’s exponent

```text
(3p - 4)/(4p)
```

is nonpositive for `1 < p <= 4/3`, so the stated AdaGrad guarantee is vacuous through that threshold. This records a limitation of the proof; it does not prove that AdaGrad fails empirically below `4/3`.

## Producer

```bash
uv run --frozen python repro/src/verify_c5_limitation.py
```

The script uses exact `Fraction` arithmetic at `p = 1.1, 1.2, 1.3, 4/3, 1.4, 1.6, 2.0` and writes `repro/outputs/claim5_limitation.json`. It checks that AdaGrad’s exponent is nonpositive through the boundary, positive above it, and that AdaGrad-Norm’s exponent remains positive for the tested `p` values.

The historical empirical observations below the threshold are not used as fresh evidence here. The canonical result is the exact theoretical limitation certificate.
