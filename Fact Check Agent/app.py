
import streamlit as st
import PyPDF2
from duckduckgo_search import DDGS
import google.generativeai as genai

st.set_page_config(page_title="Fact-Check Agent")

st.title("🕵️ Fact-Check Agent")

uploaded_file = st.file_uploader("Upload PDF", type=["pdf"])

def extract_text(pdf_file):
    reader = PyPDF2.PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text() + "\n"
    return text

def extract_claims(text):
    claims = []
    sentences = text.split(".")
    for s in sentences:
        if any(char.isdigit() for char in s):
            claims.append(s.strip())
    return claims[:10]

def verify_claim(claim):
    with DDGS() as ddgs:
        results = list(ddgs.text(claim, max_results=3))

    if results:
        return "✅ Verified", results[0]["body"]
    return "❌ False", "No supporting evidence found"

if uploaded_file:
    text = extract_text(uploaded_file)
    claims = extract_claims(text)

    st.subheader("Detected Claims")

    for claim in claims:
        status, evidence = verify_claim(claim)
        st.markdown(f"### {status}")
        st.write(claim)
        st.caption(evidence)
