import streamlit as st
import pickle
import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

nltk.download('stopwords', quiet=True)

st.set_page_config(
    page_title="Job Detector",
    page_icon="🔍",
    layout="wide"
)
# Hide sidebar instantly
st.markdown("""
<style>
    [data-testid="stSidebar"] {display: none !important;}
    [data-testid="collapsedControl"] {display: none !important;}
    section[data-testid="stSidebarContent"] {display: none !important;}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<style>
    [data-testid="stSidebar"] {display: none;}
    [data-testid="collapsedControl"] {display: none;}
    [data-testid="stHeader"] {display: none;}
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .stApp { background: #1B2A4A !important; }
    .block-container { padding: 0 !important; margin: 0 !important; max-width: 100% !important; }

    .topbar { padding: 18px 48px; background: #1B2A4A; border-bottom: 0.5px solid rgba(255,255,255,0.08); display: flex; align-items: center; justify-content: space-between; }
    .topbar-logo { font-size: 28px; font-weight: 800; color: #fff; text-decoration: none !important; }
    .topbar-logo span { color: #5B9BD5; }
    .topbar-back { font-size: 13px; color: rgba(255,255,255,0.45); text-decoration: none !important; padding: 7px 16px; border-radius: 8px; border: 0.5px solid rgba(255,255,255,0.12); }

    .page-title { font-size: 26px; font-weight: 700; color: #fff; margin-bottom: 6px; }
    .page-sub { font-size: 13px; color: rgba(255,255,255,0.4); margin-bottom: 24px; }

    /* FIXED input styles */
    .stTextInput > div > div > input {
        background: #243557 !important;
        border: 0.5px solid rgba(255,255,255,0.2) !important;
        border-radius: 8px !important;
        color: #ffffff !important;
        font-size: 13px !important;
        caret-color: #ffffff !important;
    }
    .stTextInput > div > div > input::placeholder {
        color: rgba(255,255,255,0.3) !important;
    }
    .stTextInput > div > div > input:focus {
        border-color: #5B9BD5 !important;
        box-shadow: none !important;
    }
    .stTextArea > div > div > textarea {
        background: #243557 !important;
        border: 0.5px solid rgba(255,255,255,0.2) !important;
        border-radius: 8px !important;
        color: #ffffff !important;
        font-size: 13px !important;
        caret-color: #ffffff !important;
    }
    .stTextArea > div > div > textarea::placeholder {
        color: rgba(255,255,255,0.3) !important;
    }
    .stTextArea > div > div > textarea:focus {
        border-color: #5B9BD5 !important;
        box-shadow: none !important;
    }
    .stTextInput > label, .stTextArea > label {
        color: rgba(255,255,255,0.55) !important;
        font-size: 11px !important;
        font-weight: 600 !important;
        letter-spacing: 0.05em !important;
        text-transform: uppercase !important;
    }
    div.stButton > button {
        background: #5B9BD5 !important;
        color: white !important;
        border: none !important;
        padding: 12px !important;
        border-radius: 8px !important;
        font-size: 14px !important;
        font-weight: 600 !important;
        width: 100% !important;
    }

    .result-real { background: rgba(30,126,74,0.1); border: 0.5px solid rgba(74,222,128,0.25); border-radius: 12px; padding: 20px 24px; margin-top: 16px; }
    .result-fake { background: rgba(184,64,64,0.1); border: 0.5px solid rgba(248,113,113,0.25); border-radius: 12px; padding: 20px 24px; margin-top: 16px; }
    .result-title { font-size: 18px; font-weight: 700; margin-bottom: 4px; }
    .result-sub { font-size: 13px; color: rgba(255,255,255,0.45); margin-bottom: 12px; }
    .tips-box { background: rgba(255,255,255,0.03); border: 0.5px solid rgba(255,255,255,0.07); border-radius: 10px; padding: 16px 20px; margin-top: 14px; }
    .tips-title { font-size: 11px; font-weight: 600; color: rgba(255,255,255,0.45); margin-bottom: 10px; text-transform: uppercase; letter-spacing: 0.05em; }
    .tip-item { font-size: 12px; color: rgba(255,255,255,0.4); margin-bottom: 6px; line-height: 1.5; }
    div.stButton > button:nth-child(1) {
        background: #5B9BD5 !important;
    }
    div.stButton > button:last-child {
        background: rgba(255,255,255,0.07) !important;
        border: 0.5px solid rgba(255,255,255,0.15) !important;
        color: rgba(255,255,255,0.75) !important;
    }
</style>
""", unsafe_allow_html=True)

# TOP BAR
st.markdown("""
<div class="topbar">
    <a class="topbar-logo" href="/" target="_self"><span>Fake</span>JobDetector</a>
    <a class="topbar-back" href="/" target="_self">← Home</a>
</div>
""", unsafe_allow_html=True)

# CENTER LAYOUT
_, center, _ = st.columns([1, 3, 1])

with center:
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="page-title">🔍 Detector</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-sub">Enter job details — our ML model will analyze it instantly.</div>', unsafe_allow_html=True)

    title = st.text_input(
        "Job Title",
        placeholder="e.g. Senior Python Developer at TechCorp",
        key="title_input"
    )
    description = st.text_area(
        "Job Description",
        placeholder="Paste the job description here...",
        height=110,
        key="desc_input"
    )
    requirements = st.text_area(
        "Requirements",
        placeholder="Skills and qualifications required...",
        height=85,
        key="req_input"
    )

    col1, col2 = st.columns(2)
    with col1:
        analyze = st.button("🔍 Analyze This Job Posting", use_container_width=True)
    with col2:
        clear = st.button("🔄 Try Another", use_container_width=True)

    # Clear must be checked BEFORE analyze
    if clear:
        # Delete all widget keys
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.rerun()


    if analyze:
        if title or description or requirements:
            with st.spinner("Analyzing..."):
                model = pickle.load(open('model.pkl', 'rb'))
                tfidf = pickle.load(open('tfidf.pkl', 'rb'))
                stop_words = set(stopwords.words('english'))
                ps = PorterStemmer()
                combined = (title + ' ' + description + ' ' + requirements).lower()
                combined = re.sub(r'[^a-zA-Z\s]', '', combined)
                words = [ps.stem(w) for w in combined.split() if w not in stop_words]
                cleaned = ' '.join(words)
                vectorized = tfidf.transform([cleaned])
                prediction = model.predict(vectorized)[0]
                confidence = model.predict_proba(vectorized)[0]

            if prediction == 1:
                conf = round(confidence[1] * 100, 2)
                st.markdown(f"""
                <div class="result-fake">
                    <div class="result-title" style="color:#f87171;">❌ Fake Job Detected!</div>
                    <div class="result-sub">Model is <strong style="color:#f87171;">{conf}%</strong> confident this is fraudulent.</div>
                </div>""", unsafe_allow_html=True)
                st.progress(conf / 100)
                st.markdown("""
                <div class="tips-box">
                    <div class="tips-title">⚠️ Red Flags</div>
                    <div class="tip-item">🔴 Suspicious phrases like "earn fast", "no experience needed"</div>
                    <div class="tip-item">🔴 Missing or vague company profile</div>
                    <div class="tip-item">🔴 Unrealistically high salary promises</div>
                    <div class="tip-item">🔴 Urgent hiring with no clear requirements</div>
                </div>""", unsafe_allow_html=True)
            else:
                conf = round(confidence[0] * 100, 2)
                st.markdown(f"""
                <div class="result-real">
                    <div class="result-title" style="color:#4ade80;">✅ Real Job Posting!</div>
                    <div class="result-sub">Model is <strong style="color:#4ade80;">{conf}%</strong> confident this is legitimate.</div>
                </div>""", unsafe_allow_html=True)
                st.progress(conf / 100)
                st.markdown("""
                <div class="tips-box">
                    <div class="tips-title">✅ Good Signs</div>
                    <div class="tip-item">🟢 Professional description with clear responsibilities</div>
                    <div class="tip-item">🟢 Specific skills and qualifications mentioned</div>
                    <div class="tip-item">🟢 Realistic salary and expectations</div>
                    <div class="tip-item">🟢 No suspicious language or unrealistic promises</div>
                </div>""", unsafe_allow_html=True)
        else:
            st.warning("⚠️ Please enter at least a job title or description!")