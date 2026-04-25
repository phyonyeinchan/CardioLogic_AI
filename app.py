"""Streamlit entrypoint."""

from __future__ import annotations

import streamlit as st
from pydantic import ValidationError

from src.config.settings import APP_DISCLAIMER, APP_TITLE
from src.repositories.memory_repo import InMemoryAnalysisRepository
from src.services.analyzer import AnalyzerService
from src.ui.forms import patient_input_form
from src.ui.results import render_result


def _get_service() -> AnalyzerService:
    if "repo" not in st.session_state:
        st.session_state.repo = InMemoryAnalysisRepository()
    return AnalyzerService(st.session_state.repo)


def main() -> None:
    st.set_page_config(page_title=APP_TITLE, page_icon=":stethoscope:")
    st.title(APP_TITLE)
    st.caption(APP_DISCLAIMER)

    submitted, payload = patient_input_form()
    if not submitted:
        return

    service = _get_service()
    try:
        result = service.run(payload)
    except ValidationError as exc:
        st.error("Invalid input. Please review entered values.")
        st.code(str(exc))
        return
    except ValueError as exc:
        st.error(str(exc))
        return

    render_result(result)


if __name__ == "__main__":
    main()
