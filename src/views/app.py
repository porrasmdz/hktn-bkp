import streamlit as st

from src.config import settings
from src.controllers.agent_controller import analyze_pdf_via_mcp, compare_pdfs_via_mcp
from src.repository.db import save_analysis, list_analyses, save_comparison, list_comparisons

st.set_page_config(page_title="AI Bid Analyzer", layout="wide")

st.title("AI Bid Analyzer — MCP + RAG + Ontología")

if not settings.MCP_PDF_URL:
    st.warning("Configura MCP_PDF_URL en .env para extraer texto de PDF.")

with st.sidebar:
    st.header("Configuración")
    st.write(f"Modelo: {settings.OPENAI_MODEL}")
    st.write(f"Embeddings: {settings.EMBEDDING_MODEL}")
    st.write(f"Chroma dir: {settings.CHROMA_PERSIST_DIR}")


tab1, tab2, tab3 = st.tabs(["Analizar documento", "Comparar propuestas", "Historial"]) 

with tab1:
    st.subheader("Analizar documento via MCP PDF")
    ontology_json = st.text_area("Ontología (JSON opcional)")
    tipo = st.selectbox("Tipo de documento", ["pliego", "propuesta", "contrato"], index=1)
    ruc = st.text_input("RUC (opcional)")
    std_version = st.text_input("Versión estándar (opcional)")

    up = st.file_uploader("Subir PDF", type=["pdf"]) 
    if st.button("Analizar", disabled=not up):
        if up is None:
            st.error("Sube un PDF primero")
        else:
            data = up.read()
            with st.spinner("Extrayendo y analizando..."):
                try:
                    out = analyze_pdf_via_mcp(data, up.name, ruc=ruc or None, tipo=tipo, ontology_json=ontology_json or None, std_version=std_version or None)
                    st.success("Análisis listo")
                    st.markdown(out)
                    save_analysis(up.name, out)
                except Exception as e:
                    st.error(f"Error: {e}")

with tab2:
    st.subheader("Comparar propuestas via MCP PDF")
    ontology_json_c = st.text_area("Ontología (JSON opcional)", key="onto2")
    std_version_c = st.text_input("Versión estándar (opcional)", key="std2")

    colA, colB = st.columns(2)
    with colA:
        upA = st.file_uploader("Subir A (PDF)", type=["pdf"], key="A")
    with colB:
        upB = st.file_uploader("Subir B (PDF)", type=["pdf"], key="B")

    if st.button("Comparar", disabled=not (upA and upB)):
        if not (upA and upB):
            st.error("Sube ambos PDFs")
        else:
            with st.spinner("Extrayendo y comparando..."):
                try:
                    out = compare_pdfs_via_mcp(upA.read(), upA.name, upB.read(), upB.name, ontology_json=ontology_json_c or None, std_version=std_version_c or None)
                    st.success("Comparación lista")
                    st.markdown(out)
                    save_comparison(upA.name, upB.name, out)
                except Exception as e:
                    st.error(f"Error: {e}")

with tab3:
    st.subheader("Historial")
    st.write("Analyses")
    for id_, fn, res, created in list_analyses(20):
        with st.expander(f"#{id_} {fn} — {created}"):
            st.markdown(res)

    st.write("Comparisons")
    for id_, a, b, res, created in list_comparisons(20):
        with st.expander(f"#{id_} {a} vs {b} — {created}"):
            st.markdown(res)
