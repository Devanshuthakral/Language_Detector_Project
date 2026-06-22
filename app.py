import streamlit as st
from utils.detector import detect_language

st.set_page_config(
    page_title="Language Detector",
    page_icon="🌍",
    layout="centered"
)

st.title("🌍 NLP Language Detector")

text = st.text_area("Enter your text")

if st.button("🚀 Detect Language"):
    if text:
        result = detect_language(text)

        st.success("Language Detected Successfully!")

        st.write(f"### 🌍 Language : {result['language']}")
        st.write(f"### 🔤 Code : {result['code']}")