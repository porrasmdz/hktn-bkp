from __future__ import annotations
import json
from typing import Dict, Any

DEFAULT_ONTOLOGY: Dict[str, Any] = {
    "sections": {
        "Legal": ["garantía", "multa", "plazo", "penalidad"],
        "Técnica": ["material", "especificación", "procedimiento", "obra"],
        "Económica": ["presupuesto", "pago", "precio", "oferta"],
    },
    "entities": ["Contratista", "RUC", "Garantía", "Plazo"],
    "relations": ["requiere", "contradice", "cumple_con", "desvía_de_estándar"],
    "tool_hints": {
        "mcp_validate_ruc": ["RUC", "Contratista"],
        "mcp_search": ["norma", "ley", "reglamento"],
    },
}


def load_ontology(json_str: str | None) -> Dict[str, Any]:
    if not json_str:
        return DEFAULT_ONTOLOGY
    try:
        data = json.loads(json_str)
        if not isinstance(data, dict):
            return DEFAULT_ONTOLOGY
        return data
    except Exception:
        return DEFAULT_ONTOLOGY


def infer_section(text: str, onto: Dict[str, Any]) -> str:
    text_l = text.lower()
    for sec, kws in onto.get("sections", {}).items():
        for kw in kws:
            if kw.lower() in text_l:
                return sec
    return "General"
