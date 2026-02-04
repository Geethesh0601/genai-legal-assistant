import pdfplumber
from docx import Document
import os


def extract_text(file_path: str) -> str:
    text = ""

    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    if file_path.lower().endswith(".pdf"):
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"

    elif file_path.lower().endswith(".docx"):
        doc = Document(file_path)
        for para in doc.paragraphs:
            text += para.text + "\n"

    else:
        raise ValueError("Unsupported file format")

    return text.strip()


if __name__ == "__main__":
    sample_file = "samples/service_agreement_sample.pdf"
    extracted_text = extract_text(sample_file)

    print("\n===== EXTRACTED TEXT =====\n")
    print(extracted_text[:1200])