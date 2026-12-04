import streamlit as st

def apply_custom_styles():
    st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #edf4ff 0%, #ffffff 65%);
    }
    [data-testid="stMain"] .block-container {
        max-width: 1150px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }
    h1 { color: #173b70 !important; font-weight: 800 !important; }
    h2, h3 { color: #244a78 !important; }
    [data-testid="stSidebar"] {
        background-color: #e8f0fc;
    }
    [data-testid="stMetric"] {
        background: white;
        border: 1px solid #d5e2f5;
        border-radius: 14px;
        padding: 15px;
        box-shadow: 0 3px 10px rgba(30,64,120,.07);
    }
    .stButton button {
        background: #2457a6 !important;
        color: white !important;
        border-radius: 9px !important;
        border: 0 !important;
    }
    </style>
    """, unsafe_allow_html=True)
