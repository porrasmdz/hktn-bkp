import pytest
from src.services.pdf_extraction import extract_text

def test_extract_text_valid_pdf():
    # Test extraction from a valid PDF file
    pdf_path = 'data/inputs/pliegos/sample_valid.pdf'
    extracted_text = extract_text(pdf_path)
    assert extracted_text is not None
    assert len(extracted_text) > 0

def test_extract_text_invalid_pdf():
    # Test extraction from an invalid PDF file
    pdf_path = 'data/inputs/pliegos/sample_invalid.pdf'
    extracted_text = extract_text(pdf_path)
    assert extracted_text is None

def test_extract_text_empty_pdf():
    # Test extraction from an empty PDF file
    pdf_path = 'data/inputs/pliegos/sample_empty.pdf'
    extracted_text = extract_text(pdf_path)
    assert extracted_text == ""