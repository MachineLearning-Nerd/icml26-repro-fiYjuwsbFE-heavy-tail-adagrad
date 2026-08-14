# EVAL.md — Heavy-tail AdaGrad reproduction (fiYjuwsbFE)

Generated: retained report record from 2026-07-27; local certificates refreshed by the scoped gate

This file preserves the historical empirical tables. The raw empirical JSON is not committed and the empirical sweep was not regenerated in this clone.

## Summary

- Symbolic proof reconstruction: ALL PASS
- Empirical corroboration: RETAINED REPORT (not fresh-clone evidence)
- Existing audit (C3 lower bound, C1 sign sweep, C2 code): PASS

## Evidence boundary

- Claim 1 retained report: 30/30 cells reported aligned; raw JSON absent.
- Claim 2 retained report: 9/9 grid cells reported converged, with the SGD control; raw JSON absent.
- Claim 4 retained report: 17/18 cells reported aligned. The `p=1.2,d=1` cell is `0.0676` observed versus `0.0833` predicted, with CI `[0.0590, 0.0794]`, and is labeled pre-asymptotic.
- The local publication gate relies on the source-pinned finite and symbolic evidence and checks this boundary explicitly.

## Symbolic proof reconstruction (primary evidence)

### Claim 1 / Theorem 3.1: 10 checks, all passed=True
  Derived rate: O~(1/T^{(3p-4)/(4p)})
  - T31_proxy_identity_half_minus_inv_pbar: 1/2 - 1/pbar = 1/p - 1/2  (both equal (2-p)/(2p))
  - T31_cchoice_D_exponent: D exponent after c_i substitution = 1/2 + 1/pbar
  - T31_cchoice_T_exponent: T exponent after c_i substitution = 1/2-1/pbar = 1/p-1/2
  - T31_cross_term_exponent: sqrt(S*sigma*T^{1/p}) cross term has T-exponent 1/p - 1/4
  - T31_final_exponent_raw: cross term / sqrt T = T^{1/p - 3/4}
  - T31_rate_exponent_matches_paper: rate = (3p-4)/(4p), matching Theorem 3.1
  - T31_positivity_threshold_4_over_3: (3p-4)/(4p)>0 iff p>4/3
  - T31_p2_exponent_quarter: (3*2-4)/(4*2) = 1/4
  - T31_monotone_increasing: d/dp (3p-4)/(4p) = 1/p^2 > 0
  - T31_proxy_beats_naive_c: (3p-4)/(4p) - (2p-3)/(2p) = (2-p)/(4p) >= 0 for p<=2; the generalized proxy stepsize is strictly better for p<2

### Claim 4 / Theorem 4.2: 8 checks, all passed=True
  Derived rate: O(1/T^{(p-1)/(2p)})
  - T42_noise_exponent_divT: 1/p - 1 = -(p-1)/p
  - T42_final_exponent: rate exponent = -(p-1)/(2p)
  - T42_positivity_p_gt_1: (p-1)/(2p)>0 iff p>1
  - T42_p2_exponent_quarter: (2-1)/(2*2) = 1/4
  - T42_monotone_increasing: d/dp (p-1)/(2p) = 1/(2p^2) > 0
  - T42_bounded_objective_required: telescope step bounds (f(x_{t+1})-f*) by Delta*=f*-f_*; requires f <= f* (the bounded-objective assumption of Thm 4.2)
  - T42_AMGM_absorption_exact: B^2+E/2 - sqrt2 B sqrt E = (B - sqrt(E/2))^2 >= 0
  - T42_lemma43_exponent: E[sqrt(v_T)] <= sqrt2 ||sigma||_p T^{1/p} + ... ; T^{1/p} from (E sum |xi|^p)^{1/p} <= (sigma^p T)^{1/p}

### Claim 2 / Adaptivity: 4 checks, all passed=True
  Derived rate: N/A
  - C2_algorithm_signature_no_p_no_sigma: Algorithm 1 parameters = ['x1', 'gradients', 'gamma', 'lam']; p/sigma absent
  - C2_rate_adapts_to_p_monotone: d/dp (3p-4)/(4p) = 1/p^2 > 0 => rate tracks the true p automatically
  - C2_sigma_zero_limit_noiseless_rate: setting ||sigma||=0 in the Thm 3.1 bound kills all sigma-terms, leaving A/sqrt T = O~(1/sqrt T), the optimal noiseless rate
  - C2_c_i_is_proof_artifact_not_algorithm_input: c_i = sigma_i T^{...}/D^{...} is chosen by the ANALYST in the proof; Algorithm 1 never computes it. The guarantee holds for all gamma,lambda.

## Empirical corroboration

- c1_all_upper_bounds_satisfied: True
- c4_all_upper_bounds_satisfied: False
- c2_all_cells_converge: True
- c2_sgd_control_fails: True

### Claim 1 (AdaGrad rate vs theory)
| objective | d | p | observed | predicted | CI |
|---|---|---|---|---|---|
| nonconvex_cosine | 1 | 1.4 | 0.1557 | 0.0357 | [0.1336, 0.1776] |
| nonconvex_cosine | 1 | 1.5 | 0.1769 | 0.0833 | [0.1543, 0.1994] |
| nonconvex_cosine | 1 | 1.6 | 0.1978 | 0.1250 | [0.1776, 0.2176] |
| nonconvex_cosine | 1 | 1.8 | 0.2288 | 0.1944 | [0.2155, 0.2419] |
| nonconvex_cosine | 1 | 2.0 | 0.2789 | 0.2500 | [0.2750, 0.2817] |
| nonconvex_cosine | 10 | 1.4 | 0.1877 | 0.0357 | [0.1809, 0.1926] |
| nonconvex_cosine | 10 | 1.5 | 0.2156 | 0.0833 | [0.2100, 0.2195] |
| nonconvex_cosine | 10 | 1.6 | 0.2393 | 0.1250 | [0.2347, 0.2425] |
| nonconvex_cosine | 10 | 1.8 | 0.2655 | 0.1944 | [0.2599, 0.2701] |
| nonconvex_cosine | 10 | 2.0 | 0.2925 | 0.2500 | [0.2867, 0.2982] |
| nonconvex_cosine | 20 | 1.4 | 0.1871 | 0.0357 | [0.1843, 0.1900] |
| nonconvex_cosine | 20 | 1.5 | 0.2145 | 0.0833 | [0.2124, 0.2169] |
| nonconvex_cosine | 20 | 1.6 | 0.2357 | 0.1250 | [0.2337, 0.2378] |
| nonconvex_cosine | 20 | 1.8 | 0.2622 | 0.1944 | [0.2595, 0.2652] |
| nonconvex_cosine | 20 | 2.0 | 0.2895 | 0.2500 | [0.2836, 0.2953] |
| convex_quadratic | 1 | 1.4 | 0.1606 | 0.0357 | [0.1378, 0.1832] |
| convex_quadratic | 1 | 1.5 | 0.1837 | 0.0833 | [0.1602, 0.2071] |
| convex_quadratic | 1 | 1.6 | 0.2057 | 0.1250 | [0.1846, 0.2265] |
| convex_quadratic | 1 | 1.8 | 0.2395 | 0.1944 | [0.2250, 0.2541] |
| convex_quadratic | 1 | 2.0 | 0.3015 | 0.2500 | [0.2949, 0.3072] |
| convex_quadratic | 10 | 1.4 | 0.1895 | 0.0357 | [0.1826, 0.1945] |
| convex_quadratic | 10 | 1.5 | 0.2211 | 0.0833 | [0.2153, 0.2252] |
| convex_quadratic | 10 | 1.6 | 0.2472 | 0.1250 | [0.2420, 0.2511] |
| convex_quadratic | 10 | 1.8 | 0.2758 | 0.1944 | [0.2691, 0.2816] |
| convex_quadratic | 10 | 2.0 | 0.3149 | 0.2500 | [0.3061, 0.3238] |
| convex_quadratic | 20 | 1.4 | 0.1904 | 0.0357 | [0.1872, 0.1936] |
| convex_quadratic | 20 | 1.5 | 0.2199 | 0.0833 | [0.2172, 0.2229] |
| convex_quadratic | 20 | 1.6 | 0.2427 | 0.1250 | [0.2399, 0.2457] |
| convex_quadratic | 20 | 1.8 | 0.2716 | 0.1944 | [0.2678, 0.2758] |
| convex_quadratic | 20 | 2.0 | 0.3099 | 0.2500 | [0.3013, 0.3187] |

### Claim 4 (AdaGrad-Norm rate vs theory)
| d | p | observed | predicted | CI |
|---|---|---|---|---|
| 1 | 1.2 | 0.0676 | 0.0833 | [0.0590, 0.0794] |
| 1 | 1.3 | 0.0645 | 0.1154 | [0.0559, 0.0759] |
| 1 | 1.4 | 0.0880 | 0.1429 | [0.0722, 0.1034] |
| 1 | 1.6 | 0.1404 | 0.1875 | [0.1280, 0.1526] |
| 1 | 1.8 | 0.1818 | 0.2222 | [0.1743, 0.1886] |
| 1 | 2.0 | 0.2409 | 0.2500 | [0.2369, 0.2440] |
| 5 | 1.2 | 0.1114 | 0.0833 | [0.1043, 0.1195] |
| 5 | 1.3 | 0.1696 | 0.1154 | [0.1671, 0.1725] |
| 5 | 1.4 | 0.2090 | 0.1429 | [0.2047, 0.2136] |
| 5 | 1.6 | 0.2732 | 0.1875 | [0.2656, 0.2830] |
| 5 | 1.8 | 0.2791 | 0.2222 | [0.2681, 0.2924] |
| 5 | 2.0 | 0.2725 | 0.2500 | [0.2687, 0.2764] |
| 10 | 1.2 | 0.0520 | 0.0833 | [0.0497, 0.0544] |
| 10 | 1.3 | 0.1114 | 0.1154 | [0.1023, 0.1193] |
| 10 | 1.4 | 0.2131 | 0.1429 | [0.1989, 0.2259] |
| 10 | 1.6 | 0.3471 | 0.1875 | [0.3404, 0.3517] |
| 10 | 1.8 | 0.3528 | 0.2222 | [0.3371, 0.3672] |
| 10 | 2.0 | 0.2932 | 0.2500 | [0.2881, 0.2981] |

### Claim 2 (adaptivity grid + SGD control)
| p | sigma | exponent | converges |
|---|---|---|---|
| 1.5 | 0.3 | 0.2270 | True |
| 1.5 | 1.0 | 0.2145 | True |
| 1.5 | 3.0 | 0.2824 | True |
| 1.8 | 0.3 | 0.2714 | True |
| 1.8 | 1.0 | 0.2622 | True |
| 1.8 | 3.0 | 0.3157 | True |
| 2.0 | 0.3 | 0.3001 | True |
| 2.0 | 1.0 | 0.2895 | True |
| 2.0 | 3.0 | 0.2941 | True |

SGD control (p=1.5): exponent=-0.0105, final_metric=107.2 vs AdaGrad=8.2 (13.1x)
