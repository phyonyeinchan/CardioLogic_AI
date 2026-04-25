"""Central configuration for scoring thresholds and labels."""

from __future__ import annotations

from dataclasses import dataclass


APP_TITLE = "Cardiology Risk Support Tool"
APP_DISCLAIMER = (
    "This tool is for clinical support only and is not a standalone diagnosis."
)


ECG_OPTIONS = (
    "Normal",
    "Minor ST-T changes",
    "Atrial fibrillation",
    "ST elevation/depression suggestive of ischemia",
)


ECG_POINTS = {
    "Normal": 0,
    "Minor ST-T changes": 2,
    "Atrial fibrillation": 4,
    "ST elevation/depression suggestive of ischemia": 6,
}


URGENT_ECG_FINDINGS = {
    "Atrial fibrillation",
    "ST elevation/depression suggestive of ischemia",
}


@dataclass(frozen=True)
class AgeBand:
    min_age: int
    max_age: int
    points: int
    label: str


AGE_BANDS = (
    AgeBand(min_age=18, max_age=39, points=0, label="Age < 40"),
    AgeBand(min_age=40, max_age=59, points=2, label="Age 40-59"),
    AgeBand(min_age=60, max_age=120, points=4, label="Age >= 60"),
)


RISK_SCORE_THRESHOLDS = {
    "Normal": (0, 3),
    "Monitor": (4, 7),
    "Urgent referral": (8, 100),
}
