from __future__ import annotations
from typing import Optional, Dict, Any

from src.ontology import load_ontology
from src.services.mcp_pdf import extract_text
from src.services.rag import get_vs, ingest_text
from src.agents.agent_builder import build_agent_with_context, make_retriever_tools, default_toolkit

ANALYZE_INSTRUCTIONS = (
    "Analiza el documento. Identifica requisitos legales, técnicos y económicos."
    " Valida RUC si se proporciona. Señala inconsistencias y riesgos. Cita siempre tus fuentes."
)

COMPARE_INSTRUCTIONS = (
    "Compara los dos documentos, resalta diferencias clave, riesgos y desviaciones del estándar si existe."
    " Devuelve un resumen claro con citas."
)


def _enforce_evidence(text: str) -> str:
    t = text or ""
    if "[doc]" not in t and "[std]" not in t:
        t += "\n\nNota de verificación: no se detectaron citas [doc|std]. Revisa el uso de herramientas."
    return t


def analyze_pdf_via_mcp(
    file_bytes: bytes,
    filename: str,
    ruc: Optional[str] = None,
    tipo: str = "propuesta",
    ontology_json: Optional[str] = None,
    std_version: Optional[str] = None,
) -> str:
    ontology = load_ontology(ontology_json)

    text = extract_text(file_bytes, filename)
    vs = get_vs()
    meta = {"tipo": tipo}
    doc_id = ingest_text(vs, text, meta_base=meta, ontology=ontology)

    tools = []
    doc_tool, std_tool = make_retriever_tools(vs, doc_id, std_version)
    tools.append(doc_tool)
    if std_tool:
        tools.append(std_tool)
    tools.extend(default_toolkit(include_ruc=bool(ruc)))

    agent = build_agent_with_context(tools, ontology)

    prompt = ANALYZE_INSTRUCTIONS
    if ruc:
        prompt += f"\nRUC a validar: {ruc}"

    result = agent.invoke({"input": prompt})
    output = result["output"] if isinstance(result, dict) else str(result)
    return _enforce_evidence(output)


def compare_pdfs_via_mcp(
    file_a: bytes,
    name_a: str,
    file_b: bytes,
    name_b: str,
    ontology_json: Optional[str] = None,
    std_version: Optional[str] = None,
) -> str:
    ontology = load_ontology(ontology_json)

    vs = get_vs()

    text_a = extract_text(file_a, name_a)
    doc_a = ingest_text(vs, text_a, meta_base={"tipo": "propuesta", "doc_id": f"A-{name_a}"}, ontology=ontology)

    text_b = extract_text(file_b, name_b)
    doc_b = ingest_text(vs, text_b, meta_base={"tipo": "propuesta", "doc_id": f"B-{name_b}"}, ontology=ontology)

    tools = []
    from src.services.rag import retriever_for_doc, retriever_for_standard
    from langchain.tools.retriever import create_retriever_tool

    doc_tool_a = create_retriever_tool(
        retriever_for_doc(vs, doc_a),
        name="doc_retriever_a",
        description="Contexto del documento A [doc]",
    )
    doc_tool_b = create_retriever_tool(
        retriever_for_doc(vs, doc_b),
        name="doc_retriever_b",
        description="Contexto del documento B [doc]",
    )
    tools.extend([doc_tool_a, doc_tool_b])

    if std_version is not None:
        std_tool = create_retriever_tool(
            retriever_for_standard(vs, version=std_version),
            name="standard_retriever",
            description="Contexto del estándar [std]",
        )
        tools.append(std_tool)

    agent = build_agent_with_context(tools, ontology)

    prompt = COMPARE_INSTRUCTIONS
    result = agent.invoke({"input": prompt})
    output = result["output"] if isinstance(result, dict) else str(result)
    return _enforce_evidence(output)
