from PyPDF2 import PdfReader
import os

def extract_text_from_pdf(pdf_path):
    if not os.path.exists(pdf_path):
        raise FileNotFoundError("PDF file not found")

    reader = PdfReader(pdf_path)
    print(f"📄 Total pages detected: {len(reader.pages)}")

    full_text = ""

    for i, page in enumerate(reader.pages):
        page_text = page.extract_text()
        if page_text:
            full_text += page_text + "\n"
        else:
            print(f"⚠️ No text found on page {i+1}")

    return full_text.strip()


if __name__ == "__main__":
    pdf_path = "samples/sample_contract.pdf"
    text = extract_text_from_pdf(pdf_path)

    if len(text) == 0:
        print("❌ No extractable text found (likely scanned PDF)")
    else:
        print("✅ Text extraction successful")
        print("🔍 Preview (first 500 chars):\n")
        print(text[:500])