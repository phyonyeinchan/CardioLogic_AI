"""Domain models for patient input."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field, field_validator

from src.config.settings import ECG_OPTIONS


ECGFinding = Literal[
    "Normal",
    "Minor ST-T changes",
    "Atrial fibrillation",
    "ST elevation/depression suggestive of ischemia",
]


class PatientInput(BaseModel):
    age: int = Field(..., ge=18, le=120)
    systolic_bp: int = Field(..., ge=70, le=260)
    diastolic_bp: int = Field(..., ge=40, le=160)
    ecg_finding: ECGFinding

    @field_validator("ecg_finding")
    @classmethod
    def ensure_supported_ecg(cls, value: str) -> str:
        if value not in ECG_OPTIONS:
            raise ValueError("Unsupported ECG finding option.")
        return value

    @field_validator("diastolic_bp")
    @classmethod
    def ensure_bp_consistency(cls, value: int, info) -> int:
        systolic = info.data.get("systolic_bp")
        if systolic is not None and value >= systolic:
            raise ValueError("Diastolic BP must be less than systolic BP.")
        return value
