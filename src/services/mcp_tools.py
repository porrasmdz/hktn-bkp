from __future__ import annotations
from typing import Any, Dict, Optional
import requests
from pydantic import BaseModel, Field
from langchain.tools import StructuredTool

from src.config import settings


class _HTTPMCPClient:
    def __init__(self, base_url: str):
        self.base = base_url.rstrip("/")

    def invoke(self, tool: str, args: Dict[str, Any], timeout: int = 60) -> Dict[str, Any]:
        url = f"{self.base}/tools/{tool}"
        resp = requests.post(url, json=args, timeout=timeout)
        resp.raise_for_status()
        return resp.json()


class RUCInput(BaseModel):
    ruc: str = Field(..., description="Número de RUC a validar")


def make_validate_ruc_tool(include_offline_fallback: bool = True) -> StructuredTool:
    base = settings.MCP_VALIDATE_RUC_URL

    def _run(ruc: str) -> str:
        if base:
            client = _HTTPMCPClient(base)
            try:
                out = client.invoke("validate_ruc", {"ruc": ruc})
                return out.get("result") or str(out)
            except Exception as e:
                if not include_offline_fallback:
                    raise
        # offline fallback minimal
        if len(ruc) >= 10 and ruc.isdigit():
            return "ruc_format_ok"
        return "ruc_invalid_format"

    return StructuredTool.from_function(
        name="mcp_validate_ruc",
        description=(
            "Valida RUC de un contratista usando un MCP externo cuando esté configurado. "
            "Responde etiquetas como 'ruc_valido', 'ruc_inactivo', o 'ruc_invalid_format'."
        ),
        func=lambda ruc: _run(ruc),
        args_schema=RUCInput,
    )


class SearchInput(BaseModel):
    query: str = Field(..., description="Consulta de búsqueda normativa o de contexto")


def make_search_tool() -> StructuredTool:
    base = settings.MCP_SEARCH_URL

    def _run(query: str) -> str:
        if base:
            client = _HTTPMCPClient(base)
            try:
                out = client.invoke("search", {"query": query})
                return out.get("result") or str(out)
            except Exception:
                pass
        return "sin_resultados"

    return StructuredTool.from_function(
        name="mcp_search",
        description=(
            "Búsqueda contextual en fuentes externas (normas, sitios). Devuelve texto breve."
        ),
        func=lambda query: _run(query),
        args_schema=SearchInput,
    )
