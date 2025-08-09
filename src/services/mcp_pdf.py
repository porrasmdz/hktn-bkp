from __future__ import annotations
import requests
from typing import Optional

from src.config import settings


class MCPPDFError(Exception):
    pass


def extract_text(file_bytes: bytes, filename: str, max_chars: int = 150_000, timeout: int = 120) -> str:
    if not settings.MCP_PDF_URL:
        raise MCPPDFError("MCP_PDF_URL no configurado (.env)")

    url = settings.MCP_PDF_URL.rstrip("/") + "/pdf_text"
    files = {"file": (filename, file_bytes, "application/pdf")}
    data = {"max_chars": str(max_chars)}
    try:
        resp = requests.post(url, files=files, data=data, timeout=timeout)
    except Exception as e:
        raise MCPPDFError(f"Error de red al contactar MCP PDF: {e}")

    if resp.status_code != 200:
        raise MCPPDFError(f"MCP PDF status {resp.status_code}: {resp.text[:300]}")

    payload = resp.json() if resp.headers.get("content-type", "").startswith("application/json") else None
    if payload and isinstance(payload, dict) and "text" in payload:
        return str(payload["text"])[:max_chars]

    # fallback: assume raw text
    text = resp.text
    if not text:
        raise MCPPDFError("Respuesta vacía del MCP PDF")
    return text[:max_chars]
