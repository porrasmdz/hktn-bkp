from __future__ import annotations
from pypdf import PdfReader
from io import BytesIO


class PDFError(Exception):
    pass


def extract_text(file_bytes: bytes, max_chars: int = 200_000) -> str:
    try:
        reader = PdfReader(BytesIO(file_bytes))
        texts = []
        for page in reader.pages:
            t = page.extract_text() or ""
            texts.append(t)
        content = "\n\n".join(texts)
        return content[:max_chars]
    except Exception as e:
        raise PDFError(f"PDF extract error: {e}")
