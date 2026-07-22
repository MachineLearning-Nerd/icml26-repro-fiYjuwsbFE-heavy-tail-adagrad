# Claim 3: direct Theorem 3.3/B.1 hard instance

<!-- trackio-cell
{"type":"markdown","id":"c3_hard_intro","created_at":"2026-07-22T15:20:15+00:00","title":"Paper-exact construction"}
-->

## Target

This audit implements the actual lower-bound construction, not a generic heavy-tail proxy.

Source: [ar5iv 2605.18694](https://ar5iv.labs.arxiv.org/html/2605.18694). Scope: Section 3.2; Appendix B Theorem B.1; Equations (19)-(29); Lemmas B.3-B.4.

Exact parameters:

```text
p=3/2, Delta=L=gamma=1, epsilon=1/50, sigma=1/25,
lambda=2/25, x1=0, q=1/4.
```

Equation (19) gives `q=1/4` exactly: `2 sigma/epsilon=4`, so its bracket is `1+(1/2)*8/4=2`, with exponent `-2`.

<!-- trackio-cell
{"type":"code","id":"c3_hard_run","created_at":"2026-07-22T15:20:15+00:00","title":"Run exact construction","command":["python","repro/src/verify_c3_theorem33_hard_instance.py"],"exit_code":0,"duration_s":0.3}
-->

```text
$ python repro/src/verify_c3_theorem33_hard_instance.py
T_star=4699; q=1/4; p=3/2; horizon=9396
hard function gap=0.999905460083134008014520619432933935267288342508701120028608; moment ratio=0.724444369716801215062307399796673025725428629256303412801755
Eq29 chain: 4699 >= 1104 >= 198.5 >= 134.5
gates={'exact_q': True, 'strict_T_star': True, 'hard_function': True, 'oracle': True, 'trajectory_event': True, 'lemma_B4_equation_29': True, 'fail_sensitive_controls': True}
CLAIM_GRADE=True
RESULT_SHA256=2eb905822db25861a9109c74ad3a96d216401cbe6c5ffdcbebcb72a924e554f0
```

## Direct checks

- Equations (19)-(21): exact `q=1/4`; `delta_t=1/(1+sqrt(t))`; strict first crossing `T_star=4699`. Equation (21) is `0.0002945399...` before the crossing and `0.0000586578...` after it, around threshold `0.0002`.
- Lemma B.3: all 4,699 piecewise hard-function knots were constructed. Every knot has gradient `-0.02`. Boundary continuity and knot-value residuals are zero. Piece slopes alternate between `+L` and `-L`, certifying the required nonconvexity, while their magnitude is at most `L=1`. Analytic global minimum is `0.0000945399...`, so the initial gap is `0.9999054601... <= Delta`.
- Equations (22)-(24): the knot oracle is `0` with probability `3/4` and `-0.08` with probability `1/4`. Its mean is exactly `-0.02`. Its centered p-moment is `0.00579555496... <= sigma^p=0.008`.
- Equations (25)-(27): AdaGrad was executed through `T=9396`. Its knot-prefix trajectory has maximum Decimal error `1E-59`; its accumulator identity is exact. The event probability lower bound is `0.5001064...`, giving expected average gradient at least `0.0100021... > epsilon/2`. The complementary binomial event has log10 probability `-589.35`.
- Equation (28), Lemma B.4, Equation (29): all small-epsilon conditions pass; `c=3.9215536346`; the complete chain is `4699 >= 1104 >= 198.5 >= 134.5`.
- Six negative controls trigger: missing `1/q`; too-small sigma; too-large epsilon; leaving the knot event; using the previous accumulator; removing the final rising branch.

<!-- trackio-cell
{"type":"code","id":"c3_hard_audit","created_at":"2026-07-22T15:20:15+00:00","title":"Independent audit","command":["python","repro/src/audit_c3_theorem33_hard_instance.py"],"exit_code":0,"duration_s":0.7}
-->

```text
$ python repro/src/audit_c3_theorem33_hard_instance.py
source_result_sha256=2eb905822db25861a9109c74ad3a96d216401cbe6c5ffdcbebcb72a924e554f0
recomputed q=0.25; T_star=4699; Eq29=[4699, 1104, 198.5, 134.5]
checks: 13/13 true
INDEPENDENT_AUDIT_PASS=True
AUDIT_SHA256=6a93f8afd1d3ac5e7d427f2274226c9ec45373cc4ffea4b2149412eed1af3a97
```

The auditor does not import the verifier. It independently reimplements the formulas, reruns the verifier twice, and confirms byte-identical results.

Verifier script SHA-256: `1ebcc151967e56d5e42e7409fa82549aaa27f6ad9e76635260c7e64524a80f8e`  
Auditor script SHA-256: `6ea88b7c72604844fea6ad5283c0581a69451a2b7c56a3d8c9722e26e33110f2`

## Conclusion

This reproduces the existential hard objective and oracle used by Theorem 3.3/B.1. On the paper's event, AdaGrad remains on nonstationary knots throughout the Equation (27) horizon, forcing expected average gradient at least `epsilon/2`. The prior algebraic-rate evidence remains unchanged.
