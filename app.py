import streamlit as st
from extractor import extract_text_from_pdf
from clause_parser import extract_clauses
from risk_engine import analyze_risk

st.set_page_config(page_title="GenAI Legal Assistant", layout="wide")

st.title("📄 GenAI Legal Contract Risk Analyzer")
st.write("Upload a legal contract PDF to extract clauses and identify risks.")

uploaded_file = st.file_uploader("Upload Contract PDF", type=["pdf"])

if uploaded_file:
    with open("temp.pdf", "wb") as f:
        f.write(uploaded_file.read())

    st.info("📄 Extracting text from PDF...")
    text = extract_text_from_pdf("temp.pdf")

    if not text.strip():
        st.error("No readable text found. This may be a scanned PDF.")
    else:
        clauses = extract_clauses(text)
        results = analyze_risk(clauses)

        st.success("✅ Analysis Complete")

        st.subheader("📊 Risk Summary")
        st.write(results["summary"])

        st.subheader("📑 Clause-wise Analysis")
        for item in results["details"]:
            st.markdown(f"**Clause:** {item['clause']}")
            st.markdown(f"🔴 Risk Level: `{item['risk']}`")
            st.markdown("---")