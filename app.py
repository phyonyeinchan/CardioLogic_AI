import streamlit as st
from dataclasses import dataclass

# --- Logic Settings ---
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
    "Normal": (0, 3),
    "Monitor": (4, 7),
    "Urgent referral": (8, 100)
}

def calculate_risk(age, bp, ecg_ischemia):
    score = 0
    for band in AGE_BANDS:
        if band.min_age <= age <= band.max_age:
            score += band.points
            break
    if bp >= 140: score += 3
    elif bp >= 120: score += 1
    if ecg_ischemia: score += 4
    return score

# --- UI Layout ---
st.set_page_config(page_title="CardioLogic AI", page_icon="❤️")
st.title("❤️ CardioLogic_AI")
st.subheader("Cardiovascular Risk Assessment Tool")

# Form (ဒီနာမည် "patient_form" က တစ်ခုပဲ ရှိရပါမယ်)
with st.form("patient_form"):
    col1, col2 = st.columns(2)
    with col1:
        age = st.number_input("Age", min_value=18, max_value=120, value=30)
        bp = st.number_input("Systolic BP (mmHg)", min_value=70, max_value=250, value=120)
    with col2:
        ecg_finding = st.selectbox("ECG Findings", ["Normal", "ST elevation/depression suggestive of ischemia"])
    
    submit = st.form_submit_button("Analyze")

if submit:
    ischemia = ecg_finding != "Normal"
    score = calculate_risk(age, bp, ischemia)
    st.divider()
    st.markdown(f"### Total Risk Score: **{score}**")
    
    # Result logic
    if score <= 3:
        st.success("Status: **Normal**\n\n✅ Profile is within normal range.")
    elif score <= 7:
        st.warning("Status: **Monitor**\n\n⚠️ Regular follow-up is recommended.")
    else:
        st.error("Status: **Urgent referral**\n\n🚨 Immediate specialist consultation required.")

# Disclaimer (Footer)
st.divider()
st.caption("⚠️ **Disclaimer:** This tool is for educational purposes only and is not a substitute for professional medical advice.")
