# ui.py

import streamlit as st

def sidebar():
    with st.sidebar:

        st.markdown("""
        <p class="brand-title">
        ResearchMate AI
        </p>

        <p class="brand-sub">
        Your personal research assistant
        </p>
        """, unsafe_allow_html=True)

        uploaded = st.file_uploader(
            "Upload PDF",
            type=["pdf"]
        )

        return uploaded
    
def hero():

    st.markdown("""
    <div class="hero">

    <h1>ResearchMate AI</h1>

    <p>
    Summarize papers,
    generate citations,
    extract keywords,
    ask questions.
    </p>

    </div>
    """, unsafe_allow_html=True)

def welcome():

    features = [

        ("Summarize",
        "Generate concise summaries."),

        ("Ask Questions",
        "Chat with your paper."),

        ("Keywords",
        "Extract important terms."),

        ("Citations",
        "APA, MLA and IEEE.")
    ]

    cols = st.columns(4)

    for col,(title,desc) in zip(cols,features):

        with col:

            st.markdown(f"""

            <div class="feature-card">

            <div class="feature-title">
            {title}
            </div>

            <div class="tooltip">
            {desc}
            </div>

            </div>

            """,unsafe_allow_html=True)

