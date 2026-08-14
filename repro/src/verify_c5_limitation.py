#!/usr/bin/env python3
"""Verify the paper's stated p <= 4/3 limitation for AdaGrad's bound."""

from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "repro" / "outputs" / "claim5_limitation.json"


def adagrad_exponent(p: Fraction) -> Fraction:
    return (3 * p - 4) / (4 * p)


def adagrad_norm_exponent(p: Fraction) -> Fraction:
    return (p - 1) / (2 * p)


def main() -> None:
    below = [Fraction(11, 10), Fraction(6, 5), Fraction(13, 10), Fraction(4, 3)]
    above = [Fraction(7, 5), Fraction(8, 5), Fraction(2, 1)]
    rows = [
        {
            "p": str(p),
            "adagrad_exponent": str(adagrad_exponent(p)),
            "adagrad_norm_exponent": str(adagrad_norm_exponent(p)),
        }
        for p in below + above
    ]
    result = {
        "claim": "C5_AdaGrad_bound_limitation_at_p_le_4_over_3",
        "verdict": "DOCUMENTED_LIMITATION",
        "source_scope": "Theorem 3.1 and the limitations discussion in the paper conclusion",
        "checks": {
            "adagrad_nonpositive_on_1_to_4_over_3": all(adagrad_exponent(p) <= 0 for p in below),
            "adagrad_positive_above_4_over_3": all(adagrad_exponent(p) > 0 for p in above),
            "adagrad_norm_positive_for_all_tested_p": all(
                adagrad_norm_exponent(p) > 0 for p in below + above
            ),
        },
        "rows": rows,
        "interpretation": (
            "Theorem 3.1's exponent is nonpositive through p=4/3, so its stated "
            "guarantee is vacuous there. This records a proof limitation; it does "
            "not prove that AdaGrad fails empirically below the threshold."
        ),
    }
    result["all_checks_passed"] = all(result["checks"].values())
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True))
    if not result["all_checks_passed"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
