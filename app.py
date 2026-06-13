import streamlit as st
from pypdf import PdfReader

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Resume Analyzer")
st.caption("Upload resume → Extract → Analyze")

uploaded = st.file_uploader(
    "Upload Resume",
    type=["pdf"]
)

if uploaded:

    reader = PdfReader(uploaded)

    text = ""

    for page in reader.pages:
        extracted = page.extract_text()

        if extracted:
            text += extracted

    st.success("Resume Uploaded!")

    st.subheader("Extracted Text")

    st.text_area(
        "",
        text[:3000],
        height=300
    )

    st.metric(
        "Characters Extracted",
        len(text)
    )