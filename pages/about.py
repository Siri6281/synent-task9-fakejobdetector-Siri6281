import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="About",
    page_icon="ℹ️",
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
.page-sub { font-size: 13px; color: rgba(255,255,255,0.4); margin-bottom: 36px; }

.card { background: rgba(255,255,255,0.04); border: 0.5px solid rgba(91,155,213,0.25); border-radius: 14px; padding: 28px 32px; margin-bottom: 18px; box-shadow: 0 0 18px rgba(91,155,213,0.1), 0 2px 8px rgba(0,0,0,0.2); }
.card-title { font-size: 14px; font-weight: 600; color: rgba(255,255,255,0.5); text-transform: uppercase; letter-spacing: 0.06em; margin-bottom: 18px; }

.info-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }
.info-item { background: rgba(255,255,255,0.04); border-radius: 10px; padding: 14px 18px; border: 0.5px solid rgba(255,255,255,0.07); }
.info-label { font-size: 11px; color: rgba(255,255,255,0.4); text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 5px; }
.info-value { font-size: 14px; font-weight: 500; color: #fff; }

.metric-row { display: flex; gap: 14px; }
.metric-box { flex: 1; background: rgba(255,255,255,0.04); border-radius: 10px; padding: 18px; text-align: center; border: 0.5px solid rgba(255,255,255,0.07); }
.metric-num { font-size: 24px; font-weight: 700; margin-bottom: 4px; }
.metric-label { font-size: 11px; color: rgba(255,255,255,0.4); text-transform: uppercase; letter-spacing: 0.04em; }

.tech-row { display: flex; flex-wrap: wrap; gap: 8px; }
.tech-pill { background: rgba(91,155,213,0.12); color: #5B9BD5; border: 0.5px solid rgba(91,155,213,0.3); font-size: 12px; padding: 5px 14px; border-radius: 20px; }

.dataset-row { display: flex; gap: 14px; margin-top: 4px; }
.dataset-item { flex: 1; background: rgba(255,255,255,0.04); border-radius: 10px; padding: 14px 18px; border: 0.5px solid rgba(255,255,255,0.07); text-align: center; }
.dataset-num { font-size: 18px; font-weight: 700; margin-bottom: 4px; }
.dataset-label { font-size: 11px; color: rgba(255,255,255,0.4); }

.github-btn { display: inline-block; background: #5B9BD5; color: #fff; font-size: 13px; font-weight: 600; padding: 11px 24px; border-radius: 8px; text-decoration: none; margin-top: 16px; }
.footer { text-align: center; padding: 24px 0 8px; font-size: 12px; color: rgba(255,255,255,0.3); border-top: 0.5px solid rgba(255,255,255,0.08); margin-top: 32px; }
</style>
</head>
<body>
<div class="page-wrapper">

<div class="page-title">About This Project</div>
<div class="page-sub">Details about the Fake Job Detector — built for Synent Technologies Internship Task 9.</div>

<div class="card">
<div class="card-title">Project Info</div>
<div class="info-grid">
<div class="info-item">
<div class="info-label">Project Name</div>
<div class="info-value">Fake Job Posting Detector</div>
</div>
<div class="info-item">
<div class="info-label">Task Type</div>
<div class="info-value">End-to-End Data Science Project</div>
</div>
<div class="info-item">
<div class="info-label">Deployment</div>
<div class="info-value">Streamlit Web Application</div>
</div>
<div class="info-item">
<div class="info-label">Algorithm</div>
<div class="info-value">Logistic Regression</div>
</div>
<div class="info-item">
<div class="info-label">NLP Technique</div>
<div class="info-value">TF-IDF Vectorization</div>
</div>
</div>
</div>

<div class="card">
<div class="card-title">Model Performance</div>
<div class="metric-row">
<div class="metric-box">
<div class="metric-num" style="color:#4ade80;">97.23%</div>
<div class="metric-label">Accuracy</div>
</div>
<div class="metric-box">
<div class="metric-num" style="color:#5B9BD5;">99%</div>
<div class="metric-label">Precision</div>
</div>
<div class="metric-box">
<div class="metric-num" style="color:#fbbf24;">46%</div>
<div class="metric-label">Recall</div>
</div>
<div class="metric-box">
<div class="metric-num" style="color:#a78bfa;">63%</div>
<div class="metric-label">F1 Score</div>
</div>
</div>
</div>

<div class="card">
<div class="card-title">Dataset Details</div>
<div class="dataset-row">
<div class="dataset-item">
<div class="dataset-num" style="color:#5B9BD5;">17,880</div>
<div class="dataset-label">Total Jobs</div>
</div>
<div class="dataset-item">
<div class="dataset-num" style="color:#4ade80;">17,014</div>
<div class="dataset-label">Real Jobs</div>
</div>
<div class="dataset-item">
<div class="dataset-num" style="color:#f87171;">866</div>
<div class="dataset-label">Fake Jobs</div>
</div>
<div class="dataset-item">
<div class="dataset-num" style="color:#fbbf24;">80/20</div>
<div class="dataset-label">Train/Test Split</div>
</div>
<div class="dataset-item">
<div class="dataset-num" style="color:#a78bfa;">5,000</div>
<div class="dataset-label">TF-IDF Features</div>
</div>
</div>
<div style="margin-top:14px; font-size:12px; color:rgba(255,255,255,0.35);">
Source: Kaggle — Real or Fake Job Posting Prediction by shivamb
</div>
</div>

<div class="card">
<div class="card-title">Tech Stack</div>
<div class="tech-row">
<span class="tech-pill">Python 3.13</span>
<span class="tech-pill">Pandas</span>
<span class="tech-pill">NumPy</span>
<span class="tech-pill">Scikit-learn</span>
<span class="tech-pill">NLTK</span>
<span class="tech-pill">TF-IDF</span>
<span class="tech-pill">Logistic Regression</span>
<span class="tech-pill">Streamlit</span>
<span class="tech-pill">Plotly</span>
<span class="tech-pill">Matplotlib</span>
<span class="tech-pill">WordCloud</span>
<span class="tech-pill">Pickle</span>
</div>
</div>

<div class="card">
<div class="card-title">Workflow</div>
<div class="info-grid">
<div class="info-item">
<div class="info-label">Step 1</div>
<div class="info-value">Data Collection from Kaggle</div>
</div>
<div class="info-item">
<div class="info-label">Step 2</div>
<div class="info-value">Data Cleaning and Preprocessing</div>
</div>
<div class="info-item">
<div class="info-label">Step 3</div>
<div class="info-value">Exploratory Data Analysis</div>
</div>
<div class="info-item">
<div class="info-label">Step 4</div>
<div class="info-value">TF-IDF Feature Extraction</div>
</div>
<div class="info-item">
<div class="info-label">Step 5</div>
<div class="info-value">Model Training and Evaluation</div>
</div>
<div class="info-item">
<div class="info-label">Step 6</div>
<div class="info-value">Streamlit Deployment</div>
</div>
</div>
</div>

<div class="footer">
Built for Synent Technologies Internship — Task 9 &nbsp;|&nbsp; Fake Job Posting Detector &nbsp;|&nbsp; Powered by ML + NLP
</div>
</div>
</body>
</html>
""", height=1200, scrolling=True)