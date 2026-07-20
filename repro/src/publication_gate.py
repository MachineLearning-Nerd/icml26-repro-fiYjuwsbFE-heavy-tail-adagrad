#!/usr/bin/env python3
"""Fail-closed publication gate for the source-pinned clean-room audit."""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EVIDENCE = ROOT / "outputs" / "full_evidence.json"
OUT = ROOT / "outputs" / "PUBLICATION_GATE_PASSED.json"


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "repro/tests", "-v"], cwd=ROOT, check=True)
    subprocess.run([sys.executable, "repro/src/verify_heavy_tail_adagrad.py", "--output", "outputs/full_evidence.json"], cwd=ROOT, check=True)
    evidence = json.loads(EVIDENCE.read_text())
    claims = evidence["claims"]
    assert claims["claim_1_upper_rate"]["cells"] == 100_001
    assert claims["claim_1_upper_rate"]["sign_mismatches"] == 0
    assert claims["claim_1_upper_rate"]["p_2_exponent"] == 0.25
    assert claims["claim_2_tail_index_adaptivity"]["max_source_algorithm_trajectory_difference"] == 0.0
    assert claims["claim_2_tail_index_adaptivity"]["negative_control_p_aware_trajectory_gap"] > 0.1
    assert claims["claim_3_algorithm_dependent_lower_bound"]["max_moment_over_budget"] <= 1.0 + 2e-12
    assert claims["claim_3_algorithm_dependent_lower_bound"]["max_recurrence_error"] < 3e-12
    assert claims["claim_3_algorithm_dependent_lower_bound"]["minimum_obstruction_event_probability"] >= 0.5
    marker = ROOT / ".trackio/logbook/pages/conclusion/page.md"
    assert marker.exists() and "FULL_GATE_READY: fiYjuwsbFE" in marker.read_text()
    gate = {
        "paper": "fiYjuwsbFE",
        "status": "passed",
        "tests_passed": True,
        "publication_gate_passed": True,
        "source_tar_sha256": evidence["source"]["tar_sha256"],
        "evidence_sha256": digest(EVIDENCE),
        "claim_outcomes": {
            "claim_1_first_heavy_tail_rate": "verified",
            "claim_2_adaptive_to_tail_index": "verified",
            "claim_3_algorithm_dependent_lower_bound": "verified",
        },
        "disclosure": evidence["claims"]["claim_3_algorithm_dependent_lower_bound"]["disclosed_source_typo"],
    }
    OUT.write_text(json.dumps(gate, indent=2, sort_keys=True) + "\n")
    print(json.dumps(gate, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
