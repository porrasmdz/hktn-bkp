from __future__ import annotations
from typing import List, Dict, Any
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from app.services.pdf import extract_text_by_page
import json 

from app.config import settings

PROMPT_checklist = ChatPromptTemplate.from_messages([
    ("system", "Eres un experto analizando propuestas y requerimientos para licitaciones. Debes hacer la lista de los requerimientos sean no repetidos de los Requerimientos. Debes revisar que Propuestas respondan a los Requerimientos. Como es una checklist pondrás Cumple, No Cumple, Revisar; según encuentres como las Propuestas responden a los Requerimientos"),
    ("user", 'Esta es la información: \n{content}\n\nDevuelve SOLO JSON, donde no deben repetirse los elementos que tengan una descripcion similar: {{"checklist": [ {{"name": "...", "description": "...", "type": "legal|technic|economic","status": "..."}}, ... ] }}. Pero no como markdown, para texto plano. Si lo envías como markdown, se muere un gatito.')])

PROMPT = ChatPromptTemplate.from_messages([
    ("system", "Extrae una lista única de requerimientos en JSON. Cada item debe ser único, sin repeticiones. Revisa sus respectivas descripciones. El formato debe ser: {{name, description, type}} donde type ∈ ['legal', 'technic', 'economic']. No debe haber requerimientos similares."),
    ("user", 'Texto (primeras páginas del pliego):\n{content}\n\nDevuelve SOLO JSON en formato plano, no como markdown: {{"requirements": [ {{"name": "...", "description": "...", "type": "legal|technic|economic" }} ] }}. Si lo envías como markdown, se muere un gatito.')])

'''def generate_requirements_from_text(text: str) -> List[Dict[str, Any]]:
    llm = ChatOpenAI(model=settings.OPENAI_MODEL, temperature=0, api_key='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')
    msgs = PROMPT.format_messages(content=text)
    res = llm.invoke(msgs)
    raw = res.content if hasattr(res, "content") else res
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
    except Exception as e:
        print(f"Error: {e}")
        return []'''

def requeriments_cheklist(dict1,dict2):
    print('Ingresé a la checklist')
    llm = ChatOpenAI(model=settings.OPENAI_MODEL, temperature=0, api_key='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')
    requeriments='Requerimientos:'+str(dict1)
    proposual='Propuesta:'+str(dict2)
    msgs = PROMPT_checklist.format_messages(content=requeriments+'-'+proposual)
    res = llm.invoke(msgs)
    raw = res.content if hasattr(res, "content") else res
    try:
        data = json.loads(raw)
        items = data.get("checklist", [])
        if items:
            return items
        else: 
            out: List[Dict[str, Any]] = []
            return out
    except Exception as e:
        print(f"Error: {e}")
        return []

def generate_unique_requirements(list1):
    print('Ingresé al unique')
    llm = ChatOpenAI(model=settings.OPENAI_MODEL, temperature=0, api_key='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')
    in_revision='Requerimientos:'+str(list1)
    msgs = PROMPT_checklist.format_messages(content=in_revision)
    res = llm.invoke(msgs)
    raw = res.content if hasattr(res, "content") else res
    try:
        data = json.loads(raw)
        items = data.get("checklist", [])
        if items:
            return items
        else: 
            out: List[Dict[str, Any]] = []
            return out
    except Exception as e:
        print(f"Error: {e}")
        return []
    
def generate_requirements(path: str, document_id: str) -> List[Dict[str, Any]]:
    print('Estamos generando')
    contenido_hojas=extract_text_by_page(path,document_id)
    print(contenido_hojas)
    print('Contenido extraido')
    requeriments=[]

    for hoja in contenido_hojas:
        llm = ChatOpenAI(model=settings.OPENAI_MODEL, temperature=0, api_key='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')
        msgs = PROMPT.format_messages(content=hoja['contenido'])
        res = llm.invoke(msgs)
        raw = res.content if hasattr(res, "content") else res
        try:
            data = json.loads(raw)
            items = data.get("requirements", [])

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
                requeriments.append({
                    "name": it.get("name") or "",
                    "description": it.get("description") or "",
                    "type": t,
                })
        except Exception as e:
            print(f"Error: {e}")
            return []
    return generate_unique_requirements(requeriments)

