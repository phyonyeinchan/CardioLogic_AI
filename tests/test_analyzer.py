import pytest

from src.repositories.memory_repo import InMemoryAnalysisRepository
from src.services.analyzer import AnalyzerService


def test_analyzer_runs_and_persists_record() -> None:
    repo = InMemoryAnalysisRepository()
    service = AnalyzerService(repo)

    result = service.run(
        {
            "age": 41,
            "systolic_bp": 136,
            "diastolic_bp": 86,
            "ecg_finding": "Minor ST-T changes",
        }
    )

    records = repo.list_records()
    assert result.triage in {"Normal", "Monitor", "Urgent referral"}
    assert len(records) == 1
    assert records[0]["patient"]["age"] == 41


def test_analyzer_rejects_invalid_bp() -> None:
    repo = InMemoryAnalysisRepository()
    service = AnalyzerService(repo)

    with pytest.raises(Exception):
        service.run(
            {
                "age": 50,
                "systolic_bp": 110,
                "diastolic_bp": 115,
                "ecg_finding": "Normal",
            }
        )
