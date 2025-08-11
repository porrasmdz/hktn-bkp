from __future__ import annotations
from typing import Dict, Any, List
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate

from app.config import settings

PROMPT = ChatPromptTemplate.from_messages([
    ("system", "Eres un analista de riesgos. Devuelve JSON con dos listas: 'risks' y 'suggestions'."),
    ("user", "A partir del siguiente análisis de propuesta, identifica 3-7 riesgos concretos (breves) y 3-7 sugerencias accionables.\n\nAnálisis:\n{analysis}\n\nResponde SOLO JSON con estructura: { 'risks': ['...'], 'suggestions': ['...'] }"),
])


def assess_risks_and_suggestions(analysis_text: str) -> Dict[str, List[str]]:
    llm = ChatOpenAI(model=settings.OPENAI_MODEL, temperature=0, api_key=settings.OPENAI_API_KEY)
    msgs = PROMPT.format_messages(analysis=analysis_text)
    res = llm.invoke(msgs)
    raw = res.content if hasattr(res, "content") else str(res)
    import json
    try:
        data = json.loads(raw)
        risks = data.get("risks", [])
        suggestions = data.get("suggestions", [])
    except Exception:
        risks, suggestions = [], []
    # sanitize types
    risks = [str(x) for x in (risks or [])][:7]
    suggestions = [str(x) for x in (suggestions or [])][:7]
    return {"risks": risks, "suggestions": suggestions}
