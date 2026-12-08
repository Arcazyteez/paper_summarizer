from pypdf import PdfReader

def extract_text_from_pdf(pdf_file):
    """ Extracts text from a PDF file."""
    reader = PdfReader(pdf_file)
    text = []
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text.append(page_text)

    full_text = "\n".join(text)
    
    idx = max(full_text.rfind("References"), full_text.rfind("REFERENCES"))   
    if idx != -1:
        full_text = full_text[:idx]

    return full_text

if __name__ == "__main__":
    sample_text = extract_text_from_pdf("ASAISVRG.pdf")
    print(f"Extracted text from PDF:{len(sample_text)}")
    print(sample_text[-300:])