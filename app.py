import streamlit as st
import plotly.graph_objects as go
from dataclasses import dataclass

# --- 1. SETTINGS & LOGIC ---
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

# --- 2. SIDEBAR (USER GUIDE) ---
with st.sidebar:
    st.title("📖 User Guide")
    st.markdown("""
    ### How to use:
    1. Enter the patient's **Age**.
    2. Input **Systolic Blood Pressure**.
    3. Select **ECG Findings** from the dropdown.
    4. Click **Analyze** to see the risk level.
    
    ### About the Score:
    - **0-3:** Normal (Low Risk)
    - **4-7:** Monitor (Moderate Risk)
    - **8+:** Urgent (High Risk)
    """)
    st.divider()
    st.info("This project is open-source and aims to support clinical decision-making.")

# --- 3. MAIN UI ---
st.set_page_config(page_title="CardioLogic AI", page_icon="❤️", layout="wide")
st.title("❤️ CardioLogic_AI")
st.subheader("Cardiovascular Risk Assessment Dashboard")

with st.form("main_patient_form"):
    col1, col2 = st.columns(2)
    with col1:
        age = st.number_input("Patient Age", min_value=18, max_value=120, value=30)
        bp = st.number_input("Systolic BP (mmHg)", min_value=70, max_value=250, value=120)
    with col2:
        ecg_finding = st.selectbox("ECG Findings", ["Normal", "ST elevation/depression suggestive of ischemia"])
    
    submit = st.form_submit_button("Analyze Patient Risk")

if submit:
    ischemia = ecg_finding != "Normal"
    score = calculate_risk(age, bp, ischemia)
    
    st.divider()
    
    # Layout for Result & Chart
    res_col1, res_col2 = st.columns([1, 2])
    
    with res_col1:
        st.markdown(f"### Assessment Result")
        st.metric(label="Total Risk Score", value=score)
        
        if score <= 3:
            st.success("STATUS: NORMAL")
            st.write("✅ Low cardiac risk detected.")
        elif score <= 7:
            st.warning("STATUS: MONITOR")
            st.write("⚠️ Moderate risk. Follow-up required.")
        else:
            st.error("STATUS: URGENT")
            st.write("🚨 High risk. Specialist referral needed.")

    with res_col2:
        # GAUGE CHART (ဒိုင်ခွက်ပုံစံ)
        fig = go.Figure(go.Indicator(
            mode = "gauge+number",
            value = score,
            domain = {'x': [0, 1], 'y': [0, 1]},
            title = {'text': "Risk Level Gauge"},
            gauge = {
                'axis': {'range': [None, 12], 'tickwidth': 1},
                'bar': {'color': "black"},
                'steps': [
                    {'range': [0, 3], 'color': "green"},
                    {'range': [3, 7], 'color': "orange"},
                    {'range': [7, 12], 'color': "red"}
                ],
                'threshold': {
                    'line': {'color': "white", 'width': 4},
                    'thickness': 0.75,
                    'value': score
                }
            }
        ))
        fig.update_layout(height=350, margin=dict(l=20, r=20, t=50, b=20))
        st.plotly_chart(fig, use_container_width=True)

# Footer Disclaimer
st.divider()
st.caption("⚠️ **Disclaimer:** This tool is for educational purposes only and is not a substitute for professional medical advice.")
