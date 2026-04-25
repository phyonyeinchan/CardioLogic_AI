"""UI result rendering components."""

from __future__ import annotations

import streamlit as st

from src.models.result import AnalysisResult


def render_result(result: AnalysisResult) -> None:
    st.subheader("Analysis Output")
    st.metric("Risk score", result.risk_score)

    if result.triage == "Urgent referral":
        st.error(f"Triage: {result.triage}")
    elif result.triage == "Monitor":
        st.warning(f"Triage: {result.triage}")
    else:
        st.success(f"Triage: {result.triage}")

    st.markdown("### Factor breakdown")
    for factor in result.factors:
        st.write(f"- **{factor.name}**: {factor.points} point(s) - {factor.rationale}")

    st.markdown("### Notes")
    for note in result.notes:
        st.write(f"- {note}")
