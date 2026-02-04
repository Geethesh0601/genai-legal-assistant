# GenAI Legal Assistant – Contract Risk Analyzer

## Problem Statement
Legal contracts are often lengthy and difficult to understand for non-legal professionals. Identifying risky clauses manually is time-consuming and error-prone.

## Solution
This project provides an AI-assisted system that allows users to upload a legal contract PDF and automatically:
- Extract contract clauses
- Classify clauses into High, Medium, and Low risk
- Display a clear risk summary in plain language

## Features
- PDF text extraction
- Clause segmentation
- Risk classification engine
- Web interface using Streamlit

## Tech Stack
- Python
- Streamlit
- PyPDF2
- OCR (Tesseract)
- Regular Expressions

## How to Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
