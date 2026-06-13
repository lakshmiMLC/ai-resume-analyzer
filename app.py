import streamlit as st
from pypdf import PdfReader

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄"
)

st.title("📄 AI Resume Analyzer")

uploaded = st.file_uploader(
    "Upload Resume",
    type=["pdf"]
)

if uploaded:

    reader = PdfReader(uploaded)

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text

    st.success("Resume Loaded")

    st.subheader("Resume Preview")

    st.text_area(
        "",
        text[:2000],
        height=250
    )

    st.subheader("Quick Analysis")

    words = len(text.split())

    st.metric(
        "Total Words",
        words
    )

    if words < 200:
        st.warning("Resume looks short")

    elif words < 500:
        st.info("Resume length looks decent")

    else:
        st.success("Detailed resume detected")

    skills = [
        "python",
        "machine learning",
        "sql",
        "cpp",
        "git",
        "streamlit"
    ]

    found = []

    lower = text.lower()

    for skill in skills:
        if skill in lower:
            found.append(skill)

    st.write("Skills Found:")

    if found:
        st.write(found)

    else:
        st.write("No tracked skills detected")