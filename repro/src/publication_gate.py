#!/usr/bin/env python3
"""Fail-closed local gate for the source-pinned clean-room audit.

The gate verifies reproducible finite evidence and records the boundary of the
retained empirical report.  It does not silently treat a missing empirical
JSON file as a fresh-clone reproduction.
"""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EVIDENCE = ROOT / "outputs" / "full_evidence.json"
SYMBOLIC = ROOT / "repro" / "outputs" / "symbolic_proof.json"
C3 = ROOT / "outputs" / "c3_theorem33_hard_instance.json"
C3_AUDIT = ROOT / "outputs" / "c3_theorem33_hard_instance_audit.json"
C5 = ROOT / "repro" / "outputs" / "claim5_limitation.json"
EMPIRICAL = ROOT / "repro" / "outputs" / "empirical_report_snapshot.json"

SOURCE_PINS = {
    "source/main.tex": "b70340116bdf5c3d8e2bf4108556c759011bc4ecc67636bcaf214f4687822fef",
    "source/algorithms.tex": "f7fe36f29dd841115e8343f7ead1612c384957da5425acd178ed2904743a2501",
}
SOURCE_TAR_SHA256 = "d05a2ae40b36532b904645509fe24492f51ad857c5e482ad9fc2061c8fba7005"


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run(*args: str) -> None:
    subprocess.run(list(args), cwd=ROOT, check=True)


def load(path: Path) -> dict:
    if not path.exists():
        raise AssertionError(f"required evidence is missing: {path.relative_to(ROOT)}")
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> None:
    run(sys.executable, "-m", "unittest", "discover", "-s", "repro/tests", "-v")
    run(sys.executable, "repro/src/verify_heavy_tail_adagrad.py", "--output", "outputs/full_evidence.json")
    run(sys.executable, "repro/src/symbolic_proof.py", "--output", "repro/outputs/symbolic_proof.json")
    run(sys.executable, "repro/src/verify_c3_theorem33_hard_instance.py")
    run(sys.executable, "repro/src/audit_c3_theorem33_hard_instance.py")
    run(sys.executable, "repro/src/verify_c5_limitation.py")

    evidence = load(EVIDENCE)
    symbolic = load(SYMBOLIC)
    c3 = load(C3)
    c3_audit = load(C3_AUDIT)
    c5 = load(C5)
    empirical = load(EMPIRICAL)

    source_hashes = {
        relative: digest(ROOT / relative) for relative in SOURCE_PINS
    }
    assert source_hashes == SOURCE_PINS
    assert evidence["paper_id"] == "fiYjuwsbFE"
    assert evidence["source"]["tar_sha256"] == SOURCE_TAR_SHA256

    c1 = evidence["claims"]["claim_1_upper_rate"]
    c2 = evidence["claims"]["claim_2_tail_index_adaptivity"]
    c3_old = evidence["claims"]["claim_3_algorithm_dependent_lower_bound"]
    assert c1["cells"] == 100_001 and c1["sign_mismatches"] == 0
    assert c1["p_2_exponent"] == 0.25
    assert c2["algorithm_parameters"] == ["gradients", "gamma", "lam"]
    assert c2["max_source_algorithm_trajectory_difference"] == 0.0
    assert c2["negative_control_p_aware_trajectory_gap"] > 0.1
    assert c3_old["max_moment_over_budget"] <= 1.0 + 2e-12
    assert c3_old["max_recurrence_error"] < 3e-12
    assert c3_old["minimum_obstruction_event_probability"] >= 0.5

    assert symbolic["all_passed"] is True
    assert symbolic["claim_1_theorem_3_1"]["all_passed"] is True
    assert symbolic["claim_2_adaptivity"]["all_passed"] is True
    assert symbolic["claim_4_theorem_4_2"]["all_passed"] is True
    assert c3["claim_grade"] is True
    assert c3_audit["independent_audit_pass"] is True
    assert c3_audit["source_result_sha256"] == digest(C3)
    assert c5["all_checks_passed"] is True
    assert c5["verdict"] == "DOCUMENTED_LIMITATION"

    assert empirical["status"] == "RETAINED_REPORT_NOT_FRESH_CLONE"
    assert empirical["producer"] == "repro/src/empirical.py via repro/run_all.py"
    assert empirical["raw_json_committed"] is False
    assert empirical["claim_1"]["reported_cells"] == 30
    assert empirical["claim_1"]["reported_pass_cells"] == 30
    assert empirical["claim_2"]["reported_cells"] == 9
    assert empirical["claim_2"]["reported_pass_cells"] == 9
    assert empirical["claim_4"]["reported_cells"] == 18
    assert empirical["claim_4"]["reported_pass_cells"] == 17

    gate = {
        "schema_version": 1,
        "paper": {
            "title": "Can Adaptive Gradient Methods Converge under Heavy-Tailed Noise? A Case Study of AdaGrad",
            "arxiv": "2605.18694",
            "openreview": "fiYjuwsbFE",
            "authors": ["Zijian Liu"],
        },
        "repository": {
            "current_intended_name": "icml26-heavy-tail-adagrad",
            "current_intended_url": "https://github.com/MachineLearning-Nerd/icml26-heavy-tail-adagrad",
            "original_name": "icml26-repro-fiYjuwsbFE-heavy-tail-adagrad",
            "clean_room_implementation": True,
        },
        "gate_status": "SCOPED_PASS",
        "local_contract_passed": True,
        "strict_paper_gate": "NOT_READY",
        "overall_status": "VERIFIED_SCOPED_WITH_RETAINED_EMPIRICAL_REPORT",
        "claim_outcomes": {
            "C1_heavy_tail_rate": {
                "status": "VERIFIED_SCOPED",
                "local_evidence": "100001-point exponent/sign audit plus symbolic Theorem 3.1 reconstruction",
                "retained_empirical": "30/30 reported cells; raw empirical JSON absent",
            },
            "C2_tail_index_adaptivity": {
                "status": "VERIFIED_SCOPED",
                "local_evidence": "algorithm-input audit, trajectory equivalence, negative control, and symbolic reconstruction",
                "retained_empirical": "9/9 reported grid cells plus SGD control; raw empirical JSON absent",
            },
            "C3_algorithm_dependent_lower_bound": {
                "status": "VERIFIED_SCOPED",
                "local_evidence": "exact p=3/2 hard-instance certificate, independent audit, and finite audit",
                "scope": "one explicit theorem instantiation, not a universal machine-checked proof",
            },
            "C4_adagrad_norm_rate": {
                "status": "VERIFIED_SCOPED_WITH_EMPIRICAL_LIMITS",
                "local_evidence": "symbolic Theorem 4.2 reconstruction",
                "retained_empirical": "17/18 reported cells; p=1.2,d=1 is reported pre-asymptotic",
            },
            "C5_adagrad_limitation": {
                "status": "DOCUMENTED_LIMITATION",
                "local_evidence": "exact Fraction threshold check",
                "interpretation": "Theorem 3.1 is vacuous through p=4/3; this is not an empirical failure claim",
            },
        },
        "evidence": {
            "full_evidence_sha256": digest(EVIDENCE),
            "symbolic_proof_sha256": digest(SYMBOLIC),
            "c3_hard_instance_sha256": digest(C3),
            "c3_independent_audit_sha256": digest(C3_AUDIT),
            "c5_limitation_sha256": digest(C5),
            "source_tar_sha256_recorded": SOURCE_TAR_SHA256,
            "source_tar_present_in_clone": False,
            "source_file_sha256": source_hashes,
            "source_version_pinned": "arXiv 2605.18694v1",
        },
        "empirical_boundary": empirical,
        "branch_contract": {
            "main": "publication surface",
            "baseline/environment-audit": "baseline environment and existing finite audit",
            "audit/symbolic-proof-empirical": "symbolic proof reconstruction and retained empirical report",
            "audit/rigorous-proof-empirical": "rigorous proof/empirical audit history",
            "old_orx_branches_to_delete": True,
        },
        "identity_contract": {
            "name": "MachineLearning-Nerd",
            "email": "MachineLearning-Nerd@users.noreply.github.com",
        },
        "external_context": {
            "previous_judged_score": "7/10",
            "score_rejudgment_claimed": False,
        },
    }
    encoded = (json.dumps(gate, indent=2, sort_keys=True) + "\n").encode()
    for output in [ROOT / "publication_gate.json", ROOT / "outputs" / "publication_gate.json", ROOT / "outputs" / "RELEASE_CANDIDATE_READY.json"]:
        output.write_bytes(encoded)
    print(json.dumps(gate, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
