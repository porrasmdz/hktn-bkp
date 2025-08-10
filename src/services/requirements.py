from __future__ import annotations
from typing import List, Dict, Any
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate

from src.config import settings


PROMPT = ChatPromptTemplate.from_messages([
    ("system", "Extrae una lista de requerimientos en JSON. Cada item: {name, description, type} donde type ∈ ['legal','technic','economic']"),
    ("user", "Texto (primeras páginas del pliego):\n{content}\n\nDevuelve SOLO JSON: { 'requirements': [ { 'name': '...', 'description': '...', 'type': 'legal|technic|economic' }, ... ] }"),
])


def generate_requirements_from_text(text: str) -> List[Dict[str, Any]]:
    llm = ChatOpenAI(model=settings.OPENAI_MODEL, temperature=0, api_key=settings.OPENAI_API_KEY)
    msgs = PROMPT.format_messages(content=text[:8000])
    res = llm.invoke(msgs)
    raw = res.content if hasattr(res, "content") else str(res)
    import json
    try:
        data = json.loads(raw)
        items = data.get("requirements", [])
        out: List[Dict[str, Any]] = []
        for it in items:
            t = (it.get("type") or "").lower()
            if t not in ("legal", "technic", "economic"):
                # naive guess by keywords
                txt = (it.get("name") or "") + " " + (it.get("description") or "")
                tl = txt.lower()
                if any(k in tl for k in ["garant", "multa", "contrato", "cláusula", "clausula"]):
                    t = "legal"
                elif any(k in tl for k in ["precio", "presupuesto", "pago", "financ"]):
                    t = "economic"
                else:
                    t = "technic"
            out.append({
                "name": it.get("name") or "",
                "description": it.get("description") or "",
                "type": t,
            })
        return out
    except Exception:
        return []
