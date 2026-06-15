# ============================================================
# MEDIPREDICT AI - COMPLETE DISEASE PREDICTION SYSTEM
# Full-Stack Python Application using Streamlit
#
# HOW TO RUN:
# 1. pip install streamlit plotly pandas reportlab
# 2. streamlit run app.py
# ============================================================

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
from datetime import datetime
import json
import sys
import os

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from data.disease_data import DISEASE_DATA, ALL_SYMPTOMS, predict_disease
from utils.auth import (
    register_user, login_user, get_all_users, 
    save_prediction, get_user_history, get_all_history,
    ensure_data_files, delete_user_history, update_user_profile
)
from utils.pdf_generator import generate_pdf_report

# ─────────────────────────────────────────────────────
# PAGE CONFIGURATION
# ─────────────────────────────────────────────────────
st.set_page_config(
    page_title="MediPredict AI",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─────────────────────────────────────────────────────
# CUSTOM CSS - Professional Medical Dashboard
# ─────────────────────────────────────────────────────
def load_css():
    st.markdown("""
    <style>
    /* ── Google Fonts ── */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Poppins:wght@400;600;700&display=swap');
    
    /* ── Global ── */
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    
    /* ── Main Background ── */
    .stApp {
        background: linear-gradient(135deg, #0a0e1a 0%, #0d1421 50%, #0a1628 100%);
        min-height: 100vh;
    }
    
    /* ── Sidebar ── */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0d1b2a 0%, #112240 100%);
        border-right: 1px solid rgba(0, 188, 212, 0.2);
    }
    [data-testid="stSidebar"] * { color: #e2e8f0 !important; }
    
    /* ── Cards ── */
    .metric-card {
        background: linear-gradient(135deg, #112240 0%, #1a2f4a 100%);
        border: 1px solid rgba(0, 188, 212, 0.25);
        border-radius: 16px;
        padding: 20px 24px;
        margin: 8px 0;
        transition: transform 0.2s, box-shadow 0.2s;
        box-shadow: 0 4px 20px rgba(0,0,0,0.3);
    }
    .metric-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 30px rgba(0, 188, 212, 0.15);
    }
    .metric-number {
        font-family: 'Poppins', sans-serif;
        font-size: 2.4rem;
        font-weight: 700;
        background: linear-gradient(135deg, #00bcd4, #0288d1);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        line-height: 1;
    }
    .metric-label {
        font-size: 0.82rem;
        color: #94a3b8 !important;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        margin-top: 4px;
        font-weight: 500;
    }
    .metric-icon { font-size: 1.8rem; margin-bottom: 8px; }
    
    /* ── Section Headers ── */
    .section-header {
        font-family: 'Poppins', sans-serif;
        font-size: 1.5rem;
        font-weight: 700;
        color: #e2e8f0;
        padding: 12px 0 8px 0;
        border-bottom: 2px solid rgba(0, 188, 212, 0.4);
        margin-bottom: 20px;
    }
    
    /* ── Prediction Result Cards ── */
    .pred-card {
        background: linear-gradient(135deg, #112240, #163154);
        border-radius: 14px;
        padding: 18px 22px;
        margin: 10px 0;
        border-left: 4px solid #00bcd4;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
    }
    .pred-card.high { border-left-color: #f44336; }
    .pred-card.moderate { border-left-color: #ff9800; }
    .pred-card.mild { border-left-color: #4caf50; }
    .pred-card.critical { border-left-color: #9c27b0; }
    
    .pred-disease-name {
        font-family: 'Poppins', sans-serif;
        font-size: 1.25rem;
        font-weight: 700;
        color: #e2e8f0;
    }
    .pred-confidence {
        font-size: 0.9rem;
        color: #00bcd4;
        font-weight: 600;
    }
    .pred-badge {
        display: inline-block;
        padding: 3px 10px;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 600;
        letter-spacing: 0.04em;
        text-transform: uppercase;
    }
    .severity-critical { background: rgba(156,39,176,0.2); color: #ce93d8; border: 1px solid rgba(156,39,176,0.4); }
    .severity-high { background: rgba(244,67,54,0.2); color: #ef9a9a; border: 1px solid rgba(244,67,54,0.4); }
    .severity-moderate { background: rgba(255,152,0,0.2); color: #ffcc80; border: 1px solid rgba(255,152,0,0.4); }
    .severity-mild { background: rgba(76,175,80,0.2); color: #a5d6a7; border: 1px solid rgba(76,175,80,0.4); }
    
    /* ── Confidence Bar ── */
    .conf-bar-bg {
        background: rgba(255,255,255,0.08);
        border-radius: 100px;
        height: 8px;
        margin: 8px 0;
        overflow: hidden;
    }
    .conf-bar-fill {
        height: 100%;
        border-radius: 100px;
        background: linear-gradient(90deg, #0288d1, #00bcd4);
        transition: width 0.6s ease;
    }
    
    /* ── Info Sections ── */
    .info-section {
        background: rgba(17, 34, 64, 0.8);
        border-radius: 12px;
        padding: 16px 20px;
        margin: 8px 0;
        border: 1px solid rgba(0, 188, 212, 0.15);
    }
    .info-title {
        font-size: 0.95rem;
        font-weight: 700;
        color: #00bcd4;
        margin-bottom: 10px;
        text-transform: uppercase;
        letter-spacing: 0.06em;
    }
    .info-item {
        font-size: 0.88rem;
        color: #cbd5e1;
        padding: 4px 0;
        padding-left: 14px;
        position: relative;
    }
    .info-item::before {
        content: "▸";
        position: absolute;
        left: 0;
        color: #00bcd4;
    }
    
    /* ── Login/Register Form ── */
    .auth-container {
        max-width: 480px;
        margin: 0 auto;
        background: linear-gradient(135deg, #112240, #1a2f4a);
        border-radius: 20px;
        padding: 40px;
        border: 1px solid rgba(0, 188, 212, 0.25);
        box-shadow: 0 20px 60px rgba(0,0,0,0.4);
    }
    .auth-title {
        font-family: 'Poppins', sans-serif;
        font-size: 2.2rem;
        font-weight: 700;
        text-align: center;
        background: linear-gradient(135deg, #00bcd4, #0288d1);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 8px;
    }
    
    /* ── Streamlit Widget Overrides ── */
    .stTextInput > div > div > input,
    .stSelectbox > div > div > select,
    .stNumberInput > div > div > input {
        background-color: #ffffff !important;
        border: 1px solid rgba(0,188,212,0.5) !important;
        border-radius: 10px !important;
        color: #000000 !important;
        font-family: 'Inter', sans-serif !important;
    }
    .stTextInput > div > div > input:focus {
        border-color: #00bcd4 !important;
        box-shadow: 0 0 0 2px rgba(0,188,212,0.2) !important;
        color: #000000 !important;
    }
    .stTextInput > div > div > input::placeholder {
        color: #888888 !important;
    }
    .stNumberInput > div > div > input {
        color: #000000 !important;
        background-color: #ffffff !important;
    }
    .stMultiSelect > div {
        background-color: #ffffff !important;
        border: 1px solid rgba(0,188,212,0.5) !important;
        border-radius: 10px !important;
        color: #000000 !important;
    }
    .stMultiSelect > div > div {
        color: #000000 !important;
    }
    div[data-baseweb="select"] input {
        color: #000000 !important;
    }
    div[data-baseweb="select"] div {
        color: #000000 !important;
    }
    .stButton > button {
        background: linear-gradient(135deg, #0288d1, #00bcd4) !important;
        color: white !important;
        border: none !important;
        border-radius: 10px !important;
        font-family: 'Inter', sans-serif !important;
        font-weight: 600 !important;
        font-size: 0.95rem !important;
        padding: 10px 24px !important;
        transition: all 0.2s !important;
        letter-spacing: 0.02em !important;
    }
    .stButton > button:hover {
        transform: translateY(-1px) !important;
        box-shadow: 0 6px 20px rgba(0,188,212,0.4) !important;
    }
    .stTabs [data-baseweb="tab"] {
        color: #94a3b8 !important;
        font-family: 'Inter', sans-serif !important;
        font-weight: 500 !important;
    }
    .stTabs [aria-selected="true"] {
        color: #00bcd4 !important;
        font-weight: 700 !important;
    }
    label, .stMarkdown, p {
        color: #cbd5e1 !important;
    }
    h1, h2, h3 { color: #e2e8f0 !important; }
    .stSuccess { border-radius: 10px !important; }
    .stError { border-radius: 10px !important; }
    .stWarning { border-radius: 10px !important; }
    .stInfo { border-radius: 10px !important; }
    
    /* ── Chatbot ── */
    .chat-message-user {
        background: rgba(2, 136, 209, 0.2);
        border: 1px solid rgba(2, 136, 209, 0.3);
        border-radius: 14px 14px 2px 14px;
        padding: 12px 18px;
        margin: 6px 0;
        max-width: 80%;
        margin-left: auto;
        color: #e2e8f0;
        font-size: 0.92rem;
    }
    .chat-message-bot {
        background: rgba(17, 34, 64, 0.9);
        border: 1px solid rgba(0, 188, 212, 0.2);
        border-radius: 14px 14px 14px 2px;
        padding: 12px 18px;
        margin: 6px 0;
        max-width: 80%;
        color: #e2e8f0;
        font-size: 0.92rem;
    }
    
    /* ── History Cards ── */
    .history-card {
        background: linear-gradient(135deg, #0d1b2a, #112240);
        border-radius: 12px;
        padding: 16px 20px;
        margin: 8px 0;
        border: 1px solid rgba(0,188,212,0.15);
        transition: border-color 0.2s;
    }
    .history-card:hover { border-color: rgba(0,188,212,0.4); }
    
    /* ── Admin Table ── */
    .dataframe { 
        background: rgba(17, 34, 64, 0.8) !important; 
        border-radius: 10px !important;
    }
    
    /* ── Logo ── */
    .app-logo {
        font-family: 'Poppins', sans-serif;
        font-size: 1.6rem;
        font-weight: 700;
        background: linear-gradient(135deg, #00bcd4, #0288d1);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        padding: 10px 0;
    }
    .app-tagline {
        font-size: 0.75rem;
        color: #64748b !important;
        text-align: center;
        text-transform: uppercase;
        letter-spacing: 0.1em;
        margin-bottom: 20px;
    }
    
    /* Hide Streamlit branding */
    #MainMenu { visibility: hidden; }
    footer { visibility: hidden; }
    .stDeployButton { display: none; }
    </style>
    """, unsafe_allow_html=True)

# ─────────────────────────────────────────────────────
# SESSION STATE INITIALIZATION
# ─────────────────────────────────────────────────────
def init_session():
    defaults = {
        "logged_in": False,
        "user_data": {},
        "current_page": "predict",
        "last_predictions": [],
        "last_symptoms": [],
        "chat_history": [],
        "auth_mode": "login"
    }
    for key, val in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = val

# ─────────────────────────────────────────────────────
# HELPER FUNCTIONS
# ─────────────────────────────────────────────────────
def severity_badge(severity):
    cls = severity.lower().replace(" ", "")
    return f'<span class="pred-badge severity-{cls}">{severity}</span>'

def confidence_bar(confidence):
    color = "#4caf50" if confidence >= 70 else "#ff9800" if confidence >= 40 else "#f44336"
    return f"""
    <div class="conf-bar-bg">
        <div class="conf-bar-fill" style="width:{confidence}%; background: linear-gradient(90deg, #0288d1, {color});"></div>
    </div>
    """

def card(icon, value, label):
    return f"""
    <div class="metric-card">
        <div class="metric-icon">{icon}</div>
        <div class="metric-number">{value}</div>
        <div class="metric-label">{label}</div>
    </div>"""

# ─────────────────────────────────────────────────────
# AI MEDICAL CHATBOT RESPONSES
# ─────────────────────────────────────────────────────
def get_chatbot_response(user_msg: str, predictions: list) -> str:
    """Rule-based medical chatbot with disease-aware responses."""
    msg = user_msg.lower().strip()
    
    # Greeting
    if any(w in msg for w in ["hello", "hi", "hey", "hola", "namaste"]):
        return "👋 Hello! I'm MediBot, your AI health assistant. You can ask me about your symptoms, the predicted diseases, medicines, diet, or precautions. How can I help you today?"
    
    # What are you / who are you
    if any(w in msg for w in ["who are you", "what are you", "your name"]):
        return "🤖 I'm MediBot, the AI health assistant built into MediPredict. I can help explain your disease predictions, answer health questions, and give guidance on symptoms, medicines, and diet. Note: I'm not a replacement for a real doctor!"
    
    # Symptoms
    if any(w in msg for w in ["symptom", "symptoms", "signs", "feeling"]):
        if predictions:
            top = predictions[0]
            syms = ", ".join(top['data']['symptoms'][:6])
            return f"🩺 The common symptoms of **{top['disease']}** include: {syms}. You reported matching symptoms which is why it appeared in your results. If symptoms worsen, please consult a doctor."
        return "🩺 You haven't run a prediction yet! Please go to the 'Predict Disease' tab, select your symptoms, and run the prediction first."
    
    # Medicine / medication
    if any(w in msg for w in ["medicine", "medication", "drug", "tablet", "pill", "treatment", "cure"]):
        if predictions:
            top = predictions[0]
            meds = ", ".join(top['data']['medicines'][:4])
            return f"💊 For **{top['disease']}**, commonly used medicines include: {meds}.\n\n⚠️ **Important:** Always consult a licensed physician before taking any medication. Self-medication can be dangerous."
        return "💊 Please run a prediction first, and I'll tell you about the medicines for your predicted condition."
    
    # Diet / food
    if any(w in msg for w in ["diet", "food", "eat", "nutrition", "meal", "drink"]):
        if predictions:
            top = predictions[0]
            diet = "\n".join([f"• {d}" for d in top['data']['diet'][:5]])
            return f"🥗 Recommended diet for **{top['disease']}**:\n\n{diet}\n\nA balanced diet supports recovery and boosts immunity."
        return "🥗 I'd love to give diet advice! Please run a prediction first so I can tailor recommendations."
    
    # Precautions / prevention
    if any(w in msg for w in ["precaution", "prevent", "prevention", "protect", "safe", "avoid"]):
        if predictions:
            top = predictions[0]
            prec = "\n".join([f"• {p}" for p in top['data']['precautions'][:5]])
            return f"🛡️ Precautions for **{top['disease']}**:\n\n{prec}"
        return "🛡️ Run a prediction first and I'll give specific precaution advice!"
    
    # Causes
    if any(w in msg for w in ["cause", "reason", "why", "how did", "origin"]):
        if predictions:
            top = predictions[0]
            causes = "\n".join([f"• {c}" for c in top['data']['causes'][:4]])
            return f"🔍 Common causes of **{top['disease']}**:\n\n{causes}"
        return "🔍 Run a prediction first for specific cause information."
    
    # Severity / dangerous
    if any(w in msg for w in ["severe", "serious", "dangerous", "critical", "emergency", "serious"]):
        if predictions:
            top = predictions[0]
            sev = top['data']['severity']
            if sev == "Critical":
                return f"🚨 **{top['disease']}** is rated as **CRITICAL severity**. Please seek immediate medical attention! Don't delay treatment."
            elif sev == "High":
                return f"⚠️ **{top['disease']}** is rated as **HIGH severity**. You should consult a doctor soon, ideally within 24 hours."
            elif sev == "Moderate":
                return f"🟡 **{top['disease']}** is **MODERATE severity**. Monitor symptoms carefully and see a doctor if they worsen."
            else:
                return f"✅ **{top['disease']}** is generally **MILD severity**. Rest, fluids, and over-the-counter remedies often help, but see a doctor if unsure."
        return "Please run a prediction first to assess severity."
    
    # Contagious
    if any(w in msg for w in ["contagious", "spread", "infectious", "transmit"]):
        if predictions:
            top = predictions[0]
            if top['data']['contagious']:
                return f"⚠️ Yes, **{top['disease']}** IS contagious. Please take precautions: wear a mask, wash hands frequently, avoid close contact with others, and stay home if possible."
            else:
                return f"✅ **{top['disease']}** is generally NOT contagious. It's caused by internal factors, so you don't need to isolate, but do follow recommended precautions."
        return "Run a prediction first to check contagiousness."
    
    # Doctor
    if any(w in msg for w in ["doctor", "hospital", "clinic", "consult", "specialist", "visit"]):
        return "🏥 It's always wise to consult a qualified doctor. For critical or severe conditions, visit an emergency room immediately. For general concerns, a primary care physician or general practitioner (GP) is a great starting point. Online telemedicine services are also available."
    
    # Thank you
    if any(w in msg for w in ["thank", "thanks", "appreciate", "helpful"]):
        return "😊 You're most welcome! Remember, I'm here to help. Please do consult a real doctor for serious concerns. Stay healthy! 💚"
    
    # Confidence/accuracy
    if any(w in msg for w in ["accurate", "confidence", "sure", "certain", "correct", "right"]):
        if predictions:
            top = predictions[0]
            return f"📊 The AI confidence for **{top['disease']}** is **{top['confidence']}%**. This is based on symptom matching. Higher confidence means more of your symptoms match the disease profile. However, AI predictions are not medical diagnoses — please consult a doctor."
        return "📊 Run a prediction first to see confidence scores."
    
    # Default
    return (
        f"🤔 I'm not sure how to answer that specifically, but I'm here to help with:\n\n"
        f"• 🩺 **Symptoms** — ask about symptoms of your condition\n"
        f"• 💊 **Medicines** — get medication information\n"
        f"• 🥗 **Diet** — food recommendations\n"
        f"• 🛡️ **Precautions** — prevention tips\n"
        f"• ⚠️ **Severity** — how serious is your condition\n"
        f"• 🔍 **Causes** — what caused the disease\n\n"
        f"Try asking one of those! Or type **'hello'** to start over."
    )

# ─────────────────────────────────────────────────────
# PAGE: LOGIN / REGISTER
# ─────────────────────────────────────────────────────
def page_auth():
    col_l, col_c, col_r = st.columns([1, 2, 1])
    with col_c:
        st.markdown('<div class="auth-title">🏥 MediPredict AI</div>', unsafe_allow_html=True)
        st.markdown('<div class="app-tagline">AI-Powered Disease Prediction System</div>', unsafe_allow_html=True)
        
        tab_login, tab_register = st.tabs(["🔐 Login", "📝 Register"])
        
        # ── LOGIN ──
        with tab_login:
            st.markdown("### Welcome Back")
            username = st.text_input("Username", key="login_user", placeholder="Enter your username")
            password = st.text_input("Password", type="password", key="login_pass", placeholder="Enter your password")
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            col1, col2 = st.columns(2)
            with col1:
                if st.button("🔐 Login", use_container_width=True, key="btn_login"):
                    if username and password:
                        success, msg, user_data = login_user(username, password)
                        if success:
                            st.session_state.logged_in = True
                            st.session_state.user_data = user_data
                            st.session_state.current_page = "predict"
                            st.success(msg)
                            st.rerun()
                        else:
                            st.error(msg)
                    else:
                        st.warning("Please fill in all fields.")
            with col2:
                if st.button("🚀 Quick Demo", use_container_width=True, key="btn_demo"):
                    success, msg, user_data = login_user("admin", "admin123")
                    if success:
                        st.session_state.logged_in = True
                        st.session_state.user_data = user_data
                        st.session_state.current_page = "predict"
                        st.rerun()
            
            st.markdown("---")
            st.info("🔑 **Demo Credentials:** Username: `admin` | Password: `admin123`")
        
        # ── REGISTER ──
        with tab_register:
            st.markdown("### Create Account")
            
            col1, col2 = st.columns(2)
            with col1:
                reg_username = st.text_input("Username *", key="reg_user", placeholder="min. 3 characters")
                reg_fname = st.text_input("Full Name *", key="reg_name", placeholder="Your full name")
                reg_age = st.number_input("Age *", min_value=1, max_value=120, value=25, key="reg_age")
            with col2:
                reg_email = st.text_input("Email *", key="reg_email", placeholder="your@email.com")
                reg_password = st.text_input("Password *", type="password", key="reg_pass", placeholder="min. 6 characters")
                reg_gender = st.selectbox("Gender *", ["Male", "Female", "Other"], key="reg_gender")
            
            reg_confirm = st.text_input("Confirm Password *", type="password", key="reg_confirm", placeholder="Re-enter password")
            
            st.markdown("<br>", unsafe_allow_html=True)
            if st.button("📝 Create Account", use_container_width=True, key="btn_register"):
                if reg_password != reg_confirm:
                    st.error("Passwords do not match!")
                else:
                    success, msg = register_user(
                        reg_username, reg_password, reg_email,
                        reg_fname, reg_age, reg_gender
                    )
                    if success:
                        st.success(msg)
                        st.info("Please go to the Login tab to sign in.")
                    else:
                        st.error(msg)

# ─────────────────────────────────────────────────────
# PAGE: DISEASE PREDICTION
# ─────────────────────────────────────────────────────
def page_predict():
    user = st.session_state.user_data
    
    st.markdown('<div class="section-header">🔬 Disease Prediction Engine</div>', unsafe_allow_html=True)
    st.markdown(f"Hello **{user.get('full_name', 'User')}**! Select your symptoms below for an AI-powered prediction.")
    
    col_input, col_results = st.columns([1, 1], gap="large")
    
    with col_input:
        st.markdown("#### 🩺 Select Your Symptoms")
        st.caption("Select ALL symptoms you are currently experiencing:")

        # Quick symptom groups — placed BEFORE the multiselect widget
        st.markdown("#### ⚡ Quick Select Groups")
        col_q1, col_q2 = st.columns(2)
        with col_q1:
            if st.button("🤧 Cold/Flu Symptoms", use_container_width=True):
                st.session_state["quick_symptoms"] = ["fever", "cough", "sore throat", "runny nose", "fatigue"]
                st.rerun()
            if st.button("🩺 Stomach Issues", use_container_width=True):
                st.session_state["quick_symptoms"] = ["nausea", "vomiting", "diarrhea", "stomach cramps"]
                st.rerun()
        with col_q2:
            if st.button("💓 Cardiac Symptoms", use_container_width=True):
                st.session_state["quick_symptoms"] = ["chest pain", "shortness of breath", "dizziness", "fatigue"]
                st.rerun()
            if st.button("🧠 Neurological", use_container_width=True):
                st.session_state["quick_symptoms"] = ["severe headache", "dizziness", "blurred vision", "nausea"]
                st.rerun()

        if st.button("🗑️ Clear Selection", use_container_width=True):
            st.session_state["quick_symptoms"] = []
            st.session_state.last_predictions = []
            st.rerun()

        # Use quick_symptoms as default if set
        default_syms = st.session_state.get("quick_symptoms", [])

        selected_symptoms = st.multiselect(
            "Search and select symptoms:",
            options=ALL_SYMPTOMS,
            default=default_syms,
            help="Type to search. Select multiple symptoms for better accuracy.",
            key="symptom_select"
        )
        
        # Voice input note
        st.markdown("""
        <div class="info-section" style="margin-top: 10px;">
            <div class="info-title">🎤 Voice Input Tip</div>
            <div class="info-item">Use your browser's voice typing (press microphone in the search box) to speak symptoms aloud!</div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown(f"**{len(selected_symptoms)} symptom(s) selected**")
        
        # Show selected symptoms as tags
        if selected_symptoms:
            tags_html = "".join([
                f'<span style="display:inline-block;background:rgba(0,188,212,0.15);border:1px solid rgba(0,188,212,0.4);'
                f'border-radius:20px;padding:3px 12px;margin:3px;font-size:0.82rem;color:#00bcd4;">{s.title()}</span>'
                for s in selected_symptoms
            ])
            st.markdown(tags_html, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        predict_btn = st.button("🤖 PREDICT DISEASE", use_container_width=True, type="primary")
    
    with col_results:
        if predict_btn:
            if len(selected_symptoms) < 2:
                st.warning("⚠️ Please select at least 2 symptoms for accurate prediction.")
            else:
                with st.spinner("🧬 Analyzing symptoms with AI..."):
                    predictions = predict_disease(selected_symptoms)
                    st.session_state.last_predictions = predictions
                    st.session_state.last_symptoms = selected_symptoms
                    
                    # Save to history
                    if predictions:
                        save_prediction(
                            user.get("user_id", ""),
                            user.get("username", ""),
                            selected_symptoms,
                            predictions
                        )
        
        predictions = st.session_state.last_predictions
        
        if predictions:
            st.markdown("#### 📊 Prediction Results")

            severity_colors = {
                "Critical": "🟣", "High": "🔴", "Moderate": "🟠", "Mild": "🟢"
            }

            for i, pred in enumerate(predictions):
                severity = pred['data']['severity']
                conf = pred['confidence']
                sev_icon = severity_colors.get(severity, "🔵")
                matched = ", ".join([s.title() for s in pred['matching_symptoms'][:4]])

                with st.container(border=True):
                    col_a, col_b = st.columns([3, 1])
                    with col_a:
                        st.markdown(f"**#{i+1} {pred['disease']}**")
                        st.caption(f"Confidence: {conf:.1f}%")
                    with col_b:
                        st.markdown(f"{sev_icon} **{severity}**")
                    st.progress(int(conf), text=f"{conf:.1f}%")
                    st.caption(f"✅ Matched symptoms: {matched}")
            
            # Confidence Chart
            st.markdown("#### 📈 Confidence Comparison")
            fig = go.Figure(go.Bar(
                x=[p['disease'] for p in predictions],
                y=[p['confidence'] for p in predictions],
                marker=dict(
                    color=[p['confidence'] for p in predictions],
                    colorscale='Blues',
                    showscale=False,
                    line=dict(color='rgba(0,188,212,0.8)', width=1)
                ),
                text=[f"{p['confidence']:.1f}%" for p in predictions],
                textposition='outside',
                textfont=dict(color='#e2e8f0', size=11)
            ))
            fig.update_layout(
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(17,34,64,0.5)',
                font=dict(color='#e2e8f0', family='Inter'),
                xaxis=dict(gridcolor='rgba(255,255,255,0.05)'),
                yaxis=dict(gridcolor='rgba(255,255,255,0.05)', range=[0, 110]),
                margin=dict(l=10, r=10, t=10, b=10),
                height=250
            )
            st.plotly_chart(fig, use_container_width=True)
            
            # PDF Download
            top_pred = predictions[0]
            pdf_bytes = generate_pdf_report(user, selected_symptoms, predictions)
            st.download_button(
                label="📄 Download PDF Report",
                data=pdf_bytes,
                file_name=f"medipredict_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf",
                mime="application/pdf",
                use_container_width=True
            )
        
        elif st.session_state.last_symptoms and not predictions:
            st.error("❌ No matching diseases found for the selected symptoms. Please select more specific symptoms or consult a doctor.")
        
        elif not st.session_state.last_symptoms:
            st.markdown("""
            <div class="info-section" style="text-align:center; padding: 40px 20px;">
                <div style="font-size: 3rem; margin-bottom: 12px;">🧬</div>
                <div style="font-size: 1.1rem; color: #94a3b8; font-weight: 500;">
                    Select your symptoms and click<br><strong style="color:#00bcd4;">PREDICT DISEASE</strong>
                </div>
                <div style="font-size: 0.85rem; color: #64748b; margin-top: 10px;">
                    Our AI will analyze your symptoms and provide<br>possible diagnoses with confidence scores
                </div>
            </div>
            """, unsafe_allow_html=True)

# ─────────────────────────────────────────────────────
# PAGE: DISEASE DETAILS
# ─────────────────────────────────────────────────────
def page_details():
    st.markdown('<div class="section-header">📋 Disease Information Library</div>', unsafe_allow_html=True)
    
    predictions = st.session_state.last_predictions
    
    if not predictions:
        st.info("🔍 Please run a prediction first to see detailed disease information here.")
        
        # Still show all diseases in a browsable format
        st.markdown("#### 📚 Browse Disease Library")
        selected_disease = st.selectbox(
            "Select any disease to learn more:",
            options=list(DISEASE_DATA.keys())
        )
        if selected_disease:
            show_disease_details(selected_disease, DISEASE_DATA[selected_disease], confidence=None)
        return
    
    # Tab per disease
    disease_tabs = st.tabs([f"#{i+1} {p['disease'][:20]}..." if len(p['disease']) > 20 else f"#{i+1} {p['disease']}" 
                           for i, p in enumerate(predictions)])
    
    for tab, pred in zip(disease_tabs, predictions):
        with tab:
            show_disease_details(pred['disease'], pred['data'], pred['confidence'])

def show_disease_details(disease_name, data, confidence=None):
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown(f"## 🏥 {disease_name}")
        if confidence is not None:
            st.markdown(f"**AI Confidence Score: {confidence:.1f}%**")
        
        severity = data['severity']
        contagious = data['contagious']
        
        cols = st.columns(2)
        with cols[0]:
            sev_emoji = {"Critical": "🚨", "High": "⚠️", "Moderate": "🟡", "Mild": "✅"}.get(severity, "ℹ️")
            st.metric("Severity Level", f"{sev_emoji} {severity}")
        with cols[1]:
            st.metric("Contagious", "⚠️ Yes" if contagious else "✅ No")
        
        st.markdown("**📖 Description:**")
        st.info(data['description'])
    
    with col2:
        # Symptom radar/list
        st.markdown("**🩺 Key Symptoms:**")
        for sym in data['symptoms']:
            st.markdown(f"🔹 {sym.title()}")
    
    # Details in columns
    c1, c2 = st.columns(2)
    
    with c1:
        st.markdown("""<div class="info-section">
            <div class="info-title">🔍 Possible Causes</div>""" + 
            "".join([f'<div class="info-item">{c}</div>' for c in data['causes']]) + 
            "</div>", unsafe_allow_html=True)
        
        st.markdown("""<div class="info-section">
            <div class="info-title">💊 Medicines (Consult Doctor)</div>""" + 
            "".join([f'<div class="info-item">{m}</div>' for m in data['medicines']]) + 
            "</div>", unsafe_allow_html=True)
    
    with c2:
        st.markdown("""<div class="info-section">
            <div class="info-title">🛡️ Precautions</div>""" + 
            "".join([f'<div class="info-item">{p}</div>' for p in data['precautions']]) + 
            "</div>", unsafe_allow_html=True)
        
        st.markdown("""<div class="info-section">
            <div class="info-title">🥗 Diet Recommendations</div>""" + 
            "".join([f'<div class="info-item">{d}</div>' for d in data['diet']]) + 
            "</div>", unsafe_allow_html=True)
    
    st.warning("⚕️ **Medical Disclaimer:** This information is for educational purposes only. Always consult a qualified healthcare professional for diagnosis and treatment.")

# ─────────────────────────────────────────────────────
# PAGE: HISTORY
# ─────────────────────────────────────────────────────
def page_history():
    user = st.session_state.user_data
    st.markdown('<div class="section-header">📅 Prediction History</div>', unsafe_allow_html=True)
    
    history = get_user_history(user.get("username", ""))
    
    if not history:
        st.info("📭 No prediction history yet. Make your first prediction!")
        return
    
    # Summary stats
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(card("📊", len(history), "Total Predictions"), unsafe_allow_html=True)
    with col2:
        unique_diseases = len(set([r['top_prediction'] for r in history]))
        st.markdown(card("🏥", unique_diseases, "Unique Conditions"), unsafe_allow_html=True)
    with col3:
        if history:
            latest = datetime.fromisoformat(history[-1]['timestamp']).strftime("%b %d")
            st.markdown(card("🕐", latest, "Last Prediction"), unsafe_allow_html=True)
    
    st.markdown("---")
    
    # History chart
    if len(history) > 1:
        st.markdown("#### 📈 Prediction Timeline")
        dates = [datetime.fromisoformat(r['timestamp']).strftime("%m/%d %H:%M") for r in history[-10:]]
        diseases = [r['top_prediction'] for r in history[-10:]]
        
        fig = px.scatter(
            x=dates, y=diseases,
            color=diseases,
            size=[30]*len(dates)
        )
        fig.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(17,34,64,0.5)',
            font=dict(color='#e2e8f0'),
            showlegend=False,
            height=250,
            margin=dict(l=10,r=10,t=10,b=10),
            xaxis=dict(gridcolor='rgba(255,255,255,0.05)'),
            yaxis=dict(gridcolor='rgba(255,255,255,0.05)')
        )
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("#### 📋 All Records")
    
    # Search
    search_q = st.text_input("🔍 Search history", placeholder="Search by disease name or symptom...")
    
    display_history = history[::-1]  # Newest first
    if search_q:
        display_history = [
            r for r in display_history 
            if search_q.lower() in r['top_prediction'].lower() 
            or any(search_q.lower() in s for s in r.get('symptoms', []))
        ]
    
    for record in display_history:
        ts = datetime.fromisoformat(record['timestamp']).strftime("%B %d, %Y at %I:%M %p")
        syms = ", ".join([s.title() for s in record.get('symptoms', [])[:4]])
        if len(record.get('symptoms', [])) > 4:
            syms += f" +{len(record['symptoms'])-4} more"
        
        st.markdown(f"""
        <div class="history-card">
            <div style="display:flex; justify-content:space-between; align-items:center;">
                <div>
                    <strong style="color:#e2e8f0; font-size:1rem;">🏥 {record['top_prediction']}</strong>
                    <div style="font-size:0.82rem; color:#64748b; margin-top:2px;">🕐 {ts}</div>
                </div>
                <div style="font-size:0.82rem; color:#00bcd4;">{len(record.get('symptoms',[]))} symptoms</div>
            </div>
            <div style="font-size:0.82rem; color:#94a3b8; margin-top:8px;">🩺 {syms}</div>
        </div>
        """, unsafe_allow_html=True)
    
    if st.button("🗑️ Clear My History", type="secondary"):
        delete_user_history(user.get("username",""))
        st.success("History cleared!")
        st.rerun()

# ─────────────────────────────────────────────────────
# PAGE: AI CHATBOT
# ─────────────────────────────────────────────────────
def page_chatbot():
    st.markdown('<div class="section-header">🤖 AI Medical Chatbot</div>', unsafe_allow_html=True)
    st.caption("Ask MediBot about your symptoms, diseases, medicines, diet, and more!")
    
    # Chat display
    chat_container = st.container()
    with chat_container:
        if not st.session_state.chat_history:
            st.markdown("""
            <div class="chat-message-bot">
                👋 <strong>Hi! I'm MediBot.</strong> I'm your AI health assistant.<br><br>
                I can help with:<br>
                • 💊 Medicines for your condition<br>
                • 🥗 Diet recommendations<br>
                • 🛡️ Precautions and prevention<br>
                • 🔍 Disease causes<br>
                • ⚠️ Severity assessment<br><br>
                Run a prediction first, then ask me anything!
            </div>
            """, unsafe_allow_html=True)
        else:
            for msg in st.session_state.chat_history:
                if msg['role'] == 'user':
                    st.markdown(f'<div class="chat-message-user">👤 {msg["content"]}</div>', unsafe_allow_html=True)
                else:
                    st.markdown(f'<div class="chat-message-bot">🤖 {msg["content"]}</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Suggested questions
    st.markdown("**💡 Suggested questions:**")
    sugg_cols = st.columns(3)
    suggestions = [
        "What medicines should I take?",
        "What diet should I follow?",
        "Are my symptoms serious?",
        "How contagious is it?",
        "What precautions should I take?",
        "What caused this disease?"
    ]
    for i, sug in enumerate(suggestions):
        with sugg_cols[i % 3]:
            if st.button(sug, key=f"sug_{i}", use_container_width=True):
                response = get_chatbot_response(sug, st.session_state.last_predictions)
                st.session_state.chat_history.append({"role": "user", "content": sug})
                st.session_state.chat_history.append({"role": "bot", "content": response})
                st.rerun()
    
    # Text input
    col_input, col_btn = st.columns([4, 1])
    with col_input:
        user_input = st.text_input("Type your question here:", key="chat_input", 
                                    placeholder="E.g., What medicines should I take?",
                                    label_visibility="collapsed")
    with col_btn:
        send_btn = st.button("Send 📨", use_container_width=True)
    
    if send_btn and user_input:
        response = get_chatbot_response(user_input, st.session_state.last_predictions)
        st.session_state.chat_history.append({"role": "user", "content": user_input})
        st.session_state.chat_history.append({"role": "bot", "content": response})
        st.rerun()
    
    if st.button("🗑️ Clear Chat"):
        st.session_state.chat_history = []
        st.rerun()

# ─────────────────────────────────────────────────────
# PAGE: ANALYTICS / CHARTS
# ─────────────────────────────────────────────────────
def page_analytics():
    st.markdown('<div class="section-header">📊 Health Analytics Dashboard</div>', unsafe_allow_html=True)
    
    # Disease severity distribution
    severities = {}
    contagious_count = 0
    symptom_freq = {}
    
    for name, data in DISEASE_DATA.items():
        sev = data['severity']
        severities[sev] = severities.get(sev, 0) + 1
        if data['contagious']:
            contagious_count += 1
        for sym in data['symptoms']:
            symptom_freq[sym] = symptom_freq.get(sym, 0) + 1
    
    # Summary KPIs
    cols = st.columns(4)
    metrics = [
        ("🦠", len(DISEASE_DATA), "Diseases in Database"),
        ("🩺", len(ALL_SYMPTOMS), "Tracked Symptoms"),
        ("⚠️", contagious_count, "Contagious Diseases"),
        ("📋", len(get_all_history()), "Total Predictions Made"),
    ]
    for col, (icon, val, label) in zip(cols, metrics):
        with col:
            st.markdown(card(icon, val, label), unsafe_allow_html=True)
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Severity pie chart
        st.markdown("#### 🎯 Disease Severity Distribution")
        fig_pie = go.Figure(go.Pie(
            labels=list(severities.keys()),
            values=list(severities.values()),
            hole=0.5,
            marker=dict(colors=['#9c27b0', '#f44336', '#ff9800', '#4caf50']),
            textinfo='label+percent',
            textfont=dict(color='#e2e8f0', size=12)
        ))
        fig_pie.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#e2e8f0'),
            showlegend=True,
            legend=dict(font=dict(color='#e2e8f0')),
            height=300,
            margin=dict(l=10,r=10,t=10,b=10)
        )
        st.plotly_chart(fig_pie, use_container_width=True)
    
    with col2:
        # Top symptoms bar chart
        st.markdown("#### 🩺 Most Common Symptoms")
        top_symptoms = sorted(symptom_freq.items(), key=lambda x: x[1], reverse=True)[:10]
        sym_names = [s[0].title() for s in top_symptoms]
        sym_counts = [s[1] for s in top_symptoms]
        
        fig_bar = go.Figure(go.Bar(
            x=sym_counts,
            y=sym_names,
            orientation='h',
            marker=dict(
                color=sym_counts,
                colorscale='Blues',
                showscale=False
            ),
            text=sym_counts,
            textposition='outside',
            textfont=dict(color='#e2e8f0')
        ))
        fig_bar.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(17,34,64,0.5)',
            font=dict(color='#e2e8f0'),
            height=300,
            margin=dict(l=10,r=10,t=10,b=10),
            xaxis=dict(gridcolor='rgba(255,255,255,0.05)'),
            yaxis=dict(gridcolor='rgba(255,255,255,0.05)')
        )
        st.plotly_chart(fig_bar, use_container_width=True)
    
    # Disease symptom heatmap
    st.markdown("#### 🔥 Disease-Symptom Relationship Map")
    common_symptoms = [s[0] for s in sorted(symptom_freq.items(), key=lambda x: x[1], reverse=True)[:12]]
    diseases = list(DISEASE_DATA.keys())
    
    matrix = []
    for disease in diseases:
        row = []
        for sym in common_symptoms:
            row.append(1 if sym in DISEASE_DATA[disease]['symptoms'] else 0)
        matrix.append(row)
    
    fig_heat = go.Figure(go.Heatmap(
        z=matrix,
        x=[s.title() for s in common_symptoms],
        y=diseases,
        colorscale='Blues',
        showscale=False,
        xgap=2, ygap=2
    ))
    fig_heat.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#e2e8f0', size=10),
        height=450,
        margin=dict(l=10,r=10,t=10,b=10),
        xaxis=dict(side='bottom')
    )
    st.plotly_chart(fig_heat, use_container_width=True)
    
    # Personal history chart
    user = st.session_state.user_data
    history = get_user_history(user.get("username",""))
    
    if history:
        st.markdown("#### 📅 Your Personal Prediction History")
        disease_counts = {}
        for r in history:
            d = r['top_prediction']
            disease_counts[d] = disease_counts.get(d, 0) + 1
        
        fig_personal = px.bar(
            x=list(disease_counts.values()),
            y=list(disease_counts.keys()),
            orientation='h',
            color=list(disease_counts.values()),
            color_continuous_scale='Blues'
        )
        fig_personal.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(17,34,64,0.5)',
            font=dict(color='#e2e8f0'),
            showlegend=False,
            coloraxis_showscale=False,
            height=250,
            margin=dict(l=10,r=10,t=10,b=10),
            xaxis=dict(gridcolor='rgba(255,255,255,0.05)'),
            yaxis=dict(gridcolor='rgba(255,255,255,0.05)')
        )
        st.plotly_chart(fig_personal, use_container_width=True)

# ─────────────────────────────────────────────────────
# PAGE: PROFILE
# ─────────────────────────────────────────────────────
def page_profile():
    user = st.session_state.user_data
    st.markdown('<div class="section-header">👤 My Profile</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        # Profile card
        st.markdown(f"""
        <div class="metric-card" style="text-align:center; padding: 30px 20px;">
            <div style="font-size:4rem; margin-bottom:12px;">
                {"👨‍💼" if user.get('gender') == 'Male' else "👩‍💼" if user.get('gender') == 'Female' else "👤"}
            </div>
            <div style="font-size:1.2rem; font-weight:700; color:#e2e8f0;">{user.get('full_name', 'N/A')}</div>
            <div style="font-size:0.85rem; color:#64748b; margin-top:4px;">@{user.get('username', '')}</div>
            <div style="margin-top:12px;">
                <span class="pred-badge {'severity-critical' if user.get('role') == 'admin' else 'severity-mild'}">
                    {'👑 Admin' if user.get('role') == 'admin' else '👤 User'}
                </span>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Quick stats
        history = get_user_history(user.get("username",""))
        st.markdown(card("📊", len(history), "Predictions Made"), unsafe_allow_html=True)
        st.markdown(card("📅", user.get("created_at", "N/A")[:10] if user.get("created_at") else "N/A", "Member Since"), unsafe_allow_html=True)
    
    with col2:
        st.markdown("### ✏️ Edit Profile")
        
        with st.form("profile_form"):
            new_name = st.text_input("Full Name", value=user.get("full_name", ""))
            new_email = st.text_input("Email", value=user.get("email", ""))
            
            col_a, col_b = st.columns(2)
            with col_a:
                new_age = st.number_input("Age", min_value=1, max_value=120, value=user.get("age", 25))
            with col_b:
                new_gender = st.selectbox("Gender", ["Male", "Female", "Other"],
                    index=["Male", "Female", "Other"].index(user.get("gender", "Other")))
            
            st.markdown("**Change Password (leave blank to keep current)**")
            new_pass = st.text_input("New Password", type="password")
            confirm_pass = st.text_input("Confirm New Password", type="password")
            
            if st.form_submit_button("💾 Save Changes", use_container_width=True):
                if new_pass and new_pass != confirm_pass:
                    st.error("Passwords don't match!")
                else:
                    updates = {
                        "full_name": new_name,
                        "email": new_email,
                        "age": new_age,
                        "gender": new_gender
                    }
                    if new_pass:
                        updates["new_password"] = new_pass
                    
                    success, msg = update_user_profile(user.get("username",""), updates)
                    if success:
                        # Update session
                        st.session_state.user_data.update({
                            "full_name": new_name,
                            "email": new_email,
                            "age": new_age,
                            "gender": new_gender
                        })
                        st.success(msg)
                    else:
                        st.error(msg)

# ─────────────────────────────────────────────────────
# PAGE: ADMIN DASHBOARD
# ─────────────────────────────────────────────────────
def page_admin():
    user = st.session_state.user_data
    
    if user.get("role") != "admin":
        st.error("⛔ Access Denied. You need admin privileges.")
        return
    
    st.markdown('<div class="section-header">👑 Admin Dashboard</div>', unsafe_allow_html=True)
    
    all_users = get_all_users()
    all_history = get_all_history()
    
    # KPIs
    cols = st.columns(4)
    kpis = [
        ("👥", len(all_users), "Total Users"),
        ("📊", len(all_history), "Total Predictions"),
        ("🏥", len(DISEASE_DATA), "Diseases in DB"),
        ("🩺", len(ALL_SYMPTOMS), "Tracked Symptoms"),
    ]
    for col, (icon, val, label) in zip(cols, kpis):
        with col:
            st.markdown(card(icon, val, label), unsafe_allow_html=True)
    
    st.markdown("---")
    
    tab1, tab2, tab3 = st.tabs(["👥 User Management", "📋 All Predictions", "📈 System Analytics"])
    
    with tab1:
        st.markdown("#### All Registered Users")
        search_user = st.text_input("🔍 Search users", placeholder="Search by name or email")
        
        users_display = all_users
        if search_user:
            users_display = [
                u for u in all_users
                if search_user.lower() in u.get('full_name','').lower()
                or search_user.lower() in u.get('email','').lower()
                or search_user.lower() in u.get('username','').lower()
            ]
        
        if users_display:
            df_users = pd.DataFrame([{
                "Username": u.get('username',''),
                "Full Name": u.get('full_name',''),
                "Email": u.get('email',''),
                "Age": u.get('age',''),
                "Gender": u.get('gender',''),
                "Role": u.get('role',''),
                "Joined": u.get('created_at','')[:10] if u.get('created_at') else 'N/A',
                "Predictions": len([h for h in all_history if h.get('username') == u.get('username')])
            } for u in users_display])
            
            st.dataframe(df_users, use_container_width=True, height=350)
            
            # Export
            csv_data = df_users.to_csv(index=False)
            st.download_button("📥 Export Users CSV", csv_data, "users.csv", "text/csv")
        else:
            st.info("No users found.")
    
    with tab2:
        st.markdown("#### All Prediction Records")
        search_pred = st.text_input("🔍 Search predictions", placeholder="Search by username or disease")
        
        display_history = all_history[::-1]
        if search_pred:
            display_history = [
                r for r in display_history
                if search_pred.lower() in r.get('username','').lower()
                or search_pred.lower() in r.get('top_prediction','').lower()
            ]
        
        if display_history:
            df_hist = pd.DataFrame([{
                "Date": datetime.fromisoformat(r['timestamp']).strftime("%Y-%m-%d %H:%M"),
                "Username": r.get('username',''),
                "Top Prediction": r.get('top_prediction',''),
                "Symptoms Count": len(r.get('symptoms',[])),
                "Confidence": f"{r['predictions'][0]['confidence']}%" if r.get('predictions') else 'N/A',
                "Severity": r['predictions'][0]['severity'] if r.get('predictions') else 'N/A'
            } for r in display_history[:100]])
            
            st.dataframe(df_hist, use_container_width=True, height=350)
            csv_hist = df_hist.to_csv(index=False)
            st.download_button("📥 Export History CSV", csv_hist, "history.csv", "text/csv")
        else:
            st.info("No predictions found.")
    
    with tab3:
        st.markdown("#### System-wide Analytics")
        
        if all_history:
            # Disease prediction frequency
            disease_freq = {}
            for r in all_history:
                d = r.get('top_prediction','Unknown')
                disease_freq[d] = disease_freq.get(d, 0) + 1
            
            top_diseases = sorted(disease_freq.items(), key=lambda x: x[1], reverse=True)[:8]
            
            col1, col2 = st.columns(2)
            with col1:
                st.markdown("**Most Predicted Diseases**")
                fig_d = px.bar(
                    x=[d[1] for d in top_diseases],
                    y=[d[0] for d in top_diseases],
                    orientation='h',
                    color=[d[1] for d in top_diseases],
                    color_continuous_scale='Blues'
                )
                fig_d.update_layout(
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(17,34,64,0.5)',
                    font=dict(color='#e2e8f0'),
                    showlegend=False,
                    coloraxis_showscale=False,
                    height=300,
                    margin=dict(l=10,r=10,t=10,b=10)
                )
                st.plotly_chart(fig_d, use_container_width=True)
            
            with col2:
                st.markdown("**Severity Distribution of Predictions**")
                sev_freq = {}
                for r in all_history:
                    for p in r.get('predictions', []):
                        s = p.get('severity','Unknown')
                        sev_freq[s] = sev_freq.get(s, 0) + 1
                
                fig_s = go.Figure(go.Pie(
                    labels=list(sev_freq.keys()),
                    values=list(sev_freq.values()),
                    hole=0.4,
                    marker=dict(colors=['#9c27b0','#f44336','#ff9800','#4caf50'])
                ))
                fig_s.update_layout(
                    paper_bgcolor='rgba(0,0,0,0)',
                    font=dict(color='#e2e8f0'),
                    height=300,
                    margin=dict(l=10,r=10,t=10,b=10)
                )
                st.plotly_chart(fig_s, use_container_width=True)
            
            # Predictions over time
            st.markdown("**Predictions Over Time**")
            dates = [datetime.fromisoformat(r['timestamp']).strftime("%Y-%m-%d") for r in all_history]
            date_counts = {}
            for d in dates:
                date_counts[d] = date_counts.get(d, 0) + 1
            
            fig_time = go.Figure(go.Scatter(
                x=list(date_counts.keys()),
                y=list(date_counts.values()),
                mode='lines+markers',
                fill='tozeroy',
                line=dict(color='#00bcd4', width=2),
                marker=dict(color='#0288d1', size=8),
                fillcolor='rgba(0,188,212,0.1)'
            ))
            fig_time.update_layout(
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(17,34,64,0.5)',
                font=dict(color='#e2e8f0'),
                height=250,
                margin=dict(l=10,r=10,t=10,b=10),
                xaxis=dict(gridcolor='rgba(255,255,255,0.05)'),
                yaxis=dict(gridcolor='rgba(255,255,255,0.05)')
            )
            st.plotly_chart(fig_time, use_container_width=True)
        else:
            st.info("No analytics data yet. Make some predictions first!")

# ─────────────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────────────
def render_sidebar():
    with st.sidebar:
        st.markdown('<div class="app-logo">🏥 MediPredict</div>', unsafe_allow_html=True)
        st.markdown('<div class="app-tagline">AI Disease Prediction</div>', unsafe_allow_html=True)
        st.markdown("---")
        
        user = st.session_state.user_data
        
        # User info
        gender_icon = "👨‍⚕️" if user.get('gender') == 'Male' else "👩‍⚕️" if user.get('gender') == 'Female' else "🧑‍⚕️"
        st.markdown(f"""
        <div style="text-align:center; padding: 10px; background:rgba(0,188,212,0.08); border-radius:12px; margin-bottom:15px; border:1px solid rgba(0,188,212,0.15);">
            <div style="font-size:2rem;">{gender_icon}</div>
            <div style="font-weight:600; font-size:0.95rem; color:#e2e8f0;">{user.get('full_name','User')}</div>
            <div style="font-size:0.75rem; color:#64748b;">@{user.get('username','')}</div>
        </div>
        """, unsafe_allow_html=True)
        
        # Navigation
        pages = [
            ("🔬", "predict", "Predict Disease"),
            ("📋", "details", "Disease Details"),
            ("📅", "history", "My History"),
            ("📊", "analytics", "Analytics"),
            ("🤖", "chatbot", "AI Chatbot"),
            ("👤", "profile", "My Profile"),
        ]
        
        if user.get('role') == 'admin':
            pages.append(("👑", "admin", "Admin Panel"))
        
        for icon, page_id, label in pages:
            active = st.session_state.current_page == page_id
            if st.button(
                f"{icon}  {label}", 
                use_container_width=True, 
                key=f"nav_{page_id}",
                type="primary" if active else "secondary"
            ):
                st.session_state.current_page = page_id
                st.rerun()
        
        st.markdown("---")
        
        # Current prediction summary
        if st.session_state.last_predictions:
            top = st.session_state.last_predictions[0]
            st.markdown(f"""
            <div class="info-section">
                <div class="info-title">Last Prediction</div>
                <div style="font-weight:600; color:#e2e8f0; font-size:0.9rem;">{top['disease']}</div>
                <div style="color:#00bcd4; font-size:0.82rem;">Confidence: {top['confidence']}%</div>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        if st.button("🚪 Logout", use_container_width=True):
            for key in list(st.session_state.keys()):
                del st.session_state[key]
            st.rerun()
        
        st.markdown("""
        <div style="text-align:center; padding-top:15px;">
            <div style="font-size:0.7rem; color:#334155;">
                ⚕️ For informational use only<br>
                Always consult a real doctor
            </div>
        </div>
        """, unsafe_allow_html=True)

# ─────────────────────────────────────────────────────
# MAIN APPLICATION ENTRY POINT
# ─────────────────────────────────────────────────────
def main():
    load_css()
    init_session()
    ensure_data_files()
    
    if not st.session_state.logged_in:
        page_auth()
        return
    
    render_sidebar()
    
    page = st.session_state.current_page
    
    if page == "predict":
        page_predict()
    elif page == "details":
        page_details()
    elif page == "history":
        page_history()
    elif page == "analytics":
        page_analytics()
    elif page == "chatbot":
        page_chatbot()
    elif page == "profile":
        page_profile()
    elif page == "admin":
        page_admin()
    else:
        page_predict()

if __name__ == "__main__":
    main()