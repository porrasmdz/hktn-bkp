from __future__ import annotations
from typing import List, Dict, Any, Optional

from langchain.agents import initialize_agent, AgentType
from langchain_openai import ChatOpenAI
from langchain.tools.retriever import create_retriever_tool

from src.config import settings

BASE_SYSTEM = (
    "Eres un analista de licitaciones."
    " Reglas: 1) Usa herramientas si aportan evidencia. 2) Cita siempre con [doc|std] y citas breves entre comillas."
    " 3) Si no hay evidencia, declara 'sin evidencia'. 4) Sigue un checklist de validaciones."
)


def system_with_ontology(ontology: Dict[str, Any]) -> str:
    return BASE_SYSTEM + " Ontología: " + str(ontology)


def build_agent_with_context(tools, ontology: Dict[str, Any]):
    llm = ChatOpenAI(model=settings.OPENAI_MODEL, temperature=0, api_key=settings.OPENAI_API_KEY)
    agent = initialize_agent(
        tools=tools,
        llm=llm,
        agent=AgentType.OPENAI_FUNCTIONS,
        verbose=False,
        agent_kwargs={
            "system_message": system_with_ontology(ontology)
        }
    )
    return agent


def make_retriever_tools(vs, doc_id: str, std_version: Optional[str] = None):
    from src.services.rag import retriever_for_doc, retriever_for_standard

    doc_ret = retriever_for_doc(vs, doc_id)
    doc_tool = create_retriever_tool(
        doc_ret,
        name="doc_retriever",
        description="Recupera contexto relevante del documento actual (usa para citas [doc]).",
    )

    std_tool = None
    if std_version is not None:
        std_ret = retriever_for_standard(vs, version=std_version)
        std_tool = create_retriever_tool(
            std_ret,
            name="standard_retriever",
            description="Recupera contexto del documento estándar (usa para citas [std]).",
        )

    return doc_tool, std_tool


def default_toolkit(include_ruc: bool = True, include_search: bool = True):
    from src.services.mcp_tools import make_validate_ruc_tool, make_search_tool

    tools = []
    if include_ruc:
        tools.append(make_validate_ruc_tool())
    if include_search:
        tools.append(make_search_tool())
    return tools
