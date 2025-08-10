import streamlit as st

from src.config import settings
from src.controllers.agent_controller import analyze_pdf, compare_pdfs
from src.repository.db import save_analysis, list_analyses, save_comparison, list_comparisons

st.set_page_config(page_title="AI Bid Analyzer", layout="wide")

st.title("SIGLO — RAG interno + Ontología + API")

st.caption("Extracción PDF local (pypdf), sin servicios externos.")

with st.sidebar:
    st.header("Configuración")
    st.write(f"Modelo: {settings.OPENAI_MODEL}")
    st.write(f"Embeddings: {settings.EMBEDDING_MODEL}")
    st.write(f"Chroma dir: {settings.CHROMA_PERSIST_DIR}")
    st.write(f"API: http://{settings.API_HOST}:{settings.API_PORT}")


tab1, tab2, tab3, tab4 = st.tabs(["Analizar documento", "Comparar propuestas", "Licitaciones", "Historial"]) 
'''
with tab1:
    st.subheader("Analizar documento (PDF local)")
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
                    out = analyze_pdf(data, up.name, ruc=ruc or None, tipo=tipo, ontology_json=ontology_json or None, std_version=std_version or None)
                    st.success("Análisis listo")
                    st.markdown(out)
                    save_analysis(up.name, out)
                except Exception as e:
                    st.error(f"Error: {e}")'''

with tab1:
    import requests
    
    st.subheader("Analizar documento (PDF via API)")
    ontology_json = st.text_area("Ontología (JSON opcional)")
    tipo = st.selectbox("Tipo de documento", ["pliego", "propuesta", "contrato"], index=1)
    ruc = st.text_input("RUC (opcional)")
    std_version = st.text_input("Versión estándar (opcional)")

    up = st.file_uploader("Subir PDF", type=["pdf"])
    if st.button("Analizar", disabled=not up):
        if up is None:
            st.error("Sube un PDF primero")
        else:
            api_base = settings.API_BASE_URL or f"http://{settings.API_HOST}:{settings.API_PORT}"
            try:
                files = {"file": (up.name, up, "application/pdf")}
                data = {
                    "licitation_id": 1,  # Temporal, luego se asigna en backend
                    "company_id": 1      # Temporal, luego se asigna en backend
                }
                with st.spinner("Enviando a la API..."):
                    r = requests.post(f"{api_base}/proposals/analyze", files=files, data=data, timeout=60)
                    r.raise_for_status()
                    resp = r.json()
                    st.success("Análisis completado desde API")
                    st.write("Proposal ID:", resp.get("proposal_id"))
                    st.markdown("### Analysis")
                    st.markdown(resp.get("analysis", ""))
                    st.markdown("### Evaluation")
                    st.json(resp.get("evaluation", {}))
            except Exception as e:
                st.error(f"Error llamando a la API: {e}")

with tab2:
    st.subheader("Comparar propuestas (PDFs locales)")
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
                    out = compare_pdfs(upA.read(), upA.name, upB.read(), upB.name, ontology_json=ontology_json_c or None, std_version=std_version_c or None)
                    st.success("Comparación lista")
                    st.markdown(out)
                    save_comparison(upA.name, upB.name, out)
                except Exception as e:
                    st.error(f"Error: {e}")

with tab3:
    st.subheader("Licitaciones (vía API)")
    import requests
    api_base = settings.API_BASE_URL or f"http://{settings.API_HOST}:{settings.API_PORT}"

    with st.expander("Crear licitación"):
        entity = st.text_input("Entidad contratante")
        modality = st.text_input("Modalidad")
        code = st.text_input("Código")
        status = st.text_input("Estado")
        object_txt = st.text_area("Objeto")
        if st.button("Crear licitación"):
            try:
                payload = {
                    "entity": entity,
                    "modality": modality,
                    "code": code,
                    "status": status,
                    "object": object_txt,
                }
                r = requests.post(f"{api_base}/licitations", json=payload, timeout=20)
                st.success(r.json())
            except Exception as e:
                st.error(str(e))

    q = st.text_input("Buscar (q)")
    if st.button("Listar licitaciones"):
        try:
            params = {"q": q.strip()} if q.strip() else {}
            r = requests.get(f"{api_base}/licitations", params=params, timeout=20)
            data = r.json()
            for l in data:
                st.write(l)
        except Exception as e:
            st.error(str(e))

    st.divider()
    st.subheader("Ranking Top 5 (por licitación)")
    lic_for_rank = st.number_input("licitation_id", min_value=1, step=1)
    if st.button("Ver ranking"):
        try:
            r = requests.get(f"{api_base}/licitations/{int(lic_for_rank)}/ranking", timeout=20)
            st.write(r.json())
        except Exception as e:
            st.error(str(e))

with tab4:
    st.subheader("Historial")
    st.write("Analyses")
    for id_, fn, res, created in list_analyses(20):
        with st.expander(f"#{id_} {fn} — {created}"):
            st.markdown(res)

    st.write("Comparisons")
    for id_, a, b, res, created in list_comparisons(20):
        with st.expander(f"#{id_} {a} vs {b} — {created}"):
            st.markdown(res)
