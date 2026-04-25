from src.models.patient import PatientInput
from src.services.risk_rules import analyze_patient, bp_category_and_points, triage_from_score


def test_bp_category_boundaries() -> None:
    assert bp_category_and_points(118, 76) == ("Normal BP", 0)
    assert bp_category_and_points(125, 78) == ("Elevated BP", 1)
    assert bp_category_and_points(132, 84) == ("Stage 1 hypertension", 2)
    assert bp_category_and_points(145, 92) == ("Stage 2 hypertension", 4)
    assert bp_category_and_points(182, 121) == ("Hypertensive crisis", 6)


def test_triage_from_score_levels() -> None:
    assert triage_from_score(2) == "Normal"
    assert triage_from_score(5) == "Monitor"
    assert triage_from_score(9) == "Urgent referral"


def test_hard_stop_urgent_escalation() -> None:
    patient = PatientInput(
        age=62,
        systolic_bp=150,
        diastolic_bp=95,
        ecg_finding="Atrial fibrillation",
    )
    result = analyze_patient(patient)
    assert result.triage == "Urgent referral"
    assert result.risk_score >= 8
