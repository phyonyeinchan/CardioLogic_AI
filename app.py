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
import streamlit as st
from dataclasses import dataclass

# --- SECTION 1: SETTINGS & LOGIC (settings.py ထဲက အချက်အလက်များ) ---
@dataclass(frozen=True)
class AgeBand:
    min_age: int
    max_age: int
    points: int
    label: str

AGE_BANDS = (
    AgeBand(min_age=18, max_age=39, points=0, label="Age < 40"),
    AgeBand(min_age=40, max_age=59, points=2, label="Age 40-59"),
    AgeBand(min_age=60, max_age=120, points=4, label="Age >= 60")
)

RISK_SCORE_THRESHOLDS = {
    "Normal": (0, 3, "green"),
    "Monitor": (4, 7, "orange"),
    "Urgent referral": (8, 100, "red")
}

# --- SECTION 2: FUNCTION TO CALCULATE RISK ---
def calculate_risk(age, bp, ecg_ischemia):
    total_score = 0
    
    # ၁။ အသက်အလိုက် အမှတ်တွက်ခြင်း
    for band in AGE_BANDS:
        if band.min_age <= age <= band.max_age:
            total_score += band.points
            break
            
    # ၂။ သွေးဖိအား (BP) အလိုက် အမှတ်တွက်ခြင်း (ဥပမာ Logic)
    if bp >= 140:
        total_score += 3
    elif bp >= 120:
        total_score += 1
        
    # ၃။ ECG ရလဒ်အလိုက် အမှတ်တွက်ခြင်း
    if ecg_ischemia:
        total_score += 4
        
    return total_score

# --- SECTION 3: STREAMLIT UI (WEB APP) ---
st.set_page_config(page_title="CardioLogic AI", page_icon="❤️")

st.title("❤️ CardioLogic_AI")
st.subheader("နှလုံးကျန်းမာရေး အန္တရာယ် ဆန်းစစ်ချက်")
st.write("လူနာ၏ အချက်အလက်များကို အောက်တွင် ထည့်သွင်းပေးပါ။")

# Form တည်ဆောက်ခြင်း
with st.form("patient_data_form"):
    col1, col2 = st.columns(2)
    
    with col1:
        age = st.number_input("အသက် (Age)", min_value=18, max_value=120, value=30)
        bp = st.number_input("သွေးဖိအား - အပေါ်သွေး (Systolic BP)", min_value=70, max_value=250, value=120)
    
    with col2:
        ecg_finding = st.selectbox(
            "ECG ရလဒ် (ECG Findings)",
            ["Normal (ပုံမှန်)", "ST elevation/depression suggestive of ischemia"]
        )
    
    submit_button = st.form_submit_button("Analysis လုပ်မည်")

# ရလဒ်ပြသခြင်း
if submit_button:
    is_ischemia = ecg_finding != "Normal (ပုံမှန်)"
    score = calculate_risk(age, bp, is_ischemia)
    
    st.divider()
    st.markdown(f"### စုစုပေါင်း အမှတ် (Total Risk Score): **{score}**")
    
    # Threshold အလိုက် အဆင့်ခွဲခြားခြင်း
    status = ""
    color = ""
    for label, (low, high, c) in RISK_SCORE_THRESHOLDS.items():
        if low <= score <= high:
            status = label
            color = c
            break
    
    # ရလဒ်ကို အရောင်ဖြင့် ပြသခြင်း
    if status == "Normal":
        st.success(f"အခြေအနေ: **{status}**")
        st.write("✅ သင်၏ နှလုံးကျန်းမာရေး အခြေအနေ ကောင်းမွန်ပါသည်။")
    elif status == "Monitor":
        st.warning(f"အခြေအနေ: **{status}**")
        st.write("⚠️ ကျန်းမာရေးကို ဂရုစိုက်ရန်နှင့် ပုံမှန်စစ်ဆေးမှု ပြုလုပ်ရန် လိုအပ်ပါသည်။")
    else:
        st.error(f"အခြေအနေ: **{status}**")
        st.write("🚨 **အရေးကြီးသည်:** ဆရာဝန်နှင့် အမြန်ဆုံး ပြသတိုင်ပင်ပါ။")
import streamlit as st
from dataclasses import dataclass

# --- SECTION 1: SETTINGS & LOGIC ---
@dataclass(frozen=True)
class AgeBand:
    min_age: int
    max_age: int
    points: int
    label: str

AGE_BANDS = (
    AgeBand(min_age=18, max_age=39, points=0, label="Age < 40"),
    AgeBand(min_age=40, max_age=59, points=2, label="Age 40-59"),
    AgeBand(min_age=60, max_age=120, points=4, label="Age >= 60")
)

RISK_SCORE_THRESHOLDS = {
    "Normal": (0, 3, "green"),
    "Monitor": (4, 7, "orange"),
    "Urgent referral": (8, 100, "red")
}

# --- SECTION 2: FUNCTION TO CALCULATE RISK ---
def calculate_risk(age, bp, ecg_ischemia):
    total_score = 0
    
    # 1. Age-based points
    for band in AGE_BANDS:
        if band.min_age <= age <= band.max_age:
            total_score += band.points
            break
            
    # 2. Blood Pressure points (Example Logic)
    if bp >= 140:
        total_score += 3
    elif bp >= 120:
        total_score += 1
        
    # 3. ECG findings points
    if ecg_ischemia:
        total_score += 4
        
    return total_score

# --- SECTION 3: STREAMLIT UI (WEB APP) ---
st.set_page_config(page_title="CardioLogic AI", page_icon="❤️")

st.title("❤️ CardioLogic_AI")
st.subheader("Cardiovascular Risk Assessment Tool")
st.write("Please enter the patient information below for risk analysis.")

# Input Form
with st.form("patient_data_form"):
    col1, col2 = st.columns(2)
    
    with col1:
        age = st.number_input("Age", min_value=18, max_value=120, value=30)
        bp = st.number_input("Systolic BP (mmHg)", min_value=70, max_value=250, value=120)
    
    with col2:
        ecg_finding = st.selectbox(
            "ECG Findings",
            ["Normal", "ST elevation/depression suggestive of ischemia"]
        )
    
    submit_button = st.form_submit_button("Analyze")

# Result Display
if submit_button:
    is_ischemia = ecg_finding != "Normal"
    score = calculate_risk(age, bp, is_ischemia)
    
    st.divider()
    st.markdown(f"### Total Risk Score: **{score}**")
    
    # Mapping results based on thresholds
    status = ""
    color = ""
    for label, (low, high, c) in RISK_SCORE_THRESHOLDS.items():
        if low <= score <= high:
            status = label
            color = c
            break
    
    # Display Result with appropriate formatting
    if status == "Normal":
        st.success(f"Status: **{status}**")
        st.write("✅ The patient's cardiac risk profile appears to be within the normal range.")
    elif status == "Monitor":
        st.warning(f"Status: **{status}**")
        st.write("⚠️ Regular monitoring and follow-up clinical examinations are recommended.")
    else:
        st.error(f"Status: **{status}**")
        st.write("🚨 **Urgent Notice:** Immediate clinical evaluation and specialist referral are required.")
# --- FOOTER SECTION ---
st.divider()  # မျဉ်းတားလေးတစ်ခု ခံပေးတာပါ
st.caption("⚠️ **Disclaimer:** This tool is for educational purposes only and not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.")
# --- PROFESSIONAL FOOTER ---
st.markdown("---")
footer_html = """
<div style='text-align: center; color: grey; font-size: 0.8em;'>
    <p>⚠️ <b>Disclaimer:</b> This tool is for educational purposes only and is not a substitute for professional medical advice.</p>
    <p>© 2026 CardioLogic_AI Project | For Global Health Research</p>
</div>
"""
st.markdown(footer_html, unsafe_allow_html=True)
# ... (အရင်က ကုဒ်များ)

if submit_button:
    # ... (ရလဒ်ပြသသည့် ကုဒ်များ)
    st.write("Analysis Complete.")

# ဤနေရာတွင် Disclaimer ကို ထည့်ပါ
st.divider()
st.caption("⚠️ Disclaimer: This tool is for educational purposes only...")
