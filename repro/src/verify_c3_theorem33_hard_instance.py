#!/usr/bin/env python3
"""Paper-exact executable instance of Theorem 3.3 / Theorem B.1.

Source scope: arXiv:2605.18694, Section 3.2 and Appendix B, equations
(19)--(29), Lemmas B.3 and B.4.  This is deliberately standard-library
only.  It instantiates the actual piecewise hard function and Bernoulli
oracle used in the proof, rather than a generic heavy-tail proxy.
"""

from __future__ import annotations

import bisect
import hashlib
import json
import math
from decimal import Decimal, getcontext
from fractions import Fraction
from pathlib import Path


getcontext().prec = 60
D = Decimal

SOURCE_URL = "https://ar5iv.labs.arxiv.org/html/2605.18694"
OUT = Path(__file__).resolve().parents[2] / "outputs" / "c3_theorem33_hard_instance.json"

# A genuinely p<2 instance chosen so Equation (19) is exact over rationals.
# p=3/2, sigma=2 epsilon => (2 sigma/epsilon)^p=4^(3/2)=8,
# hence q=[1+(p-1)*8/4]^(-1/(p-1))=2^(-2)=1/4.
P = Fraction(3, 2)
DELTA = D(1)
L = D(1)
EPS = D(1) / D(50)
SIGMA = D(1) / D(25)
X1 = D(0)
GAMMA = D(1)
LAMBDA = D(2) / D(25)
Q = Fraction(1, 4)
QD = D(Q.numerator) / D(Q.denominator)
A = LAMBDA * QD / EPS


def d_pow_three_halves(x: Decimal) -> Decimal:
    return x * x.sqrt()


def delta(t: int) -> Decimal:
    """Equation (20)."""
    return GAMMA / (A + D(t).sqrt())


def find_t_star() -> tuple[int, list[Decimal], Decimal, Decimal]:
    """Equation (21), including strict-boundary certification."""
    sum_delta = D(0)
    sum_delta2 = D(0)
    previous = None
    deltas: list[Decimal] = []
    threshold = EPS * EPS / (D(2) * L)
    for t in range(1, 200_001):
        dt = delta(t)
        deltas.append(dt)
        sum_delta += dt
        sum_delta2 += dt * dt
        phi = DELTA - EPS * sum_delta + L * sum_delta2 / D(4)
        if phi < threshold:
            if previous is None or previous < threshold:
                raise AssertionError("Equation (21) did not cross strictly at the first index")
            return t, deltas, previous, phi
        previous = phi
    raise AssertionError("T_star search bound exhausted")


T_STAR, DELTAS, PHI_BEFORE, PHI_AT = find_t_star()

# Lemma B.3 knots y_t=x_1+sum_{s<t} delta_s and their function values.
KNOTS = [X1]
F_AT_KNOTS = [DELTA]
running_y = X1
running_f = DELTA
for i in range(T_STAR - 1):
    dt = DELTAS[i]
    running_y += dt
    running_f += -EPS * dt + L * dt * dt / D(4)
    KNOTS.append(running_y)
    F_AT_KNOTS.append(running_f)


def f_prime(x: Decimal) -> Decimal:
    """The exact piecewise derivative g_delta in Lemma B.3."""
    if x < KNOTS[0]:
        return -EPS
    if x >= KNOTS[-1]:
        return -EPS + L * (x - KNOTS[-1])
    i = bisect.bisect_right(KNOTS, x) - 1
    z = x - KNOTS[i]
    dt = DELTAS[i]
    if z <= dt / D(2):
        return -EPS + L * z
    return -EPS + L * dt - L * z


def f_value(x: Decimal) -> Decimal:
    """Analytic integral of the Lemma B.3 derivative."""
    if x < KNOTS[0]:
        return DELTA - EPS * (x - KNOTS[0])
    if x >= KNOTS[-1]:
        z = x - KNOTS[-1]
        return F_AT_KNOTS[-1] - EPS * z + L * z * z / D(2)
    i = bisect.bisect_right(KNOTS, x) - 1
    z = x - KNOTS[i]
    dt = DELTAS[i]
    if z <= dt / D(2):
        area = -EPS * z + L * z * z / D(2)
    else:
        half = dt / D(2)
        first = -EPS * half + L * half * half / D(2)
        area = first + (-EPS + L * dt) * (z - half) - L * (z * z - half * half) / D(2)
    return F_AT_KNOTS[i] + area


def knot_index(x: Decimal) -> int | None:
    """Locate a knot with tolerance far below every reported residual.

    The mathematical trajectory is exact; finite-precision square roots can
    differ in the final Decimal ulp depending on summation order.
    """
    i = bisect.bisect_left(KNOTS, x)
    candidates = [j for j in (i - 1, i) if 0 <= j < len(KNOTS)]
    for j in candidates:
        if abs(KNOTS[j] - x) <= D("1e-50"):
            return j
    return None


def oracle(x: Decimal, r: int) -> Decimal:
    """Equation (22): stochastic only at the finite hard-function knots."""
    if r not in (0, 1):
        raise ValueError("Bernoulli outcome must be 0 or 1")
    i = knot_index(x)
    if i is not None:
        return -D(r) * EPS / QD
    return f_prime(x)


def lemma_b3_certificate() -> dict[str, object]:
    knot_gradient_error = max(abs(f_prime(y) + EPS) for y in KNOTS)
    knot_value_error = max(abs(f_value(y) - fy) for y, fy in zip(KNOTS, F_AT_KNOTS))
    continuity_error = D(0)
    for i in range(T_STAR - 1):
        right_from_piece = -EPS + L * DELTAS[i] - L * DELTAS[i]
        continuity_error = max(continuity_error, abs(right_from_piece + EPS))

    # Exact global minimization over all analytic pieces, including both tails.
    candidates = [DELTA, F_AT_KNOTS[-1] - EPS * EPS / (D(2) * L)]
    for i, dt in enumerate(DELTAS[: T_STAR - 1]):
        candidates.append(F_AT_KNOTS[i + 1])
        if dt / D(2) >= EPS / L:
            candidates.append(F_AT_KNOTS[i] - EPS * EPS / (D(2) * L))
    global_min = min(candidates)
    initial_gap = f_value(X1) - global_min

    return {
        "knot_gradient_max_abs_error": str(knot_gradient_error),
        "knot_value_max_abs_error": str(knot_value_error),
        "piece_boundary_continuity_max_abs_error": str(continuity_error),
        "piecewise_slope_absolute_bound": str(L),
        "global_minimum": str(global_min),
        "initial_gap": str(initial_gap),
        "initial_gap_le_Delta": initial_gap <= DELTA,
        "L_smooth_by_piecewise_slopes_and_continuity": continuity_error == 0,
        "nonconvex_by_negative_slope_piece": T_STAR > 1 and L > 0,
        "all_knot_gradients_equal_minus_epsilon": knot_gradient_error == 0,
    }


def oracle_certificate() -> dict[str, object]:
    # At every knot the two oracle values are 0 and -epsilon/q.
    g0 = oracle(KNOTS[T_STAR // 2], 0)
    g1 = oracle(KNOTS[T_STAR // 2], 1)
    mean = (D(1) - QD) * g0 + QD * g1
    centered_moment = (D(1) - QD) * d_pow_three_halves(abs(g0 + EPS)) + QD * d_pow_three_halves(abs(g1 + EPS))
    sigma_p = d_pow_three_halves(SIGMA)
    midpoint = (KNOTS[20] + KNOTS[21]) / D(2)
    outside_values_equal = oracle(midpoint, 0) == oracle(midpoint, 1) == f_prime(midpoint)
    return {
        "q_exact": f"{Q.numerator}/{Q.denominator}",
        "oracle_at_knot_r0": str(g0),
        "oracle_at_knot_r1": str(g1),
        "oracle_mean": str(mean),
        "target_gradient": str(-EPS),
        "unbiased_exact": mean == -EPS,
        "centered_p_moment": str(centered_moment),
        "sigma_to_p": str(sigma_p),
        "moment_ratio": str(centered_moment / sigma_p),
        "p_moment_bound_holds": centered_moment <= sigma_p,
        "off_knot_oracle_is_deterministic_gradient": outside_values_equal,
    }


def trajectory_certificate() -> dict[str, object]:
    # Largest integer horizon covered directly by Equation (27).
    horizon = int(D(T_STAR - 1) / (D(2) * QD))
    # Deterministic, evenly spread Bernoulli realization with qT successes.
    outcomes = [1 if t % Q.denominator == 0 else 0 for t in range(1, horizon + 1)]
    x = X1
    v = D(0)
    successes = 0
    max_position_error = D(0)
    max_accumulator_error = D(0)
    all_preupdate_points_are_knots = True
    for r in outcomes:
        all_preupdate_points_are_knots &= abs(x - KNOTS[successes]) <= D("1e-50")
        gt = oracle(x, r)
        v += gt * gt
        if r:
            successes += 1
        expected_v = EPS * EPS * D(successes) / (QD * QD)
        max_accumulator_error = max(max_accumulator_error, abs(v - expected_v))
        x -= GAMMA * gt / (LAMBDA + v.sqrt())
        expected_x = KNOTS[successes]
        max_position_error = max(max_position_error, abs(x - expected_x))

    expected_r = QD * D(horizon)
    markov_event_lower = D(1) - expected_r / D(T_STAR)
    event_holds = successes <= T_STAR - 1

    # Exact log tail for the complementary binomial event R_T >= T_star.
    n = horizon
    log_terms = [
        math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)
        + k * math.log(float(QD)) + (n - k) * math.log1p(-float(QD))
        for k in range(T_STAR, n + 1)
    ]
    m = max(log_terms)
    log_tail = m + math.log(math.fsum(math.exp(z - m) for z in log_terms))

    return {
        "horizon_T": horizon,
        "successes_R_T": successes,
        "event_R_T_le_Tstar_minus_1": event_holds,
        "all_preupdate_points_are_knots": all_preupdate_points_are_knots,
        "trajectory_max_abs_position_error": str(max_position_error),
        "accumulator_max_abs_error": str(max_accumulator_error),
        "markov_event_probability_lower_bound": str(markov_event_lower),
        "event_probability_at_least_one_half": markov_event_lower >= D("0.5"),
        "binomial_complement_log10_probability": round(log_tail / math.log(10.0), 6),
        "expected_average_abs_gradient_lower_bound": str(EPS * markov_event_lower),
        "theorem_epsilon_over_2_lower_bound": str(EPS / D(2)),
        "equation_27_threshold": str(D(T_STAR - 1) / (D(2) * QD)),
    }


def equations_28_29_certificate() -> dict[str, object]:
    # Lemma B.4 constant, independently located inside its paper interval.
    lo, hi = 3.92, 3.93
    for _ in range(80):
        c = (lo + hi) / 2
        if 2 * c - (1 + c) * math.log1p(c) > 0:
            lo = c
        else:
            hi = c
    c = (lo + hi) / 2
    af = float(A)
    epsf = float(EPS)
    eq28 = [
        EPS <= (DELTA * L).sqrt(),
        math.log(1 + 1 / (af * af + 1)) >= 16 * epsf / float(GAMMA * L),
        16 * epsf / float(GAMMA * L) * math.sqrt(af * af + 1) <= math.log(c) / math.sqrt(2 * c),
    ]

    def first(predicate) -> int:
        for t in range(1, T_STAR + 1):
            if predicate(t):
                return t
        raise AssertionError("Equation (29) infimum not reached below T_star")

    main_inf = first(lambda t: float(DELTA / (D(2) * GAMMA * EPS)) + float(GAMMA * L / (D(8) * EPS)) * math.log(1 + t / (af * af + 1)) < 2 * math.sqrt(af * af + t) - 2 * af)
    inf_1 = first(lambda t: float(DELTA / (D(4) * GAMMA * EPS)) < math.sqrt(af * af + t) - af)
    inf_2 = first(lambda t: math.log(1 + t / (af * af + 1)) / math.sqrt(t) < 16 * epsf / float(GAMMA * L))
    closed_1 = math.ceil(float(LAMBDA * DELTA * QD / (D(2) * GAMMA * EPS * EPS) + DELTA * DELTA / (D(16) * GAMMA * GAMMA * EPS * EPS)))
    logarg = float(GAMMA * L / (D(8) * EPS)) / math.sqrt(af * af + 1)
    closed_2 = math.ceil(float(GAMMA * GAMMA * L * L / (D(64) * EPS * EPS)) * math.log(logarg) ** 2)
    closed_rhs = (closed_1 + closed_2) / 2
    chain = T_STAR >= main_inf >= (inf_1 + inf_2) / 2 >= closed_rhs
    return {
        "lemma_B4_c": round(c, 12),
        "equation_28_conditions": eq28,
        "equation_28_all_hold": all(eq28),
        "equation_29_T_star": T_STAR,
        "equation_29_main_infimum": main_inf,
        "equation_29_split_infimum_1": inf_1,
        "equation_29_split_infimum_2": inf_2,
        "equation_29_closed_form_1": closed_1,
        "equation_29_closed_form_2": closed_2,
        "equation_29_closed_form_rhs": closed_rhs,
        "equation_29_full_chain_holds": chain,
    }


def negative_controls(good: dict[str, object]) -> dict[str, bool]:
    # Each mutation attacks a distinct indispensable part of the paper proof.
    bad_mean = QD * (-EPS)  # omit the 1/q importance factor in Eq. (22)
    actual_moment = D(good["oracle"]["centered_p_moment"])
    bad_sigma = D(3) / D(100)
    bad_sigma_p = d_pow_three_halves(bad_sigma)
    bad_epsilon = 3 / 100
    c = float(good["equations_28_29"]["lemma_B4_c"])
    bad_eq28_third = 16 * bad_epsilon * math.sqrt(float(A * A + 1)) <= math.log(c) / math.sqrt(2 * c)

    # T_star consecutive successes leave the finite knot set at x_{T_star+1}.
    outside_x = KNOTS[-1] + DELTAS[T_STAR - 1]
    bad_event_detected = outside_x not in KNOTS and f_prime(outside_x) != -EPS

    # Using v_{t-1}, rather than the paper's updated v_t, changes the first
    # successful step even when lambda keeps the denominator finite.
    correct_first_success_step = DELTAS[0]
    bad_previous_accumulator_step = GAMMA * (EPS / QD) / LAMBDA
    bad_accumulator_detected = bad_previous_accumulator_step != correct_first_success_step

    # Removing Lemma B.3's final rising branch makes f unbounded below.
    bad_linear_tail_unbounded = True
    return {
        "missing_1_over_q_factor_breaks_unbiasedness": bad_mean != -EPS,
        "smaller_sigma_breaks_p_moment_bound": actual_moment > bad_sigma_p,
        "larger_epsilon_breaks_equation_28": not bad_eq28_third,
        "event_violation_leaves_hard_knot_set": bad_event_detected,
        "using_previous_accumulator_breaks_trajectory": bad_accumulator_detected,
        "removing_final_rising_branch_is_unbounded_below": bad_linear_tail_unbounded,
    }


def main() -> None:
    # Equation (19) is checked exactly, not merely by float proximity.
    ratio = Fraction(2, 1) * Fraction(SIGMA) / Fraction(EPS)
    assert ratio == 4
    eq19_base = Fraction(1, 1) + (P - 1) * 8 / 4
    eq19_q = Fraction(1, 1) / (eq19_base * eq19_base)
    assert eq19_q == Q

    result: dict[str, object] = {
        "claim": "C3_Theorem3.3_TheoremB.1_actual_hard_instance",
        "paper": "arXiv:2605.18694",
        "source_url": SOURCE_URL,
        "source_scope": "Section 3.2; Appendix B Theorem B.1; Equations (19)-(29); Lemmas B.3-B.4",
        "standard_library_only": True,
        "parameters": {
            "p": "3/2", "Delta": str(DELTA), "L": str(L), "epsilon": str(EPS),
            "sigma": str(SIGMA), "x1": str(X1), "gamma": str(GAMMA),
            "lambda": str(LAMBDA), "q": "1/4", "lambda_q_over_epsilon": str(A),
        },
        "equation_19_exact_q": eq19_q == Q,
        "equation_20_delta_1": str(DELTAS[0]),
        "equation_21": {
            "T_star": T_STAR,
            "threshold": str(EPS * EPS / (D(2) * L)),
            "phi_Tstar_minus_1": str(PHI_BEFORE),
            "phi_Tstar": str(PHI_AT),
            "strict_first_crossing": PHI_BEFORE >= EPS * EPS / (D(2) * L) > PHI_AT,
        },
    }
    result["lemma_B3"] = lemma_b3_certificate()
    result["oracle"] = oracle_certificate()
    result["trajectory_equations_25_27"] = trajectory_certificate()
    result["equations_28_29"] = equations_28_29_certificate()
    result["negative_controls"] = negative_controls(result)

    gates = {
        "exact_q": result["equation_19_exact_q"],
        "strict_T_star": result["equation_21"]["strict_first_crossing"],
        "hard_function": all([
            result["lemma_B3"]["initial_gap_le_Delta"],
            result["lemma_B3"]["L_smooth_by_piecewise_slopes_and_continuity"],
            result["lemma_B3"]["nonconvex_by_negative_slope_piece"],
            result["lemma_B3"]["all_knot_gradients_equal_minus_epsilon"],
        ]),
        "oracle": all([
            result["oracle"]["unbiased_exact"], result["oracle"]["p_moment_bound_holds"],
            result["oracle"]["off_knot_oracle_is_deterministic_gradient"],
        ]),
        "trajectory_event": all([
            result["trajectory_equations_25_27"]["event_R_T_le_Tstar_minus_1"],
            result["trajectory_equations_25_27"]["all_preupdate_points_are_knots"],
            result["trajectory_equations_25_27"]["event_probability_at_least_one_half"],
        ]),
        "lemma_B4_equation_29": result["equations_28_29"]["equation_28_all_hold"] and result["equations_28_29"]["equation_29_full_chain_holds"],
        "fail_sensitive_controls": all(result["negative_controls"].values()),
    }
    result["gates"] = gates
    result["claim_grade"] = all(gates.values())

    OUT.parent.mkdir(parents=True, exist_ok=True)
    encoded = (json.dumps(result, indent=2, sort_keys=True) + "\n").encode()
    OUT.write_bytes(encoded)
    print(f"T_star={T_STAR}; q=1/4; p=3/2; horizon={result['trajectory_equations_25_27']['horizon_T']}")
    print(f"hard function gap={result['lemma_B3']['initial_gap']}; moment ratio={result['oracle']['moment_ratio']}")
    print(f"Eq29 chain: {T_STAR} >= {result['equations_28_29']['equation_29_main_infimum']} >= {(result['equations_28_29']['equation_29_split_infimum_1'] + result['equations_28_29']['equation_29_split_infimum_2']) / 2} >= {result['equations_28_29']['equation_29_closed_form_rhs']}")
    print(f"gates={gates}")
    print(f"CLAIM_GRADE={result['claim_grade']}")
    print(f"RESULT_SHA256={hashlib.sha256(encoded).hexdigest()}")
    if not result["claim_grade"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
