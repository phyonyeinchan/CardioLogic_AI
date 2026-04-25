"""Repository abstraction for persistence."""

from __future__ import annotations

from typing import Protocol

from src.models.patient import PatientInput
from src.models.result import AnalysisResult


class AnalysisRepository(Protocol):
    def save(self, patient: PatientInput, result: AnalysisResult) -> None:
        """Persist analyzed records."""

    def list_records(self) -> list[dict]:
        """Return stored records for future UI/reporting use."""
