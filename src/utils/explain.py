"""Explainability helpers."""

from __future__ import annotations

from src.models.result import RiskFactor


def render_factor_note(factor: RiskFactor) -> str:
    sign = "+" if factor.points > 0 else ""
    return f"{factor.name}: {sign}{factor.points} ({factor.rationale})"
