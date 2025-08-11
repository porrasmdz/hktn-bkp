from __future__ import annotations
from typing import Dict, Any
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate

from app.config import settings


CHECKLIST_KEYS = [
    ("Legal", "is_ruc_registered", "¿Está registrado en el RUC?"),
    ("Legal", "is_sercop_registered", "¿Está registrado en el SERCOP?"),
    ("Legal", "is_supercias_enabled", "¿Está activo en SUPERCIAS?"),
    ("Legal", "has_sercop_experience", "¿Cumple experiencia mínima?"),
    ("Técnica", "agrees_cond", "¿Acepta condiciones y garantías?"),
    ("Técnica", "has_materials", "¿Tiene materiales/equipos exigidos?"),
    ("Técnica", "has_team", "¿Cuenta con personal calificado?"),
    ("Técnica", "has_certs", "¿Posee certificaciones exigidas?"),
    ("Económica", "within_budget", "¿Oferta dentro de presupuesto?"),
    ("Económica", "finantial_solvence", "¿Solvencia financiera?"),
    ("Económica", "within_location", "¿Cumple preferencia de localización?"),
    ("Económica", "agrees_advances", "¿Acepta anticipo y garantiza devolución?"),
]

PROMPT = ChatPromptTemplate.from_messages([
    ("system", "Eres un verificador estricto. Devuelve JSON con booleans por clave y comentario corto por cada métrica."),
    ("user", "Analiza el siguiente texto de propuesta y decide True/False por cada métrica.\n\nTexto:\n{analysis}\n\nMétricas:\n" + "\n".join([f"- {k}: {q}" for _, k, q in CHECKLIST_KEYS]) + "\n\nResponde solo JSON con estructura: { 'metrics': {clave: true/false}, 'comments': {clave: '...'} }"),
])


def evaluate_proposal_against_checklist(analysis_text: str) -> Dict[str, Any]:
    llm = ChatOpenAI(model=settings.OPENAI_MODEL, temperature=0, api_key=settings.OPENAI_API_KEY)
    msg = PROMPT.format_messages(analysis=analysis_text)
    res = llm.invoke(msg)
    text = res.content if hasattr(res, "content") else str(res)
    import json
    try:
        parsed = json.loads(text)
        metrics = parsed.get("metrics", {})
        comments = parsed.get("comments", {})
    except Exception:
        metrics = {k: False for _, k, _ in CHECKLIST_KEYS}
        comments = {k: "no evaluado" for _, k, _ in CHECKLIST_KEYS}
    for _, k, _ in CHECKLIST_KEYS:
        metrics.setdefault(k, False)
        comments.setdefault(k, "")
    score = sum(1 for v in metrics.values() if bool(v))
    return {"metrics": metrics, "comments": comments, "score": score}
