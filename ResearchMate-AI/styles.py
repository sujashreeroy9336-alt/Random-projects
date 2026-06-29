import streamlit as st

def load_css():
    st.markdown(
    """
    <style>
    /* ── Google Font ── */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Lora:ital,wght@0,600;1,400&display=swap');

    html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

    /* ── Background ── */
    .stApp {
    background: linear-gradient(
        135deg,
        #0f172a,
        #1e1b4b,
        #312e81
    );
}

  .feature-card{
    width:170px;
    height:65px;

    position:relative;

    overflow:hidden;
}

.feature-title{
    transition:.25s;
}

.tooltip{

    position:absolute;

    inset:0;

    display:flex;

    justify-content:center;

    align-items:center;

    padding:10px;

    background:white;

    font-size:12px;

    text-align:center;

    opacity:0;

    transition:.25s;
}

.feature-card:hover .feature-title{
    opacity:0;
}

.feature-card:hover .tooltip{
    opacity:1;
}

    /* ── Sidebar ── */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1a1d27 0%, #141720 100%);
        border-right: 1px solid #2a2d3a;
    }

    /* ── Brand header ── */
    .brand-title {
    font-family: 'Lora', serif;
    font-size: 3.5rem;
    font-weight: 700;

    background: linear-gradient(
        135deg,
        #00f5ff,
        #7c8cf8,
        #a78bfa
    );

    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;

    text-shadow:
        0 0 20px rgba(124,140,248,.6);
        }

    .brand-sub {
        font-size: 0.95rem;
        color: #6b7280;
        margin-top: 0.25rem;
        letter-spacing: 0.03em;
    }

    /* ── Stat cards ── */
    .stat-card {
    background: rgba(255,255,255,0.05);
    backdrop-filter: blur(15px);
    border: 1px solid rgba(255,255,255,0.1);
    box-shadow: 0 0 25px rgba(124,140,248,0.2);
    }

    .stat-icon { font-size: 1.6rem; }
    .stat-label { font-size: 0.75rem; color: #6b7280; text-transform: uppercase; letter-spacing: 0.07em; }
    .stat-value { font-size: 1.1rem; font-weight: 600; color: #e5e7eb; }

    /* ── Section card ── */
    .section-card {
    background: rgba(255,255,255,0.05);

    backdrop-filter: blur(20px);

    border: 1px solid rgba(255,255,255,0.08);

    border-radius: 20px;

    box-shadow:
        0 8px 32px rgba(0,0,0,.25);
        }

    /* ── Summary text ── */
    .summary-text {
        font-size: 1rem;
        line-height: 1.8;
        color: #d1d5db;
    }

    /* ── Findings list ── */
    .finding-item {
        display: flex;
        gap: 0.75rem;
        align-items: flex-start;
        padding: 0.75rem 0;
        border-bottom: 1px solid #1f2233;
    }
    .finding-item:last-child { border-bottom: none; }
    .finding-num {
        background: linear-gradient(135deg, #7c8cf8, #a78bfa);
        color: white;
        font-size: 0.7rem;
        font-weight: 700;
        border-radius: 50%;
        width: 22px; height: 22px;
        display: flex; align-items: center; justify-content: center;
        flex-shrink: 0;
        margin-top: 2px;
    }
    .finding-text { color: #d1d5db; font-size: 0.96rem; line-height: 1.6; }

    /* ── Keyword tags ── */
    .keyword-grid { display: flex; flex-wrap: wrap; gap: 0.5rem; margin-top: 0.5rem; }
    .keyword-tag {
        background: #1e2035;
        border: 1px solid #3b4060;
        color: #a78bfa;
        border-radius: 999px;
        padding: 0.3rem 0.85rem;
        font-size: 0.82rem;
        font-weight: 500;
        letter-spacing: 0.02em;
    }

    /* ── Citation blocks ── */
    .citation-block {
        background: #13151f;
        border-left: 3px solid #7c8cf8;
        border-radius: 0 8px 8px 0;
        padding: 1rem 1.2rem;
        font-family: 'Courier New', monospace;
        font-size: 0.88rem;
        color: #c4c9e0;
        line-height: 1.6;
        margin-bottom: 0.5rem;
    }

    /* ── Answer block ── */
    .answer-block {
        background: #13151f;
        border: 1px solid #2a2d3a;
        border-radius: 10px;
        padding: 1.2rem 1.4rem;
        color: #d1d5db;
        font-size: 0.96rem;
        line-height: 1.75;
    }

    /* ── Upload zone ── */
    [data-testid="stFileUploader"] {
        background: #1a1d27;
        border: 1.5px dashed #3b4060;
        border-radius: 12px;
        padding: 1rem;
    }

    /* ── Tabs ── */
    [data-testid="stTabs"] button {
        color: #6b7280 !important;
        font-weight: 500;
    }
    [data-testid="stTabs"] button[aria-selected="true"] {
        color: #a78bfa !important;
        border-bottom-color: #a78bfa !important;
    }

    /* ── Buttons ── */
    .stButton > button {

    background: linear-gradient(
        135deg,
        #00f5ff,
        #7c8cf8,
        #a78bfa
    );

    color:white;

    border:none;

    border-radius:12px;

    box-shadow:
        0 0 20px rgba(124,140,248,.4);

    transition:.3s;
}

.stButton > button:hover {

    transform:translateY(-2px);

    box-shadow:
        0 0 35px rgba(124,140,248,.7);
}

    /* ── Input ── */
    .stTextInput > div > div > input, .stTextArea textarea {
        background: #1a1d27 !important;
        border: 1px solid #2a2d3a !important;
        color: #e5e7eb !important;
        border-radius: 8px !important;
    }

    /* ── Spinner ── */
    .stSpinner { color: #a78bfa; }

    /* ── Divider ── */
    hr { border-color: #2a2d3a; }
    </style>
    """,
    unsafe_allow_html=True,
)
