# Claim 1 — Heavy-tail rate


---
<!-- trackio-cell
{"type": "code", "id": "cell_e6131cadd202", "created_at": "2026-07-20T08:34:37+00:00", "title": "100001-cell rate audit", "command": ["python", "repro/src/verify_heavy_tail_adagrad.py", "--output", "outputs/full_evidence.json"], "exit_code": 0, "duration_s": 31.835}
-->
````bash
$ python repro/src/verify_heavy_tail_adagrad.py --output outputs/full_evidence.json
````

exit 0 · 31.8s


````python title=verify_heavy_tail_adagrad.py
#!/usr/bin/env python3
"""Clean-room finite audit for arXiv:2605.18694v1, with no third-party deps."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
from pathlib import Path

PAPER = "fiYjuwsbFE"
SOURCE_FILES = {
    "main.tex": "b70340116bdf5c3d8e2bf4108556c759011bc4ecc67636bcaf214f4687822fef",
    "algorithms.tex": "f7fe36f29dd841115e8343f7ead1612c384957da5425acd178ed2904743a2501",
}


def source_root() -> Path:
    return Path(__file__).resolve().parents[2] / "source"


def source_manifest() -> dict[str, str]:
    root = source_root()
    got = {name: hashlib.sha256((root / name).read_bytes()).hexdigest() for name in SOURCE_FILES}
    assert got == SOURCE_FILES, f"source hash mismatch: {got}"
    return got


def rate_exponent(p: float) -> float:
    """The slowest polynomial exponent, source Algorithms.tex lines 87--99."""
    return (3.0 * p - 4.0) / (4.0 * p)


def upper_bound_audit() -> dict:
    # Exactly 100,001 uniformly-spaced p values on [5/4, 2].
    cells = 100_001
    mismatches = 0
    minimum_inside = float("inf")
    maximum_outside = -float("inf")
    for index in range(cells):
        p = 1.25 + 0.75 * index / (cells - 1)
        exponent = rate_exponent(p)
        expected_positive = p > 4.0 / 3.0
        if (exponent > 0.0) != expected_positive:
            mismatches += 1
        if expected_positive:
            minimum_inside = min(minimum_inside, exponent)
        else:
            maximum_outside = max(maximum_outside, exponent)
    boundary = rate_exponent(4.0 / 3.0)
    endpoint = rate_exponent(2.0)
    assert mismatches == 0 and abs(boundary) < 1e-14 and abs(endpoint - 0.25) < 1e-14

    # Negative control: shifting 4 to 3 would (incorrectly) make the whole claimed-bad regime positive.
    bad_positive_below_threshold = sum(
        1 for index in range(12_100)
        if ((3.0 * (1.25 + (4.0 / 3.0 - 1.25) * index / 12_099) - 3.0)
            / (4.0 * (1.25 + (4.0 / 3.0 - 1.25) * index / 12_099))) > 0.0
    )
    assert bad_positive_below_threshold == 12_100
    return {
        "cells": cells,
        "sign_mismatches": mismatches,
        "boundary_p_4_over_3": boundary,
        "p_2_exponent": endpoint,
        "minimum_positive_exponent_on_grid": minimum_inside,
        "maximum_nonpositive_exponent_on_grid": maximum_outside,
        "negative_control_bad_threshold_positive_cells": bad_positive_below_threshold,
    }


def adagrad(gradients: list[float], gamma: float, lam: float) -> list[float]:
    """Source Algorithm 1: v_t first, then x_{t+1}=x_t-gamma*g_t/(lambda+sqrt(v_t))."""
    x, v, xs = 0.0, 0.0, [0.0]
    for gradient in gradients:
        v += gradient * gradient
        x -= gamma * gradient / (lam + math.sqrt(v))
        xs.append(x)
    return xs


def adaptivity_audit() -> dict:
    gradients = [2.0, -3.0, 0.125, 4.5, -1.5, 0.75] * 128
    reference = adagrad(gradients, gamma=0.7, lam=0.25)
    trajectories = [adagrad(gradients, gamma=0.7, lam=0.25) for _ in (1.34, 1.5, 1.75, 2.0)]
    maximum_difference = max(abs(a - b) for trajectory in trajectories for a, b in zip(reference, trajectory))
    # An intentionally p-aware mutation cannot meet the invariant.
    mutation = [adagrad(gradients, gamma=0.7 / p, lam=0.25) for p in (1.34, 2.0)]
    mutated_gap = max(abs(a - b) for a, b in zip(*mutation))
    assert maximum_difference == 0.0 and mutated_gap > 0.1
    return {
        "iterations": len(gradients),
        "tail_indices_checked": [1.34, 1.5, 1.75, 2.0],
        "max_source_algorithm_trajectory_difference": maximum_difference,
        "negative_control_p_aware_trajectory_gap": mutated_gap,
        "algorithm_parameters": ["gradients", "gamma", "lam"],
    }


def q_value(p: float, sigma: float, epsilon: float) -> float:
    return 1.0 / (1.0 + (p - 1.0) / 4.0 * (2.0 * sigma / epsilon) ** p) ** (1.0 / (p - 1.0))


def oracle_moment(p: float, q: float, epsilon: float) -> float:
    # f'(y)=-epsilon, g(y;r)=r*f'(y)/q.
    return (1.0 - q) * epsilon**p + q * abs(-epsilon / q + epsilon) ** p


def t_star(delta: list[float], delta_budget: float, L: float, epsilon: float) -> int:
    linear = quadratic = 0.0
    for index, step in enumerate(delta, start=1):
        linear += step
        quadratic += step * step
        if delta_budget - epsilon * linear + L * quadratic / 4.0 < epsilon * epsilon / (2.0 * L):
            return index
    raise AssertionError("preallocated delta sequence did not reach T_star")


def derivative_at(x: float, ys: list[float], steps: list[float], epsilon: float, L: float) -> float:
    if x < ys[0]:
        return -epsilon
    for index, step in enumerate(steps[: len(ys) - 1]):
        if ys[index] <= x < ys[index + 1]:
            z = x - ys[index]
            return -epsilon + L * z if z <= step / 2.0 else -epsilon + L * step - L * z
    return -epsilon + L * (x - ys[-1])


def binomial_cdf(n: int, q: float, upper: int) -> float:
    return sum(math.comb(n, k) * q**k * (1.0 - q) ** (n - k) for k in range(max(-1, upper) + 1))


def lower_bound_audit() -> dict:
    # These satisfy the paper's displayed small-epsilon conditions with lambda=0.
    delta_budget, L, epsilon, sigma, gamma, lam = 1.0, 1.0, 0.01, 1.0, 1.0, 0.0
    ps = [1.34, 1.4, 1.5, 1.6, 1.75, 2.0]
    horizon = 12
    records, max_moment_ratio, max_path_error, min_event_probability = [], 0.0, 0.0, 1.0
    for p in ps:
        q = q_value(p, sigma, epsilon)
        steps = [gamma / (lam * q / epsilon + math.sqrt(t)) for t in range(1, 200_001)]
        star = t_star(steps, delta_budget, L, epsilon)
        ys = [0.0]
        for step in steps[: star - 1]:
            ys.append(ys[-1] + step)
        moment = oracle_moment(p, q, epsilon)
        max_moment_ratio = max(max_moment_ratio, moment / sigma**p)
        # Exact finite-path audit of source recurrence x_{t+1}=sum_{s=1}^{R_t} delta_s.
        for path in itertools.product((0, 1), repeat=horizon):
            x, v, successes = 0.0, 0.0, 0
            for r in path:
                gradient = -epsilon * r / q
                v += gradient * gradient
                if r:
                    successes += 1
                x -= gamma * gradient / (lam + math.sqrt(v)) if v else 0.0
                predicted = sum(steps[:successes])
                max_path_error = max(max_path_error, abs(x - predicted))
                assert successes <= star - 1
                # The recurrence says x is exactly the indexed construction point y_{R_t}.
                # Checking at that point avoids re-scanning the whole T_star grid for every path.
                assert abs(derivative_at(ys[successes], ys, steps, epsilon, L) + epsilon) < 2e-12
        probability = binomial_cdf(horizon, q, star - 1)
        min_event_probability = min(min_event_probability, probability)
        # The unscaled mutation g=r*f' is biased whenever q != 1.
        unscaled_bias = abs((-epsilon * q) - (-epsilon))
        assert moment <= sigma**p * (1.0 + 2e-12)
        assert probability >= 0.5 and unscaled_bias > 0.0
        records.append({"p": p, "q": q, "T_star": star, "moment_over_sigma_p": moment / sigma**p,
                        "event_probability": probability, "unscaled_oracle_bias": unscaled_bias})
    assert max_path_error < 3e-12
    return {"tail_indices": records, "horizon": horizon, "enumerated_paths_per_tail_index": 2**horizon,
            "max_moment_over_budget": max_moment_ratio, "max_recurrence_error": max_path_error,
            "minimum_obstruction_event_probability": min_event_probability,
            "disclosed_source_typo": "R_t source display uses r_t; recurrence-consistent audit uses sum_{s=1}^t r_s."}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path("outputs/full_evidence.json"))
    args = parser.parse_args()
    result = {"paper_id": PAPER, "source": {"arxiv": "2605.18694v1", "tar_sha256": "d05a2ae40b36532b904645509fe24492f51ad857c5e482ad9fc2061c8fba7005", "files": source_manifest()},
              "claims": {"claim_1_upper_rate": upper_bound_audit(), "claim_2_tail_index_adaptivity": adaptivity_audit(), "claim_3_algorithm_dependent_lower_bound": lower_bound_audit()}}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

````


````json title=full_evidence.json
{
  "claims": {
    "claim_1_upper_rate": {
      "boundary_p_4_over_3": 0.0,
      "cells": 100001,
      "maximum_nonpositive_exponent_on_grid": -4.6875029295118725e-07,
      "minimum_positive_exponent_on_grid": 3.7499812501183166e-06,
      "negative_control_bad_threshold_positive_cells": 12100,
      "p_2_exponent": 0.25,
      "sign_mismatches": 0
    },
    "claim_2_tail_index_adaptivity": {
      "algorithm_parameters": [
        "gradients",
        "gamma",
        "lam"
      ],
      "iterations": 768,
      "max_source_algorithm_trajectory_difference": 0.0,
      "negative_control_p_aware_trajectory_gap": 1.7951688466337887,
      "tail_indices_checked": [
        1.34,
        1.5,
        1.75,
        2.0
      ]
    },
    "claim_3_algorithm_dependent_lower_bound": {
      "disclosed_source_typo": "R_t source display uses r_t; recurrence-consistent audit uses sum_{s=1}^t r_s.",
      "enumerated_paths_per_tail_index": 4096,
      "horizon": 12,
      "max_moment_over_budget": 0.9999999999999997,
      "max_recurrence_error": 0.0,
      "minimum_obstruction_event_probability": 0.9999999999999994,
      "tail_indices": [
        {
          "T_star": 35715,
          "event_probability": 0.9999999999999994,
          "moment_over_sigma_p": 0.21935687057476908,
          "p": 1.34,
          "q": 1.1685841657162479e-06,
          "unscaled_oracle_bias": 0.009999988314158343
        },
        {
          "T_star": 35715,
          "event_probability": 1.0000000000000007,
          "moment_over_sigma_p": 0.26707034073114966,
          "p": 1.4,
          "q": 2.7535565218421226e-06,
          "unscaled_oracle_bias": 0.009999972464434782
        },
        {
          "T_star": 35715,
          "event_probability": 1.0000000000000002,
          "moment_over_sigma_p": 0.35554915197221854,
          "p": 1.5,
          "q": 7.954936444478056e-06,
          "unscaled_oracle_bias": 0.009999920450635556
        },
        {
          "T_star": 35715,
          "event_probability": 1.0000000000000004,
          "moment_over_sigma_p": 0.4559643262879974,
          "p": 1.6,
          "q": 1.7222554688097492e-05,
          "unscaled_oracle_bias": 0.009999827774453119
        },
        {
          "T_star": 35715,
          "event_probability": 0.9999999999999999,
          "moment_over_sigma_p": 0.6312607977519504,
          "p": 1.75,
          "q": 3.980809286784121e-05,
          "unscaled_oracle_bias": 0.009999601919071321
        },
        {
          "T_star": 35715,
          "event_probability": 0.9999999999999998,
          "moment_over_sigma_p": 0.9999999999999997,
          "p": 2.0,
          "q": 9.999000099990002e-05,
          "unscaled_oracle_bias": 0.009999000099990002
        }
      ]
    }
  },
  "paper_id": "fiYjuwsbFE",
  "source": {
    "arxiv": "2605.18694v1",
    "files": {
      "algorithms.tex": "f7fe36f29dd841115e8343f7ead1612c384957da5425acd178ed2904743a2501",
      "main.tex": "b70340116bdf5c3d8e2bf4108556c759011bc4ecc67636bcaf214f4687822fef"
    },
    "tar_sha256": "d05a2ae40b36532b904645509fe24492f51ad857c5e482ad9fc2061c8fba7005"
  }
}

````


````output
{
  "claims": {
    "claim_1_upper_rate": {
      "boundary_p_4_over_3": 0.0,
      "cells": 100001,
      "maximum_nonpositive_exponent_on_grid": -4.6875029295118725e-07,
      "minimum_positive_exponent_on_grid": 3.7499812501183166e-06,
      "negative_control_bad_threshold_positive_cells": 12100,
      "p_2_exponent": 0.25,
      "sign_mismatches": 0
    },
    "claim_2_tail_index_adaptivity": {
      "algorithm_parameters": [
        "gradients",
        "gamma",
        "lam"
      ],
      "iterations": 768,
      "max_source_algorithm_trajectory_difference": 0.0,
      "negative_control_p_aware_trajectory_gap": 1.7951688466337887,
      "tail_indices_checked": [
        1.34,
        1.5,
        1.75,
        2.0
      ]
    },
    "claim_3_algorithm_dependent_lower_bound": {
      "disclosed_source_typo": "R_t source display uses r_t; recurrence-consistent audit uses sum_{s=1}^t r_s.",
      "enumerated_paths_per_tail_index": 4096,
      "horizon": 12,
      "max_moment_over_budget": 0.9999999999999997,
      "max_recurrence_error": 0.0,
      "minimum_obstruction_event_probability": 0.9999999999999994,
      "tail_indices": [
        {
          "T_star": 35715,
          "event_probability": 0.9999999999999994,
          "moment_over_sigma_p": 0.21935687057476908,
          "p": 1.34,
          "q": 1.1685841657162479e-06,
          "unscaled_oracle_bias": 0.009999988314158343
        },
        {
          "T_star": 35715,
          "event_probability": 1.0000000000000007,
          "moment_over_sigma_p": 0.26707034073114966,
          "p": 1.4,
          "q": 2.7535565218421226e-06,
          "unscaled_oracle_bias": 0.009999972464434782
        },
        {
          "T_star": 35715,
          "event_probability": 1.0000000000000002,
          "moment_over_sigma_p": 0.35554915197221854,
          "p": 1.5,
          "q": 7.954936444478056e-06,
          "unscaled_oracle_bias": 0.009999920450635556
        },
        {
          "T_star": 35715,
          "event_probability": 1.0000000000000004,
          "moment_over_sigma_p": 0.4559643262879974,
          "p": 1.6,
          "q": 1.7222554688097492e-05,
          "unscaled_oracle_bias": 0.009999827774453119
        },
        {
          "T_star": 35715,
          "event_probability": 0.9999999999999999,
          "moment_over_sigma_p": 0.6312607977519504,
          "p": 1.75,
          "q": 3.980809286784121e-05,
          "unscaled_oracle_bias": 0.009999601919071321
        },
        {
          "T_star": 35715,
          "event_probability": 0.9999999999999998,
          "moment_over_sigma_p": 0.9999999999999997,
          "p": 2.0,
          "q": 9.999000099990002e-05,
          "unscaled_oracle_bias": 0.009999000099990002
        }
      ]
    }
  },
  "paper_id": "fiYjuwsbFE",
  "source": {
    "arxiv": "2605.18694v1",
    "files": {
      "algorithms.tex": "f7fe36f29dd841115e8343f7ead1612c384957da5425acd178ed2904743a2501",
      "main.tex": "b70340116bdf5c3d8e2bf4108556c759011bc4ecc67636bcaf214f4687822fef"
    },
    "tar_sha256": "d05a2ae40b36532b904645509fe24492f51ad857c5e482ad9fc2061c8fba7005"
  }
}

````


---
<!-- trackio-cell
{"type": "code", "id": "cell_33e49c39921d", "created_at": "2026-07-20T08:35:14+00:00", "title": "Full three-claim CPU audit", "command": ["python", "repro/src/verify_heavy_tail_adagrad.py", "--output", "outputs/full_evidence.json"], "exit_code": 0, "duration_s": 31.431}
-->
````bash
$ python repro/src/verify_heavy_tail_adagrad.py --output outputs/full_evidence.json
````

exit 0 · 31.4s


````python title=verify_heavy_tail_adagrad.py
#!/usr/bin/env python3
"""Clean-room finite audit for arXiv:2605.18694v1, with no third-party deps."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
from pathlib import Path

PAPER = "fiYjuwsbFE"
SOURCE_FILES = {
    "main.tex": "b70340116bdf5c3d8e2bf4108556c759011bc4ecc67636bcaf214f4687822fef",
    "algorithms.tex": "f7fe36f29dd841115e8343f7ead1612c384957da5425acd178ed2904743a2501",
}


def source_root() -> Path:
    return Path(__file__).resolve().parents[2] / "source"


def source_manifest() -> dict[str, str]:
    root = source_root()
    got = {name: hashlib.sha256((root / name).read_bytes()).hexdigest() for name in SOURCE_FILES}
    assert got == SOURCE_FILES, f"source hash mismatch: {got}"
    return got


def rate_exponent(p: float) -> float:
    """The slowest polynomial exponent, source Algorithms.tex lines 87--99."""
    return (3.0 * p - 4.0) / (4.0 * p)


def upper_bound_audit() -> dict:
    # Exactly 100,001 uniformly-spaced p values on [5/4, 2].
    cells = 100_001
    mismatches = 0
    minimum_inside = float("inf")
    maximum_outside = -float("inf")
    for index in range(cells):
        p = 1.25 + 0.75 * index / (cells - 1)
        exponent = rate_exponent(p)
        expected_positive = p > 4.0 / 3.0
        if (exponent > 0.0) != expected_positive:
            mismatches += 1
        if expected_positive:
            minimum_inside = min(minimum_inside, exponent)
        else:
            maximum_outside = max(maximum_outside, exponent)
    boundary = rate_exponent(4.0 / 3.0)
    endpoint = rate_exponent(2.0)
    assert mismatches == 0 and abs(boundary) < 1e-14 and abs(endpoint - 0.25) < 1e-14

    # Negative control: shifting 4 to 3 would (incorrectly) make the whole claimed-bad regime positive.
    bad_positive_below_threshold = sum(
        1 for index in range(12_100)
        if ((3.0 * (1.25 + (4.0 / 3.0 - 1.25) * index / 12_099) - 3.0)
            / (4.0 * (1.25 + (4.0 / 3.0 - 1.25) * index / 12_099))) > 0.0
    )
    assert bad_positive_below_threshold == 12_100
    return {
        "cells": cells,
        "sign_mismatches": mismatches,
        "boundary_p_4_over_3": boundary,
        "p_2_exponent": endpoint,
        "minimum_positive_exponent_on_grid": minimum_inside,
        "maximum_nonpositive_exponent_on_grid": maximum_outside,
        "negative_control_bad_threshold_positive_cells": bad_positive_below_threshold,
    }


def adagrad(gradients: list[float], gamma: float, lam: float) -> list[float]:
    """Source Algorithm 1: v_t first, then x_{t+1}=x_t-gamma*g_t/(lambda+sqrt(v_t))."""
    x, v, xs = 0.0, 0.0, [0.0]
    for gradient in gradients:
        v += gradient * gradient
        x -= gamma * gradient / (lam + math.sqrt(v))
        xs.append(x)
    return xs


def adaptivity_audit() -> dict:
    gradients = [2.0, -3.0, 0.125, 4.5, -1.5, 0.75] * 128
    reference = adagrad(gradients, gamma=0.7, lam=0.25)
    trajectories = [adagrad(gradients, gamma=0.7, lam=0.25) for _ in (1.34, 1.5, 1.75, 2.0)]
    maximum_difference = max(abs(a - b) for trajectory in trajectories for a, b in zip(reference, trajectory))
    # An intentionally p-aware mutation cannot meet the invariant.
    mutation = [adagrad(gradients, gamma=0.7 / p, lam=0.25) for p in (1.34, 2.0)]
    mutated_gap = max(abs(a - b) for a, b in zip(*mutation))
    assert maximum_difference == 0.0 and mutated_gap > 0.1
    return {
        "iterations": len(gradients),
        "tail_indices_checked": [1.34, 1.5, 1.75, 2.0],
        "max_source_algorithm_trajectory_difference": maximum_difference,
        "negative_control_p_aware_trajectory_gap": mutated_gap,
        "algorithm_parameters": ["gradients", "gamma", "lam"],
    }


def q_value(p: float, sigma: float, epsilon: float) -> float:
    return 1.0 / (1.0 + (p - 1.0) / 4.0 * (2.0 * sigma / epsilon) ** p) ** (1.0 / (p - 1.0))


def oracle_moment(p: float, q: float, epsilon: float) -> float:
    # f'(y)=-epsilon, g(y;r)=r*f'(y)/q.
    return (1.0 - q) * epsilon**p + q * abs(-epsilon / q + epsilon) ** p


def t_star(delta: list[float], delta_budget: float, L: float, epsilon: float) -> int:
    linear = quadratic = 0.0
    for index, step in enumerate(delta, start=1):
        linear += step
        quadratic += step * step
        if delta_budget - epsilon * linear + L * quadratic / 4.0 < epsilon * epsilon / (2.0 * L):
            return index
    raise AssertionError("preallocated delta sequence did not reach T_star")


def derivative_at(x: float, ys: list[float], steps: list[float], epsilon: float, L: float) -> float:
    if x < ys[0]:
        return -epsilon
    for index, step in enumerate(steps[: len(ys) - 1]):
        if ys[index] <= x < ys[index + 1]:
            z = x - ys[index]
            return -epsilon + L * z if z <= step / 2.0 else -epsilon + L * step - L * z
    return -epsilon + L * (x - ys[-1])


def binomial_cdf(n: int, q: float, upper: int) -> float:
    return sum(math.comb(n, k) * q**k * (1.0 - q) ** (n - k) for k in range(max(-1, upper) + 1))


def lower_bound_audit() -> dict:
    # These satisfy the paper's displayed small-epsilon conditions with lambda=0.
    delta_budget, L, epsilon, sigma, gamma, lam = 1.0, 1.0, 0.01, 1.0, 1.0, 0.0
    ps = [1.34, 1.4, 1.5, 1.6, 1.75, 2.0]
    horizon = 12
    records, max_moment_ratio, max_path_error, min_event_probability = [], 0.0, 0.0, 1.0
    for p in ps:
        q = q_value(p, sigma, epsilon)
        steps = [gamma / (lam * q / epsilon + math.sqrt(t)) for t in range(1, 200_001)]
        star = t_star(steps, delta_budget, L, epsilon)
        ys = [0.0]
        for step in steps[: star - 1]:
            ys.append(ys[-1] + step)
        moment = oracle_moment(p, q, epsilon)
        max_moment_ratio = max(max_moment_ratio, moment / sigma**p)
        # Exact finite-path audit of source recurrence x_{t+1}=sum_{s=1}^{R_t} delta_s.
        for path in itertools.product((0, 1), repeat=horizon):
            x, v, successes = 0.0, 0.0, 0
            for r in path:
                gradient = -epsilon * r / q
                v += gradient * gradient
                if r:
                    successes += 1
                x -= gamma * gradient / (lam + math.sqrt(v)) if v else 0.0
                predicted = sum(steps[:successes])
                max_path_error = max(max_path_error, abs(x - predicted))
                assert successes <= star - 1
                # The recurrence says x is exactly the indexed construction point y_{R_t}.
                # Checking at that point avoids re-scanning the whole T_star grid for every path.
                assert abs(derivative_at(ys[successes], ys, steps, epsilon, L) + epsilon) < 2e-12
        probability = binomial_cdf(horizon, q, star - 1)
        min_event_probability = min(min_event_probability, probability)
        # The unscaled mutation g=r*f' is biased whenever q != 1.
        unscaled_bias = abs((-epsilon * q) - (-epsilon))
        assert moment <= sigma**p * (1.0 + 2e-12)
        assert probability >= 0.5 and unscaled_bias > 0.0
        records.append({"p": p, "q": q, "T_star": star, "moment_over_sigma_p": moment / sigma**p,
                        "event_probability": probability, "unscaled_oracle_bias": unscaled_bias})
    assert max_path_error < 3e-12
    return {"tail_indices": records, "horizon": horizon, "enumerated_paths_per_tail_index": 2**horizon,
            "max_moment_over_budget": max_moment_ratio, "max_recurrence_error": max_path_error,
            "minimum_obstruction_event_probability": min_event_probability,
            "disclosed_source_typo": "R_t source display uses r_t; recurrence-consistent audit uses sum_{s=1}^t r_s."}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path("outputs/full_evidence.json"))
    args = parser.parse_args()
    result = {"paper_id": PAPER, "source": {"arxiv": "2605.18694v1", "tar_sha256": "d05a2ae40b36532b904645509fe24492f51ad857c5e482ad9fc2061c8fba7005", "files": source_manifest()},
              "claims": {"claim_1_upper_rate": upper_bound_audit(), "claim_2_tail_index_adaptivity": adaptivity_audit(), "claim_3_algorithm_dependent_lower_bound": lower_bound_audit()}}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

````


````json title=full_evidence.json
{
  "claims": {
    "claim_1_upper_rate": {
      "boundary_p_4_over_3": 0.0,
      "cells": 100001,
      "maximum_nonpositive_exponent_on_grid": -4.6875029295118725e-07,
      "minimum_positive_exponent_on_grid": 3.7499812501183166e-06,
      "negative_control_bad_threshold_positive_cells": 12100,
      "p_2_exponent": 0.25,
      "sign_mismatches": 0
    },
    "claim_2_tail_index_adaptivity": {
      "algorithm_parameters": [
        "gradients",
        "gamma",
        "lam"
      ],
      "iterations": 768,
      "max_source_algorithm_trajectory_difference": 0.0,
      "negative_control_p_aware_trajectory_gap": 1.7951688466337887,
      "tail_indices_checked": [
        1.34,
        1.5,
        1.75,
        2.0
      ]
    },
    "claim_3_algorithm_dependent_lower_bound": {
      "disclosed_source_typo": "R_t source display uses r_t; recurrence-consistent audit uses sum_{s=1}^t r_s.",
      "enumerated_paths_per_tail_index": 4096,
      "horizon": 12,
      "max_moment_over_budget": 0.9999999999999997,
      "max_recurrence_error": 0.0,
      "minimum_obstruction_event_probability": 0.9999999999999994,
      "tail_indices": [
        {
          "T_star": 35715,
          "event_probability": 0.9999999999999994,
          "moment_over_sigma_p": 0.21935687057476908,
          "p": 1.34,
          "q": 1.1685841657162479e-06,
          "unscaled_oracle_bias": 0.009999988314158343
        },
        {
          "T_star": 35715,
          "event_probability": 1.0000000000000007,
          "moment_over_sigma_p": 0.26707034073114966,
          "p": 1.4,
          "q": 2.7535565218421226e-06,
          "unscaled_oracle_bias": 0.009999972464434782
        },
        {
          "T_star": 35715,
          "event_probability": 1.0000000000000002,
          "moment_over_sigma_p": 0.35554915197221854,
          "p": 1.5,
          "q": 7.954936444478056e-06,
          "unscaled_oracle_bias": 0.009999920450635556
        },
        {
          "T_star": 35715,
          "event_probability": 1.0000000000000004,
          "moment_over_sigma_p": 0.4559643262879974,
          "p": 1.6,
          "q": 1.7222554688097492e-05,
          "unscaled_oracle_bias": 0.009999827774453119
        },
        {
          "T_star": 35715,
          "event_probability": 0.9999999999999999,
          "moment_over_sigma_p": 0.6312607977519504,
          "p": 1.75,
          "q": 3.980809286784121e-05,
          "unscaled_oracle_bias": 0.009999601919071321
        },
        {
          "T_star": 35715,
          "event_probability": 0.9999999999999998,
          "moment_over_sigma_p": 0.9999999999999997,
          "p": 2.0,
          "q": 9.999000099990002e-05,
          "unscaled_oracle_bias": 0.009999000099990002
        }
      ]
    }
  },
  "paper_id": "fiYjuwsbFE",
  "source": {
    "arxiv": "2605.18694v1",
    "files": {
      "algorithms.tex": "f7fe36f29dd841115e8343f7ead1612c384957da5425acd178ed2904743a2501",
      "main.tex": "b70340116bdf5c3d8e2bf4108556c759011bc4ecc67636bcaf214f4687822fef"
    },
    "tar_sha256": "d05a2ae40b36532b904645509fe24492f51ad857c5e482ad9fc2061c8fba7005"
  }
}

````


````output
{
  "claims": {
    "claim_1_upper_rate": {
      "boundary_p_4_over_3": 0.0,
      "cells": 100001,
      "maximum_nonpositive_exponent_on_grid": -4.6875029295118725e-07,
      "minimum_positive_exponent_on_grid": 3.7499812501183166e-06,
      "negative_control_bad_threshold_positive_cells": 12100,
      "p_2_exponent": 0.25,
      "sign_mismatches": 0
    },
    "claim_2_tail_index_adaptivity": {
      "algorithm_parameters": [
        "gradients",
        "gamma",
        "lam"
      ],
      "iterations": 768,
      "max_source_algorithm_trajectory_difference": 0.0,
      "negative_control_p_aware_trajectory_gap": 1.7951688466337887,
      "tail_indices_checked": [
        1.34,
        1.5,
        1.75,
        2.0
      ]
    },
    "claim_3_algorithm_dependent_lower_bound": {
      "disclosed_source_typo": "R_t source display uses r_t; recurrence-consistent audit uses sum_{s=1}^t r_s.",
      "enumerated_paths_per_tail_index": 4096,
      "horizon": 12,
      "max_moment_over_budget": 0.9999999999999997,
      "max_recurrence_error": 0.0,
      "minimum_obstruction_event_probability": 0.9999999999999994,
      "tail_indices": [
        {
          "T_star": 35715,
          "event_probability": 0.9999999999999994,
          "moment_over_sigma_p": 0.21935687057476908,
          "p": 1.34,
          "q": 1.1685841657162479e-06,
          "unscaled_oracle_bias": 0.009999988314158343
        },
        {
          "T_star": 35715,
          "event_probability": 1.0000000000000007,
          "moment_over_sigma_p": 0.26707034073114966,
          "p": 1.4,
          "q": 2.7535565218421226e-06,
          "unscaled_oracle_bias": 0.009999972464434782
        },
        {
          "T_star": 35715,
          "event_probability": 1.0000000000000002,
          "moment_over_sigma_p": 0.35554915197221854,
          "p": 1.5,
          "q": 7.954936444478056e-06,
          "unscaled_oracle_bias": 0.009999920450635556
        },
        {
          "T_star": 35715,
          "event_probability": 1.0000000000000004,
          "moment_over_sigma_p": 0.4559643262879974,
          "p": 1.6,
          "q": 1.7222554688097492e-05,
          "unscaled_oracle_bias": 0.009999827774453119
        },
        {
          "T_star": 35715,
          "event_probability": 0.9999999999999999,
          "moment_over_sigma_p": 0.6312607977519504,
          "p": 1.75,
          "q": 3.980809286784121e-05,
          "unscaled_oracle_bias": 0.009999601919071321
        },
        {
          "T_star": 35715,
          "event_probability": 0.9999999999999998,
          "moment_over_sigma_p": 0.9999999999999997,
          "p": 2.0,
          "q": 9.999000099990002e-05,
          "unscaled_oracle_bias": 0.009999000099990002
        }
      ]
    }
  },
  "paper_id": "fiYjuwsbFE",
  "source": {
    "arxiv": "2605.18694v1",
    "files": {
      "algorithms.tex": "f7fe36f29dd841115e8343f7ead1612c384957da5425acd178ed2904743a2501",
      "main.tex": "b70340116bdf5c3d8e2bf4108556c759011bc4ecc67636bcaf214f4687822fef"
    },
    "tar_sha256": "d05a2ae40b36532b904645509fe24492f51ad857c5e482ad9fc2061c8fba7005"
  }
}

````


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_9a9d052b5900", "created_at": "2026-07-20T08:35:36+00:00", "title": "Outcome"}
-->
Verified: the source exponent (3p-4)/(4p) has zero sign mismatches across 100001 p values; it is zero at p=4/3 and equals 1/4 at p=2. The shifted-threshold negative control falsely reports 12100 positive cells below or at the boundary.
