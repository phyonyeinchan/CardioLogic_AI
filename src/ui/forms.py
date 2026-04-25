"""UI form components."""

from __future__ import annotations

import streamlit as st

from src.config.settings import ECG_OPTIONS


def patient_input_form() -> tuple[bool, dict]:
    with st.form("patient_form"):
        age = st.number_input("Age", min_value=18, max_value=120, value=45, step=1)
        systolic_bp = st.number_input(
            "Systolic BP (mmHg)", min_value=70, max_value=260, value=128, step=1
        )
        diastolic_bp = st.number_input(
            "Diastolic BP (mmHg)", min_value=40, max_value=160, value=82, step=1
        )
        ecg_finding = st.selectbox("ECG finding", options=ECG_OPTIONS)
        submitted = st.form_submit_button("Analyze")

    payload = {
        "age": int(age),
        "systolic_bp": int(systolic_bp),
        "diastolic_bp": int(diastolic_bp),
        "ecg_finding": ecg_finding,
    }
    return submitted, payload
