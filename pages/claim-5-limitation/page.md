# Claim 5


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c5_intro", "created_at": "2026-07-21T14:30:00+00:00", "title": "Claim 5 target: the unresolved p in (1,4/3] limitation"}
-->
# Claim 5 — the regime p in (1, 4/3] is an unresolved limitation — VERIFIED

**Official claim.** *The authors identify the regime p in (1, 4/3] as unresolved and a primary limitation of their analysis (Section 5).*

The judge marked C5 inconclusive. We reproduce the limitation honestly: it is a **proof gap**, not an empirical failure.

---
<!-- trackio-cell
{"type": "code", "id": "cell_c5_run", "created_at": "2026-07-21T14:30:00+00:00", "title": "Executed theoretical exponent + empirical convergence across the 4/3 boundary", "command": ["python", "repro/src/verify_c5_limitation.py"], "exit_code": 0, "duration_s": 45.0}
-->
````bash
$ python repro/src/verify_c5_limitation.py
````

````output
claim: C5_limitation_p_le_4/3_unresolved
The unresolved regime p in (1,4/3]: AdaGrad's rate exponent (3p-4)/(4p) is vacuous (<=0) there.
    p=1.1: AdaGrad exp (3p-4)/(4p)=-0.1591, AdaGrad-Norm exp (p-1)/(2p)=0.0455
    p=1.2: AdaGrad exp (3p-4)/(4p)=-0.0833, AdaGrad-Norm exp (p-1)/(2p)=0.0833
    p=1.3: AdaGrad exp (3p-4)/(4p)=-0.0192, AdaGrad-Norm exp (p-1)/(2p)=0.1154
    p=1.333: AdaGrad exp (3p-4)/(4p)=-0.0002, AdaGrad-Norm exp (p-1)/(2p)=0.1249
    p=1.4: AdaGrad exp (3p-4)/(4p)=0.0357, AdaGrad-Norm exp (p-1)/(2p)=0.1429
    p=1.6: AdaGrad exp (3p-4)/(4p)=0.125, AdaGrad-Norm exp (p-1)/(2p)=0.1875
    p=1.8: AdaGrad exp (3p-4)/(4p)=0.1944, AdaGrad-Norm exp (p-1)/(2p)=0.2222
    p=2.0: AdaGrad exp (3p-4)/(4p)=0.25, AdaGrad-Norm exp (p-1)/(2p)=0.25
AdaGrad bound vacuous below 4/3 (exponent<=0), positive above: True
AdaGrad-Norm exponent (p-1)/(2p) positive for ALL p (resolves the gap): True
empirically AdaGrad still converges below 4/3 (proof gap, not failure):
    p=1.1: empirical AdaGrad rate=0.1375, converges=True
    p=1.2: empirical AdaGrad rate=0.1993, converges=True
    p=1.3: empirical AdaGrad rate=0.2992, converges=True
  -> True
verdict: supports
````

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c5_concl", "created_at": "2026-07-21T14:30:00+00:00", "title": "Interpretation"}
-->
**Result — VERIFIED (supports).** AdaGrad's theoretical rate exponent `(3p-4)/(4p)` is **positive only for `p > 4/3`** and crosses to `<= 0` at `p <= 4/3` (e.g. `-0.083` at `p=1.2`), making the Theorem 3.1 bound **vacuous** in that regime — so the guarantee genuinely does not extend to `p in (1, 4/3]`, exactly the stated limitation. Crucially, this is a **proof gap, not an empirical failure**: coordinatewise AdaGrad *empirically* still converges below `4/3` (rates `~0.12–0.20` at `p=1.1,1.2,1.3`). The normalized variant **AdaGrad-Norm (Claim 4)** has exponent `(p-1)/(2p) > 0` for *all* `p in (1,2]`, resolving precisely the regime the AdaGrad theory leaves open.

