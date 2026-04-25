"""Risk scoring and triage rules."""

from __future__ import annotations

from src.config.settings import (
    AGE_BANDS,
    ECG_POINTS,
    RISK_SCORE_THRESHOLDS,
    URGENT_ECG_FINDINGS,
)
from src.models.patient import PatientInput
from src.models.result import AnalysisResult, RiskFactor
from src.utils.explain import render_factor_note


def bp_category_and_points(systolic: int, diastolic: int) -> tuple[str, int]:
    if systolic >= 180 or diastolic >= 120:
        return "Hypertensive crisis", 6
    if systolic >= 140 or diastolic >= 90:
        return "Stage 2 hypertension", 4
    if 130 <= systolic <= 139 or 80 <= diastolic <= 89:
        return "Stage 1 hypertension", 2
    if 120 <= systolic <= 129 and diastolic < 80:
        return "Elevated BP", 1
    return "Normal BP", 0


def age_points(age: int) -> tuple[str, int]:
    for band in AGE_BANDS:
        if band.min_age <= age <= band.max_age:
            return band.label, band.points
    return "Age out of band", 0


def triage_from_score(score: int) -> str:
    for label, (minimum, maximum) in RISK_SCORE_THRESHOLDS.items():
        if minimum <= score <= maximum:
            return label
    return "Monitor"


def analyze_patient(patient: PatientInput) -> AnalysisResult:
    age_label, age_score = age_points(patient.age)
    bp_label, bp_score = bp_category_and_points(patient.systolic_bp, patient.diastolic_bp)
    ecg_score = ECG_POINTS[patient.ecg_finding]

    factors = [
        RiskFactor(
            name="Age",
            points=age_score,
            rationale=f"{age_label} contributes {age_score} point(s).",
        ),
        RiskFactor(
            name="Blood pressure",
            points=bp_score,
            rationale=f"{bp_label} contributes {bp_score} point(s).",
        ),
        RiskFactor(
            name="ECG",
            points=ecg_score,
            rationale=f"{patient.ecg_finding} contributes {ecg_score} point(s).",
        ),
    ]

    risk_score = sum(item.points for item in factors)
    triage = triage_from_score(risk_score)

    # Hard-stop escalation for severe combined findings.
    if patient.ecg_finding in URGENT_ECG_FINDINGS and bp_score >= 4:
        triage = "Urgent referral"

    notes = [render_factor_note(factor) for factor in factors]
    if triage == "Urgent referral":
        notes.append("Escalated due to severe ECG finding and/or high blood pressure profile.")

    return AnalysisResult(
        risk_score=risk_score,
        triage=triage,
        factors=factors,
        notes=notes,
    )
