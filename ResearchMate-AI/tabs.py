import streamlit as st

from modules.summarizer import summarize, extract_findings
from modules.keyword_extractor import extract_keywords
from modules.citation_generator import generate_apa, generate_mla
from modules.qa_engine import ask_question


def summary_tab(paper_text):

    st.markdown("### Executive Summary")

    with st.spinner("Generating summary..."):

        try:

            summary = summarize(paper_text)

            st.markdown(
                f"""
                <div class="section-card">
                <p class="summary-text">
                {summary}
                </p>
                </div>
                """,
                unsafe_allow_html=True,
            )

        except Exception as e:

            st.error(f"Failed to generate summary: {e}")


def findings_tab(paper_text):

    st.markdown("### Key Findings")

    with st.spinner("Extracting findings..."):

        try:

            findings = extract_findings(paper_text)

            html = ""

            for i, finding in enumerate(findings, 1):

                html += f"""
                <div class="finding-item">
                    <div class="finding-num">{i}</div>
                    <div class="finding-text">{finding}</div>
                </div>
                """

            st.markdown(
                f'<div class="section-card">{html}</div>',
                unsafe_allow_html=True,
            )

        except Exception as e:

            st.error(f"Failed to extract findings: {e}")


def keywords_tab(paper_text):

    st.markdown("### Top Keywords")

    with st.spinner("Extracting keywords..."):

        try:

            keywords = extract_keywords(paper_text)

            tags = "".join(

                f'<span class="keyword-tag">{k}</span>'

                for k in keywords

            )

            st.markdown(

                f"""
                <div class="section-card">
                    <div class="keyword-grid">
                    {tags}
                    </div>
                </div>
                """,

                unsafe_allow_html=True,

            )

        except Exception as e:

            st.error(f"Failed to extract keywords: {e}")


def citations_tab(metadata):

    st.markdown("### Citations")

    title = metadata.get("title", "")

    author = metadata.get("author", "")

    year = metadata.get("year", "")

    has_meta = title or author

    if not has_meta:

        st.info(
            "No metadata found. Please enter it manually."
        )

    with st.form("citation_form"):

        c1, c2, c3 = st.columns([3,2,1])

        with c1:

            title_in = st.text_input(
                "Paper Title",
                value=title
            )

        with c2:

            author_in = st.text_input(
                "Author(s)",
                value=author
            )

        with c3:

            year_in = st.text_input(
                "Year",
                value=year,
                max_chars=4
            )

        submitted = st.form_submit_button(
            "Generate Citations"
        )

    if submitted or has_meta:

        apa = generate_apa(

            title_in or title,

            author_in or author,

            year_in or year,

        )

        mla = generate_mla(

            title_in or title,

            author_in or author,

            year_in or year,

        )

        st.subheader("APA")

        st.code(apa)

        st.subheader("MLA")

        st.code(mla)


def qa_tab(paper_text):

    st.markdown("### Ask Questions")

    if "qa_history" not in st.session_state:

        st.session_state.qa_history = []

    question = st.text_input(

        "Ask something",

        placeholder="Type your question..."

    )

    if st.button("Ask") and question.strip():

        with st.spinner("Thinking..."):

            try:

                answer = ask_question(

                    question,

                    paper_text

                )

                st.session_state.qa_history.append(

                    {

                        "q":question,

                        "a":answer

                    }

                )

            except Exception as e:

                st.error(e)

    for item in reversed(st.session_state.qa_history):

        st.markdown(

            f"""
            <div style="margin-bottom:25px">

            <b>Question</b>

            <div class="answer-block">

            {item["q"]}

            </div>

            <br>

            <b>Answer</b>

            <div class="answer-block">

            {item["a"]}

            </div>

            </div>
            """,

            unsafe_allow_html=True

        )

    if st.session_state.qa_history:

        if st.button("Clear History"):

            st.session_state.qa_history=[]

            st.rerun()