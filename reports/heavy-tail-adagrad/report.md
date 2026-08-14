## Heavy-tailed AdaGrad — scoped reproduction report

![Claim 1 rate versus p](images/claim1_rate_vs_p.png)

This report audits *Can Adaptive Gradient Methods Converge under Heavy-Tailed Noise? A Case Study of AdaGrad* by Zijian Liu ([arXiv:2605.18694](https://arxiv.org/abs/2605.18694)). It is a clean-room implementation: no author implementation was released.

### Release status

The local gate is `SCOPED_PASS`, with overall status `VERIFIED_SCOPED_WITH_RETAINED_EMPIRICAL_REPORT`. The symbolic and finite certificates are reproducible from the pinned source. The empirical tables and figures below are retained from an earlier run; the raw empirical JSON is not committed and the sweep was not regenerated in this clone. The strict paper-level gate is therefore `NOT_READY`.

### Claim-to-evidence map

| Claim | Local producer | Retained report | Assessment |
|---|---|---|---|
| C1 / Theorem 3.1 | 10 symbolic proof-chain checks and a 100001-point exponent audit | 30/30 reported cells | `VERIFIED_SCOPED`; report-only empirical layer |
| C2 / adaptivity | signature/trajectory audit, negative control, and symbolic checks | 9/9 reported grid cells plus SGD control | `VERIFIED_SCOPED`; report-only grid |
| C3 / Theorem 3.3 | exact `p=3/2` hard instance plus independent audit | not required for direct certificate | `VERIFIED_SCOPED` for one explicit instance |
| C4 / Theorem 4.2 | 8 symbolic proof-chain checks | 17/18 reported cells; `p=1.2,d=1` is pre-asymptotic | `VERIFIED_SCOPED_WITH_EMPIRICAL_LIMITS` |
| C5 / limitation | exact rational threshold check | not required | `DOCUMENTED_LIMITATION` |

### Claim 1 — AdaGrad rate

Theorem 3.1 states `Õ(1/T^((3p-4)/(4p)))` for `p > 4/3`. The symbolic producer follows the Appendix proof chain: the proxy-step choice gives the cross-term exponent `1/p - 1/4`; recovering the gradient norm and dividing by `sqrt(T)` gives `1/p - 3/4`, equal to the negative of the stated rate exponent. The finite audit checks the threshold at `4/3`, the `p=2` value `1/4`, and a bad-threshold negative control.

![Claim 1 convergence curves](images/claim1_convergence_curves.png)

The retained run used two objectives, dimensions `1,10,20`, five tail indices, 120 seeds, and bootstrap intervals. Its 30/30 result is descriptive corroboration only.

### Claim 2 — adaptivity

The clean-room Algorithm 1 receives the starting point, `gamma`, `lambda`, and gradients; it does not receive `p` or `sigma`. Symbolic monotonicity, the noiseless limit, and a trajectory mutation audit support the mechanism. The retained 9-cell grid used one fixed configuration and reported an SGD final metric 18.6x larger at the selected control. The grid’s raw data is not in this clone.

### Claim 3 — algorithm-dependent lower bound

`verify_c3_theorem33_hard_instance.py` checks the actual paper construction at `p=3/2`, `q=1/4`, `T*=4699`, and horizon `9396`: the hard function, oracle, moment budget, trajectory event, Equations (28)–(29), and fail-sensitive controls. `audit_c3_theorem33_hard_instance.py` independently recomputes these checks without importing the verifier. This is a concrete instance certificate, not a universal proof assistant formalization.

### Claim 4 — AdaGrad-Norm

Under the paper’s bounded-above objective assumption, the symbolic producer derives `O(1/T^((p-1)/(2p)))` and confirms the exponent is positive for all `p>1`. The retained empirical run has 18 cells: 17 pass the stated upper-bound screen. At `p=1.2,d=1`, the observed exponent is `0.0676` versus predicted `0.0833`, with CI `[0.0590,0.0794]`; the report labels this pre-asymptotic rather than hiding it.

![Claim 4 rate versus p](images/claim4_rate_vs_p.png)

### Claim 5 — limitation

Theorem 3.1’s exponent `(3p-4)/(4p)` is nonpositive through `p=4/3`, so the guarantee is vacuous there. `verify_c5_limitation.py` records this with exact fractions and also checks the AdaGrad-Norm exponent on the tested values. This is a proof limitation, not a claim that AdaGrad empirically fails below the threshold.

### Reproduction and provenance

Run the lightweight gate with:

```bash
uv run --frozen python repro/src/publication_gate.py
```

The optional full empirical producer is:

```bash
uv run --frozen python repro/run_all.py
```

The source is pinned to arXiv `2605.18694v1`; source hashes and the recorded source-tar hash are in [`docs/SOURCE_MANIFEST.md`](../../docs/SOURCE_MANIFEST.md). The Appendix display for `R_t` contains an `r_t`/`r_s` indexing typo; the recurrence-consistent interpretation is disclosed in the README and claim audit.

Thank you to Zijian Liu for making the paper and its mathematical construction available for independent study. This audit is not affiliated with or endorsed by the author.
