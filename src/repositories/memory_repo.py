"""In-memory repository implementation."""

from __future__ import annotations

from src.models.patient import PatientInput
from src.models.result import AnalysisResult


class InMemoryAnalysisRepository:
    def __init__(self) -> None:
        self._records: list[dict] = []

    def save(self, patient: PatientInput, result: AnalysisResult) -> None:
        self._records.append(
            {
                "patient": patient.model_dump(),
                "result": result.model_dump(),
            }
        )

    def list_records(self) -> list[dict]:
        return list(self._records)
