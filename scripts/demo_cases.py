"""Run fixed demo scenarios for quick regression checks."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

from src.models.patient import PatientInput
from src.services.risk_rules import analyze_patient


CASES = [
    {
        "name": "Likely normal",
        "input": {
            "age": 32,
            "systolic_bp": 118,
            "diastolic_bp": 76,
            "ecg_finding": "Normal",
        },
        "expected_score": 0,
        "expected_triage": "Normal",
    },
    {
        "name": "Monitor",
        "input": {
            "age": 48,
            "systolic_bp": 132,
            "diastolic_bp": 84,
            "ecg_finding": "Minor ST-T changes",
        },
        "expected_score": 6,
        "expected_triage": "Monitor",
    },
    {
        "name": "Urgent referral",
        "input": {
            "age": 64,
            "systolic_bp": 150,
            "diastolic_bp": 95,
            "ecg_finding": "Atrial fibrillation",
        },
        "expected_score": 12,
        "expected_triage": "Urgent referral",
    },
]


def run_case(case: dict) -> bool:
    patient = PatientInput(**case["input"])
    result = analyze_patient(patient)

    score_ok = result.risk_score == case["expected_score"]
    triage_ok = result.triage == case["expected_triage"]
    passed = score_ok and triage_ok

    print(f"\nCase: {case['name']}")
    print(f"Input: {case['input']}")
    print(
        "Expected -> score: "
        f"{case['expected_score']}, triage: {case['expected_triage']}"
    )
    print(f"Actual   -> score: {result.risk_score}, triage: {result.triage}")
    print(f"Result: {'PASS' if passed else 'FAIL'}")
    return passed


def main() -> None:
    total = len(CASES)
    passed = sum(run_case(case) for case in CASES)
    print(f"\nSummary: {passed}/{total} scenarios passed.")


if __name__ == "__main__":
    main()
