import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="How It Works",
    page_icon="⚙️",
    layout="wide"
)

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
    div[data-testid="stAppViewBlockContainer"] { padding: 0 !important; }
    div[data-testid="stMainBlockContainer"] { padding: 0 !important; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<style>
    .topbar { padding: 18px 48px; background: #1B2A4A; border-bottom: 0.5px solid rgba(255,255,255,0.08); display: flex; align-items: center; justify-content: space-between; }
    .topbar-logo { font-size: 28px; font-weight: 800; color: #fff; text-decoration: none !important; }
    .topbar-logo span { color: #5B9BD5; }
    .topbar-back { font-size: 13px; color: rgba(255,255,255,0.45); text-decoration: none !important; padding: 7px 16px; border-radius: 8px; border: 0.5px solid rgba(255,255,255,0.12); }
</style>
<div class="topbar">
    <a class="topbar-logo" href="/" target="_self"><span>Fake</span>JobDetector</a>
    <a class="topbar-back" href="/" target="_self">← Home</a>
</div>
""", unsafe_allow_html=True)

components.html("""
<!DOCTYPE html>
<html>
<head>
<style>
    * { box-sizing: border-box; margin: 0; padding: 0; font-family: sans-serif; }
    body { background: #1B2A4A; color: white; }
    .page-wrapper { padding: 48px; max-width: 900px; margin: 0 auto; }
    .page-title { font-size: 26px; font-weight: 700; color: #fff; margin-bottom: 6px; }
    .page-sub { font-size: 13px; color: rgba(255,255,255,0.4); margin-bottom: 40px; }
    .step-card { background: rgba(255,255,255,0.04); border: 0.5px solid rgba(91,155,213,0.25); border-radius: 14px; padding: 28px 32px; margin-bottom: 16px; display: flex; align-items: flex-start; gap: 24px; box-shadow: 0 0 18px rgba(91,155,213,0.12), 0 2px 8px rgba(0,0,0,0.2); }
    .step-number { background: #5B9BD5; color: #fff; font-size: 16px; font-weight: 700; width: 40px; height: 40px; border-radius: 50%; display: flex; align-items: center; justify-content: center; flex-shrink: 0; margin-top: 2px; }
    .step-content { flex: 1; }
    .step-title { font-size: 16px; font-weight: 600; color: #fff; margin-bottom: 8px; }
    .step-desc { font-size: 13px; color: rgba(255,255,255,0.5); line-height: 1.7; margin-bottom: 12px; }
    .step-tag { display: inline-block; background: rgba(91,155,213,0.15); color: #5B9BD5; border: 0.5px solid rgba(91,155,213,0.3); font-size: 11px; padding: 3px 10px; border-radius: 20px; margin-right: 6px; margin-bottom: 4px; }
    .step-tag-green { background: rgba(74,222,128,0.1) !important; color: #4ade80 !important; border-color: rgba(74,222,128,0.3) !important; }
    .step-tag-purple { background: rgba(167,139,250,0.1) !important; color: #a78bfa !important; border-color: rgba(167,139,250,0.3) !important; }
    .step-tag-yellow { background: rgba(251,191,36,0.1) !important; color: #fbbf24 !important; border-color: rgba(251,191,36,0.3) !important; }
    .connector { width: 2px; height: 20px; background: rgba(91,155,213,0.3); margin-left: 67px; margin-bottom: 0; }
    .result-preview { display: flex; gap: 14px; margin-top: 14px; }
    .result-real { background: rgba(30,126,74,0.1); border: 0.5px solid rgba(74,222,128,0.25); border-radius: 10px; padding: 14px 18px; flex: 1; }
    .result-fake { background: rgba(184,64,64,0.1); border: 0.5px solid rgba(248,113,113,0.25); border-radius: 10px; padding: 14px 18px; flex: 1; }
    .result-label { font-size: 13px; font-weight: 600; margin-bottom: 4px; }
    .result-desc { font-size: 12px; color: rgba(255,255,255,0.4); }
    .algo-card { background: rgba(255,255,255,0.04); border: 0.5px solid rgba(91,155,213,0.25); border-radius: 14px; padding: 28px 32px; margin-top: 32px; box-shadow: 0 0 18px rgba(91,155,213,0.12), 0 2px 8px rgba(0,0,0,0.2); }
    .algo-row { display: flex; gap: 12px; }
    .algo-item { flex: 1; background: rgba(255,255,255,0.04); border-radius: 10px; padding: 16px; border: 0.5px solid rgba(255,255,255,0.08); text-align: center; }
    .algo-icon { font-size: 22px; margin-bottom: 8px; }
    .algo-name { font-size: 13px; font-weight: 600; color: #fff; margin-bottom: 4px; }
    .algo-desc { font-size: 11px; color: rgba(255,255,255,0.4); line-height: 1.5; }
</style>
</head>
<body>
<div class="page-wrapper">
<div class="page-title">How It Works</div>
<div class="page-sub">A step-by-step breakdown of how our ML model detects fake job postings.</div>

<div class="step-card">
<div class="step-number">1</div>
<div class="step-content">
<div class="step-title">Enter Job Details</div>
<div class="step-desc">You paste the job title, description, and requirements into the detector form. The more details you provide, the more accurate the prediction will be.</div>
<span class="step-tag">Job Title</span>
<span class="step-tag">Description</span>
<span class="step-tag">Requirements</span>
</div>
</div>

<div class="connector"></div>

<div class="step-card">
<div class="step-number">2</div>
<div class="step-content">
<div class="step-title">Text Preprocessing</div>
<div class="step-desc">The raw text goes through a cleaning pipeline. Punctuation and numbers are removed, text is lowercased, common stopwords are filtered out, and words are stemmed to their root form using NLTK PorterStemmer.</div>
<span class="step-tag step-tag-green">Lowercasing</span>
<span class="step-tag step-tag-green">Stopword Removal</span>
<span class="step-tag step-tag-green">Stemming</span>
<span class="step-tag step-tag-green">Noise Removal</span>
</div>
</div>

<div class="connector"></div>

<div class="step-card">
<div class="step-number">3</div>
<div class="step-content">
<div class="step-title">TF-IDF Vectorization</div>
<div class="step-desc">Machine learning models only work with numbers. TF-IDF converts each word into a numerical score based on how important it is in the document vs the entire dataset. We extract the top 5,000 most important features.</div>
<span class="step-tag step-tag-purple">TF-IDF</span>
<span class="step-tag step-tag-purple">5,000 Features</span>
<span class="step-tag step-tag-purple">Numerical Vectors</span>
</div>
</div>

<div class="connector"></div>

<div class="step-card">
<div class="step-number">4</div>
<div class="step-content">
<div class="step-title">Logistic Regression Prediction</div>
<div class="step-desc">The numerical vector is fed into our trained Logistic Regression model. It was trained on 14,304 labeled job postings and learned patterns that distinguish real jobs from fake ones. It outputs a prediction with a confidence percentage.</div>
<span class="step-tag step-tag-yellow">Logistic Regression</span>
<span class="step-tag step-tag-yellow">97.23% Accuracy</span>
<span class="step-tag step-tag-yellow">Confidence Score</span>
<div class="result-preview">
<div class="result-real">
<div class="result-label" style="color:#4ade80;">✅ Real Job</div>
<div class="result-desc">Professional language, clear requirements, legitimate company info</div>
</div>
<div class="result-fake">
<div class="result-label" style="color:#f87171;">❌ Fake Job</div>
<div class="result-desc">Suspicious phrases, vague description, unrealistic promises</div>
</div>
</div>
</div>
</div>

<div class="algo-card">
<div class="algo-title">Why Logistic Regression?</div>
<div class="algo-row">
<div class="algo-item">
<div class="algo-icon">⚡</div>
<div class="algo-name">Fast</div>
<div class="algo-desc">Predicts results instantly with minimal computation</div>
</div>
<div class="algo-item">
<div class="algo-icon">🎯</div>
<div class="algo-name">Accurate</div>
<div class="algo-desc">97.23% accuracy on test data of 3,576 jobs</div>
</div>
<div class="algo-item">
<div class="algo-icon">📝</div>
<div class="algo-name">Text Friendly</div>
<div class="algo-desc">Works excellently with TF-IDF text features</div>
</div>
<div class="algo-item">
<div class="algo-icon">📊</div>
<div class="algo-name">Probability</div>
<div class="algo-desc">Gives confidence % not just binary prediction</div>
</div>
</div>
</div>
</div>
</body>
</html>
""", height=1000, scrolling=True)