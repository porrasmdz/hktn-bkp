def extract_text(pdf_path):
    import pdfplumber

    extracted_text = ""
    
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            extracted_text += page.extract_text() + "\n"
    
    return extracted_text.strip()