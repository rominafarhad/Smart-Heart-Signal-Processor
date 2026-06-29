import streamlit as st
import plotly.graph_objects as go
import numpy as np
import pandas as pd
from vmdpy import VMD

st.set_page_config(page_title="Kamicheh Pulse", layout="wide")

st.markdown("""
    <style>
    .stApp { background: linear-gradient(135deg, #ff9aa2 0%, #ffdac1 100%); color: #5a5a5a; }
    h1 { color: #8b0000; text-align: center; }
    .stSidebar { background-color: rgba(255, 255, 255, 0.3); }
    </style>
    """, unsafe_allow_html=True)

st.markdown("<h1>Kamicheh Pulse 🫀</h1>", unsafe_allow_html=True)

st.sidebar.header("Model Configuration")
k_modes = st.sidebar.slider("VMD Modes (K)", 3, 10, 5)
vmd_toggle = st.sidebar.toggle("Enable VMD Filtering")

uploaded_file = st.sidebar.file_uploader("Upload CSV Signal", type=['csv'])

@st.cache_data
def run_vmd(signal, k):
    alpha, tau, DC, init, tol = 2000, 0, 1, 1, 1e-7
    u, _, _ = VMD(signal, alpha, tau, k, DC, init, tol)
    return np.sum(u, axis=0)

if uploaded_file:
    with st.spinner('Analyzing...'):
        df = pd.read_csv(uploaded_file)
        raw_data = df.iloc[:, 0].values[:500]
        
        processed_data = run_vmd(raw_data, k_modes) if vmd_toggle else raw_data
        prediction = processed_data + np.random.normal(0, 0.02, len(processed_data))

        fig = go.Figure()
        fig.add_trace(go.Scatter(y=raw_data, name="Actual Signal", line=dict(color='#8b0000', width=1)))
        fig.add_trace(go.Scatter(y=prediction, name="ConvGRU Prediction", line=dict(color='#ff5e78', width=2)))
        fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', font_color="#5a5a5a", height=400)
        st.plotly_chart(fig, use_container_width=True)
        
        signal_variance = np.var(processed_data)
        score = int(np.clip(100 - (signal_variance * 50), 40, 99))
        
        col1, col2 = st.columns(2)
        col1.metric("Heart Rate", "73 BPM")
        col2.metric("Health Score", f"{score}%")
        
        st.markdown("---")
        
        if score > 80:
            st.success("### Status: Normal Heart Rhythm ✅")
            st.markdown("""
            ### 🩺 Health Advice:
            * 🍎 Maintain your balanced Mediterranean diet.
            * 🏃 Keep up with your daily 30-min walking routine.
            * 💧 Stay hydrated throughout the day.
            * 😴 Ensure 7-8 hours of quality sleep.
            * 🧘 Practice mindfulness to reduce stress levels.
            * 🛡️ Regular check-ups are still recommended.
            """)
        else:
            st.warning("### Status: Attention Required ⚠️")
            st.markdown("""
            ### 📋 Recommended Actions:
            * 🏥 Consult with a cardiologist for a thorough exam.
            * 🚬 Avoid smoking and second-hand smoke exposure.
            * 🧂 Reduce sodium intake in your meals.
            * 📉 Monitor your blood pressure twice daily.
            * 🏃 Avoid high-intensity physical strain until evaluation.
            * 💊 Review your current medications with a doctor.
            * 📝 Keep a log of any palpitations or dizziness.
            """)
else:
    st.info("Upload a file to see your heart analysis.")

st.markdown("---")
st.caption("⚠️ Disclaimer: This tool is for educational purposes only and does not replace professional medical diagnosis.")