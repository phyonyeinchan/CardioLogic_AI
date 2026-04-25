"""Use-case service orchestrating validation, scoring and persistence."""

from __future__ import annotations

from src.models.patient import PatientInput
from src.models.result import AnalysisResult
from src.repositories.base import AnalysisRepository
from src.services.risk_rules import analyze_patient


class AnalyzerService:
    def __init__(self, repository: AnalysisRepository) -> None:
        self._repository = repository

    def run(self, data: dict) -> AnalysisResult:
        patient = PatientInput(**data)
        result = analyze_patient(patient)
        self._repository.save(patient, result)
        return result
