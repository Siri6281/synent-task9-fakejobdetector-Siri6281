import streamlit as st

st.set_page_config(
    page_title="Fake Job Detector",
    page_icon="🔍",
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
    .topbar { padding: 18px 48px; background: #1B2A4A; border-bottom: 0.5px solid rgba(255,255,255,0.08); }
    .topbar-logo { font-size: 28px; font-weight: 800; color: #fff; }
    .topbar-logo span { color: #5B9BD5; }
    .main-content { display: flex; align-items: center; padding: 40px 48px; gap: 60px; min-height: calc(100vh - 80px); }
    .hero-left { flex: 1; }
    .hero-tag { display: inline-block; background: rgba(91,155,213,0.15); color: #5B9BD5; border: 0.5px solid rgba(91,155,213,0.4); font-size: 12px; padding: 5px 16px; border-radius: 20px; margin-bottom: 22px; letter-spacing: 0.05em; }
    .hero-title { font-size: 46px; font-weight: 700; color: #fff; line-height: 1.2; margin-bottom: 18px; }
    .hero-title span { color: #5B9BD5; }
    .hero-sub { font-size: 15px; color: rgba(255,255,255,0.45); line-height: 1.75; margin-bottom: 36px; max-width: 420px; }
    .btn-row { display: flex; gap: 10px; flex-wrap: wrap; }
    .btn-nav { background: rgba(255,255,255,0.07); color: rgba(255,255,255,0.75) !important; font-size: 13px; font-weight: 500; padding: 11px 22px; border-radius: 8px; text-decoration: none !important; border: 0.5px solid rgba(255,255,255,0.15); }
    .btn-nav:hover { background: rgba(91,155,213,0.15); color: #5B9BD5 !important; border-color: #5B9BD5; }
    .hero-right { flex: 1.1; display: flex; justify-content: flex-end; }
    .visual-card { background: rgba(255,255,255,0.04); border: 0.5px solid rgba(255,255,255,0.1); border-radius: 18px; padding: 28px; width: 100%; max-width: 520px; }
    .visual-title { font-size: 11px; color: rgba(255,255,255,0.35); margin-bottom: 18px; letter-spacing: 0.08em; text-transform: uppercase; }
    .job-card { background: rgba(255,255,255,0.05); border-radius: 10px; padding: 14px 18px; margin-bottom: 10px; border: 0.5px solid rgba(255,255,255,0.07); display: flex; align-items: center; justify-content: space-between; gap: 12px; }
    .job-info { flex: 1; min-width: 0; }
    .job-title-text { font-size: 13px; font-weight: 500; color: #fff; margin-bottom: 4px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
    .job-company { font-size: 11px; color: rgba(255,255,255,0.35); }
    .badge-real { background: rgba(30,126,74,0.2); color: #4ade80; border: 0.5px solid rgba(74,222,128,0.3); font-size: 11px; padding: 4px 12px; border-radius: 20px; white-space: nowrap; flex-shrink: 0; }
    .badge-fake { background: rgba(184,64,64,0.2); color: #f87171; border: 0.5px solid rgba(248,113,113,0.3); font-size: 11px; padding: 4px 12px; border-radius: 20px; white-space: nowrap; flex-shrink: 0; }
    .badge-analyzing { background: rgba(91,155,213,0.15); color: #5B9BD5; border: 0.5px solid rgba(91,155,213,0.3); font-size: 11px; padding: 4px 12px; border-radius: 20px; white-space: nowrap; flex-shrink: 0; }
    .stats-row { display: flex; gap: 10px; margin-top: 16px; }
    .stat-box { flex: 1; background: rgba(255,255,255,0.04); border-radius: 8px; padding: 12px 8px; text-align: center; border: 0.5px solid rgba(255,255,255,0.06); }
    .stat-num { font-size: 18px; font-weight: 600; margin-bottom: 3px; }
    .stat-label { font-size: 10px; color: rgba(255,255,255,0.35); }
</style>

<div class="topbar">
    <span class="topbar-logo"><span>Fake</span>JobDetector</span>
</div>

<div class="main-content">
    <div class="hero-left">
        <div class="hero-tag">🤖 ML + NLP Powered</div>
        <div class="hero-title">Detect <span>Fake Job Postings</span><br>Before They Deceive You</div>
        <div class="hero-sub">An intelligent system that analyzes job postings and identifies fraudulent listings using machine learning and natural language processing.</div>
        <div class="btn-row">
            <a class="btn-nav" href="/howitworks" target="_self">⚙️ How It Works</a>
            <a class="btn-nav" href="/detector" target="_self">🔍 Try Detector</a>
            <a class="btn-nav" href="/insights" target="_self">📊 Insights</a>
            <a class="btn-nav" href="/about" target="_self">ℹ️ About</a>
        </div>
    </div>
    <div class="hero-right">
        <div class="visual-card">
            <div class="visual-title">🔍 Live Analysis Preview</div>
            <div class="job-card">
                <div class="job-info">
                    <div class="job-title-text">Senior Python Developer</div>
                    <div class="job-company">TechCorp Inc. · Full Time</div>
                </div>
                <span class="badge-real">✅ Real</span>
            </div>
            <div class="job-card">
                <div class="job-info">
                    <div class="job-title-text">Earn $500/day - Work From Home!</div>
                    <div class="job-company">Unknown · No Experience Needed</div>
                </div>
                <span class="badge-fake">❌ Fake</span>
            </div>
            <div class="job-card">
                <div class="job-info">
                    <div class="job-title-text">Data Science Intern</div>
                    <div class="job-company">Analytics Hub · Remote</div>
                </div>
                <span class="badge-real">✅ Real</span>
            </div>
            <div class="job-card">
                <div class="job-info">
                    <div class="job-title-text">Part Time Cash - Apply Now!!</div>
                    <div class="job-company">Urgent Hiring · Weekly Pay</div>
                </div>
                <span class="badge-fake">❌ Fake</span>
            </div>
            <div class="job-card" style="margin-bottom:0;">
                <div class="job-info">
                    <div class="job-title-text">Frontend React Developer</div>
                    <div class="job-company">StartupXYZ · Hybrid</div>
                </div>
                <span class="badge-analyzing">🔄 Analyzing...</span>
            </div>
            <div class="stats-row">
                <div class="stat-box">
                    <div class="stat-num" style="color:#4ade80;">97.23%</div>
                    <div class="stat-label">Accuracy</div>
                </div>
                <div class="stat-box">
                    <div class="stat-num" style="color:#f87171;">866</div>
                    <div class="stat-label">Fakes Found</div>
                </div>
                <div class="stat-box">
                    <div class="stat-num" style="color:#5B9BD5;">17K+</div>
                    <div class="stat-label">Jobs Scanned</div>
                </div>
            </div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)