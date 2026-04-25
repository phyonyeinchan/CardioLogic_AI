"""Analysis output models."""

from __future__ import annotations

from pydantic import BaseModel, Field


class RiskFactor(BaseModel):
    name: str
    points: int
    rationale: str


class AnalysisResult(BaseModel):
    risk_score: int = Field(..., ge=0)
    triage: str
    factors: list[RiskFactor]
    notes: list[str]
