from __future__ import annotations
from io import BytesIO
from pypdf import PdfReader


class PDFError(Exception):
    """Error específico para fallos de extracción PDF."""
    pass


def extract_text(path: str) -> str:
    """
    Extrae texto de TODO el PDF usando solo pypdf.
    - Si una página contiene solo imagen, retornará "" para esa página.
    - Si todas las páginas son imagen, el resultado puede ser "".
    :param path: Ruta al archivo PDF (relativa o absoluta).
    :return: Texto concatenado de todas las páginas (sin truncar).
    :raises PDFError: Si ocurre un error de lectura o parseo.
    """
    try:
        with open(path, "rb") as f:
            pdf_bytes = f.read()

        reader = PdfReader(BytesIO(pdf_bytes))

        textos = []
        for page in reader.pages:
            try:
                t = page.extract_text() or ""
            except Exception:
                t = ""
            textos.append(t.strip())

        return "\n\n".join(textos).strip()

    except Exception as e:
        raise PDFError(f"Error de extracción PDF: {e}")

texto=extract_text('src/uploads/proposers/EJEMPLO DE CONTRATO - RETO 1.pdf')
print(texto)