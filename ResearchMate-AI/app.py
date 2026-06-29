"""
app.py — ResearchMate AI
Main Streamlit application entry point.
"""

import os
import streamlit as st
from dotenv import load_dotenv
import google.generativeai as genai
from styles import load_css
load_css()
from modules.pdf_reader import extract_text, extract_metadata
from modules.summarizer import summarize, extract_findings
from modules.keyword_extractor import extract_keywords
from modules.citation_generator import generate_apa, generate_mla
from modules.qa_engine import ask_question

# ── Environment setup ──────────────────────────────────────────────────────────
load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY", "")
if API_KEY:
    genai.configure(api_key=API_KEY)

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="ResearchMate AI",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── API key guard ──────────────────────────────────────────────────────────────
def check_api_key():
    if not API_KEY:
        st.error(
            "🔑 **Google API key not found.** "
            "Create a `.env` file with `GOOGLE_API_KEY=your_key_here` and restart the app."
        )
        st.stop()


# ── Sidebar ────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown(
        '<p class="brand-title">🔬 ResearchMate AI</p>'
        '<p class="brand-sub">Your personal research assistant</p>',
        unsafe_allow_html=True,
    )
    st.divider()

uploaded_file = st.sidebar.file_uploader(
    "Upload PDF",
    type=["pdf"]
)

if uploaded_file is None:
    st.info("Upload a PDF to begin.")
    st.stop()

    st.divider()
    st.markdown(
        """
        <div style="color:#6b7280; font-size:0.82rem; line-height:1.7;">
        <b style="color:#9ca3af;">How to use</b><br>
        1. Upload a PDF paper<br>
        2. Wait for processing<br>
        3. Explore Summary, Findings,<br>
           Keywords & Citations<br>
        4. Ask questions in the Q&A tab
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.divider()
    st.markdown(
        '<div style="color:#4b5563; font-size:0.75rem;">Powered by Google Gemini 2.5 Flash</div>',
        unsafe_allow_html=True,
    )

st.markdown("""
<div style="
padding:40px;
border-radius:24px;
background:linear-gradient(
135deg,
rgba(124,140,248,.2),
rgba(167,139,250,.15)
);
border:1px solid rgba(255,255,255,.08);
text-align:center;
margin-bottom:30px;
">
<h1 style="font-size:4rem;">
ResearchMate AI
</h1>

<p style="font-size:1.2rem;">
Summarize papers, extract insights,
generate citations, and ask questions.
</p>
</div>
""", unsafe_allow_html=True)

# ── Main content ───────────────────────────────────────────────────────────────
check_api_key()

if uploaded_file is None:
    # ── Welcome screen ──
    st.markdown(
        '<p class="brand-title" style="font-size:3rem; margin-top:2rem;">ResearchMate AI</p>'
        '<p class="brand-sub" style="font-size:1.1rem;">Upload a PDF research paper in the sidebar to get started.</p>',
        unsafe_allow_html=True,
    )

    st.markdown("<br>", unsafe_allow_html=True)

    cols = st.columns(4)

    features = [
        ("Summarize", "Generate concise summaries of research papers."),
        ("Ask Questions", "Ask natural language questions about uploaded PDFs."),
        ("Keywords", "Extract the most important keywords automatically."),
        ("Citations", "Generate citations in APA, MLA and IEEE formats."),
    ]

    for col, (title, desc) in zip(cols, features):
        with col:
         st.markdown(f"""
            <div class="feature-card">
            <div class="feature-title">{title}</div>
            <div class="tooltip">{desc}</div>
        </div>
        """, unsafe_allow_html=True)

else:
    # ── Process uploaded PDF ──
    with st.spinner("Reading PDF…"):
        try:
            paper_text, page_count = extract_text(uploaded_file)
        except ValueError as e:
            st.error(f"❌ {e}")
            st.stop()

    # Retrieve metadata
    uploaded_file.seek(0)
    metadata = extract_metadata(uploaded_file)

    # ── Paper info bar ──
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(
            f'<div class="stat-card"><span class="stat-icon">📄</span>'
            f'<div><div class="stat-label">File</div>'
            f'<div class="stat-value">{uploaded_file.name}</div></div></div>',
            unsafe_allow_html=True,
        )
    with c2:
        st.markdown(
            f'<div class="stat-card"><span class="stat-icon">📑</span>'
            f'<div><div class="stat-label">Pages</div>'
            f'<div class="stat-value">{page_count}</div></div></div>',
            unsafe_allow_html=True,
        )
    with c3:
        words = len(paper_text.split())
        st.markdown(
            f'<div class="stat-card"><span class="stat-icon">✏️</span>'
            f'<div><div class="stat-label">Words extracted</div>'
            f'<div class="stat-value">{words:,}</div></div></div>',
            unsafe_allow_html=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Tabs ──
from tabs import (
    summary_tab,
    findings_tab,
    keywords_tab,
    citations_tab,
    qa_tab
)

tab1, tab2, tab3, tab4, tab5 = st.tabs(
    [
        "Summary",
        "Key Findings",
        "Keywords",
        "Citations",
        "Ask Questions"
    ]
)

with tab1:
    summary_tab(paper_text)

with tab2:
    findings_tab(paper_text)

with tab3:
    keywords_tab(paper_text)

with tab4:
    citations_tab(metadata)

with tab5:
    qa_tab(paper_text)
 