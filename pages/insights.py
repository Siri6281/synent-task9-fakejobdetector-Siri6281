import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from wordcloud import WordCloud
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Insights",
    page_icon="📊",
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
    .stApp { background: #EEF0FA !important; }
    .block-container { padding: 0 !important; margin: 0 !important; max-width: 100% !important; }
    div[data-testid="stAppViewBlockContainer"] { padding: 0 !important; }
    div[data-testid="stVerticalBlock"] { gap: 0 !important; }
    div[data-testid="stMainBlockContainer"] { padding: 0 !important; }
    .topbar { padding: 18px 48px; background: #1B2A4A; border-bottom: 0.5px solid rgba(255,255,255,0.08); display: flex; align-items: center; justify-content: space-between; }
    .topbar-logo { font-size: 28px; font-weight: 800; color: #fff; text-decoration: none !important; }
    .topbar-logo span { color: #5B9BD5; }
    .topbar-back { font-size: 13px; color: rgba(255,255,255,0.45); text-decoration: none !important; padding: 7px 16px; border-radius: 8px; border: 0.5px solid rgba(255,255,255,0.12); }
    .page-title { font-size: 26px; font-weight: 700; color: #0A1628 !important; margin-bottom: 6px; }
    .page-sub { font-size: 13px; color: #3D5070 !important; margin-bottom: 28px; }
    .chart-title { font-size: 14px; font-weight: 600; color: #0A1628 !important; margin-bottom: 16px; }
    .stat-label { font-size: 11px; color: #3D5070 !important; }
    .chart-card { background: rgba(255,255,255,0.04); border: 0.5px solid rgba(255,255,255,0.1); border-radius: 14px; padding: 24px; margin-bottom: 20px; height: 100%; }
    .stat-row { display: flex; gap: 12px; margin-bottom: 20px; }
    .stat-card { flex: 1; background: rgba(255,255,255,0.04); border: 0.5px solid rgba(255,255,255,0.1); border-radius: 12px; padding: 18px; text-align: center; }
    .stat-num { font-size: 22px; font-weight: 700; margin-bottom: 4px; }
    .stat-label { font-size: 11px; color: rgba(255,255,255,0.4); }
</style>
""", unsafe_allow_html=True)

# TOP BAR
st.markdown("""
<div class="topbar">
    <a class="topbar-logo" href="/" target="_self"><span>Fake</span>JobDetector</a>
    <a class="topbar-back" href="/" target="_self">← Home</a>
</div>
""", unsafe_allow_html=True)

# LOAD DATA
@st.cache_data
def load_data():
    df = pd.read_csv('fake_job_postings.csv')
    df.fillna('', inplace=True)
    return df

df = load_data()

# Plotly base config — matches dark navy style
def plotly_layout(height=280):
    return dict(
        paper_bgcolor='#1B2A4A',
        plot_bgcolor='#1B2A4A',
        font=dict(color='white', size=11),
        margin=dict(l=30, r=20, t=10, b=30),
        height=height,
        showlegend=False
    )

# CENTER LAYOUT
_, center, _ = st.columns([0.5, 5, 0.5])

with center:
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="page-title">📊 Dataset Insights</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-sub">Exploratory data analysis of the fake job postings dataset.</div>', unsafe_allow_html=True)

    # STAT CARDS
    total = len(df)
    real = len(df[df['fraudulent'] == 0])
    fake = len(df[df['fraudulent'] == 1])
    fake_pct = round(fake / total * 100, 1)

    st.markdown(f"""
    <div class="stat-row">
        <div class="stat-card">
            <div class="stat-num" style="color:#5B9BD5;">{total:,}</div>
            <div class="stat-label">Total Jobs</div>
        </div>
        <div class="stat-card">
            <div class="stat-num" style="color:#4ade80;">{real:,}</div>
            <div class="stat-label">Real Jobs</div>
        </div>
        <div class="stat-card">
            <div class="stat-num" style="color:#f87171;">{fake:,}</div>
            <div class="stat-label">Fake Jobs</div>
        </div>
        <div class="stat-card">
            <div class="stat-num" style="color:#fbbf24;">{fake_pct}%</div>
            <div class="stat-label">Fraud Rate</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ROW 1
    col1, col2 = st.columns(2)

    with col1:
        st.markdown('<div class="chart-card"><div class="chart-title">Real vs Fake Distribution</div>', unsafe_allow_html=True)
        fig1 = go.Figure(go.Bar(
            x=['Real Jobs', 'Fake Jobs'],
            y=[real, fake],
            marker_color=['#4ade80', '#f87171'],
            text=[f'{real:,}', f'{fake:,}'],
            textposition='outside',
            textfont=dict(color='white', size=11),
            hovertemplate='<b>%{x}</b><br>Count: %{y:,}<extra></extra>',
            width=0.4
        ))
        fig1.update_layout(**plotly_layout(height=320))
        fig1.update_xaxes(showgrid=False, color='white', tickfont=dict(size=11))
        fig1.update_yaxes(showgrid=False, showticklabels=False)
        fig1.update_layout(yaxis_range=[0, max(real, fake) * 1.18])
        st.plotly_chart(fig1, use_container_width=True, config={'displayModeBar': False})
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="chart-card"><div class="chart-title">Fake Jobs — Word Cloud</div>', unsafe_allow_html=True)
        fake_text = ' '.join(df[df['fraudulent'] == 1]['description'].tolist())
        if fake_text.strip():
            wc = WordCloud(
                width=500, height=280,
                background_color='#1B2A4A',
                colormap='Reds',
                max_words=80
            ).generate(fake_text)
            fig2, ax2 = plt.subplots(figsize=(5, 4.1))
            ax2.imshow(wc, interpolation='bilinear')
            ax2.axis('off')
            fig2.patch.set_facecolor('#1B2A4A')
            plt.tight_layout()
            st.pyplot(fig2, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # ROW 2
    col3, col4 = st.columns(2)

    with col3:
        st.markdown('<div class="chart-card"><div class="chart-title">Real Jobs — Word Cloud</div>', unsafe_allow_html=True)
        real_text = ' '.join(df[df['fraudulent'] == 0]['description'].tolist()[:500])
        if real_text.strip():
            wc2 = WordCloud(
                width=500, height=280,
                background_color='#1B2A4A',
                colormap='Blues',
                max_words=80
            ).generate(real_text)
            fig3, ax3 = plt.subplots(figsize=(5, 3.2))
            ax3.imshow(wc2, interpolation='bilinear')
            ax3.axis('off')
            fig3.patch.set_facecolor('#1B2A4A')
            plt.tight_layout()
            st.pyplot(fig3, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col4:
        st.markdown('<div class="chart-card"><div class="chart-title">Description Length — Real vs Fake</div>', unsafe_allow_html=True)
        df['text_length'] = df['description'].apply(len)
        fig4 = go.Figure()
        fig4.add_trace(go.Histogram(
            x=df[df['fraudulent'] == 0]['text_length'],
            name='Real',
            marker_color='#4ade80',
            opacity=0.75,
            nbinsx=40,
            hovertemplate='Length: %{x}<br>Count: %{y}<extra>Real</extra>'
        ))
        fig4.add_trace(go.Histogram(
            x=df[df['fraudulent'] == 1]['text_length'],
            name='Fake',
            marker_color='#f87171',
            opacity=0.75,
            nbinsx=40,
            hovertemplate='Length: %{x}<br>Count: %{y}<extra>Fake</extra>'
        ))
        fig4.update_layout(**plotly_layout())
        fig4.update_layout(
            barmode='overlay',
            showlegend=True,
            legend=dict(
                font=dict(color='white', size=10),
                bgcolor='rgba(0,0,0,0)'
            )
        )
        fig4.update_xaxes(showgrid=False, color='white', tickfont=dict(size=9))
        fig4.update_yaxes(showgrid=False, color='white', tickfont=dict(size=9))
        st.plotly_chart(fig4, use_container_width=True, config={'displayModeBar': False})
        st.markdown('</div>', unsafe_allow_html=True)

    # ROW 3 — Model Performance
    st.markdown('<div class="chart-card"><div class="chart-title">📈 Model Performance</div>', unsafe_allow_html=True)
    col5, col6, col7, col8 = st.columns(4)
    metrics = [
        ("Accuracy", "97.23%", "#4ade80"),
        ("Precision", "99%", "#5B9BD5"),
        ("Recall", "46%", "#fbbf24"),
        ("F1 Score", "63%", "#a78bfa"),
    ]
    for col, (label, value, color) in zip([col5, col6, col7, col8], metrics):
        with col:
            st.markdown(f"""
            <div style="background:rgba(255,255,255,0.04); border:0.5px solid rgba(255,255,255,0.1);
            border-radius:10px; padding:16px; text-align:center;">
                <div style="font-size:22px; font-weight:700; color:{color};">{value}</div>
                <div style="font-size:11px; color:rgba(255,255,255,0.4); margin-top:4px;">{label}</div>
            </div>
            """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)