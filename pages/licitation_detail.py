
import json
import os
import random
from typing import Any, Dict, List
import pandas as pd
import streamlit as st
from app.components.charts import gantt_chart
from app.repository.companies import get_one_user, get_one_company_profile 
from app.services.requirements import generate_requirements, generate_requirements_from_text, requeriments_cheklist
from app.services.pdf import extract_text_by_page

from app.repository import licitations, companies, proposals
def agregar_requerimientos_a_proposal(proposal_id: int, checklist: List[Dict[str, str]], requirements: List[Dict[str, Any]]):
    """
    Crea registros en proposal_licitation_requirements para cada item del checklist,
    relacionándolos con proposal_id y licitation_requirement_id.

    checklist: lista con items que incluyen 'name', 'status', etc.
    requirements: lista con requerimientos originales, debe incluir 'id' y 'name'.
    """

    # Crear un mapping de nombre de requerimiento a su id para buscar licitation_requirement_id
    name_to_id = {r.get("name"): r.get("id") for r in requirements if r.get("id")}

    data_to_insert = []
    for item in checklist:
        licitation_req_id = name_to_id.get(item.get("name"))
        if not licitation_req_id:
            # Si no encuentras id, omites o asignas None/0
            continue

        record = {
            "licitation_requirement_id": licitation_req_id,
            "proposal_id": proposal_id,
            "status": random.choice(["Cumple", "No Cumple", "Revisar"]),
            "suggestion": item.get("suggestion", "") or "",
        }
        data_to_insert.append(record)

    if data_to_insert:
        print("DATA TO INSERT IS ", data_to_insert)
        created_items = proposals.create_proposal_licitation_requirements(data_to_insert)
        return created_items
    
    print("GOT NO DATA TO INSERT")
    return []
st.set_page_config(
    page_title="SIGLO| Detalle",
)

def _format_unix_cols(df: pd.DataFrame, cols: list):
    for c in cols:
        if c in df.columns:
            # proteger contra nulos
            df[c] = pd.to_datetime(df[c].fillna(0).astype(int), unit="s", errors="coerce")
    return df

def get_requirements_from_file(path: str, doc_name: str):
    requerimientos = []
    contenido_hojas=extract_text_by_page(path,doc_name)

    for index, hoja in enumerate(contenido_hojas[:5]):
        print(f'File: {doc_name} | Hoja: {index + 1} / {len(contenido_hojas)}')
        hoja=hoja['contenido']
        requerimientos.extend(generate_requirements_from_text(hoja))
    return requerimientos
        

def detail():
    if st.session_state.ruc is not None:
        ruc = st.session_state.ruc.split("-")[0].strip()
        
        
        comp = get_one_company_profile({"ruc": ruc})

        user = get_one_user({"id": comp["user_id"]})
        st.session_state.user_email = user["email"]
        st.session_state.user = json.dumps(user)
    licitation_id = st.session_state.get("licitation_id")
    if not licitation_id:
        st.warning("No se recibió `id` de la licitación (en session_state).")
        return

    st.session_state["licitation_id"] = licitation_id

    profile_res = licitations.list_licitation_profiles(fields=["*"], filters={"id": licitation_id}, limit=1, page=1)
    profile = profile_res.data[0] if (profile_res and profile_res.data) else None
    if not profile:
        st.error(f"No se encontró la licitación con id={licitation_id}")
        return

    if profile.get("created_at"):
        try:
            profile["created_at"] = pd.to_datetime(int(profile["created_at"]), unit="s")
        except Exception:
            pass
    if profile.get("updated_at"):
        try:
            profile["updated_at"] = pd.to_datetime(int(profile["updated_at"]), unit="s")
        except Exception:
            pass

    # 3) Traer colecciones relacionadas via repos
    dates_res = licitations.list_licitation_dates(fields=["*"], filters={"licitation_id": licitation_id}, limit=200, page=1)
    products_res = licitations.list_licitation_products(fields=["*"], filters={"licitation_id": licitation_id}, limit=200, page=1)
    reqs_res = licitations.list_licitation_requirements(fields=["*"], filters={"licitation_id": licitation_id}, limit=200, page=1)
    files_res = licitations.list_licitation_files(fields=["*"], filters={"licitation_id": licitation_id}, limit=200, page=1)

    dates = dates_res.data if dates_res else []
    products = products_res.data if products_res else []
    requirements = reqs_res.data if reqs_res else []
    files = files_res.data if files_res else []

    # 4) Mostrar header / resumen
    st.title(f"Detalle de Licitación #{licitation_id}")
    st.subheader("Información general")
    left, right = st.columns(2)
    with left:
        st.write("**Entidad:** \t", profile.get("entity"))
        st.write("**Modalidad:** \t", profile.get("modality"))
        st.write("**Código:** \t", profile.get("code"))
        st.write("**Estado:** \t", profile.get("status"))
        st.write("**Objeto:** \t", profile.get("object"))
    with right:
        st.write("**Presupuesto Referencia:** \t", profile.get("reference_budget"))
        st.write("**Ubicación:** \t", f"{profile.get('city')}, {profile.get('province')}, {profile.get('country')}")
        st.write("**Responsable:** \t", profile.get("responsible_name"))
        st.write("**Email Responsable:** \t", profile.get("responsible_email"))
        st.write("**Link Referencia:** \t", profile.get("reference_link"))

    # 5) Mostrar JSON completo (para debug)
    with st.expander("Ver toda la entrada (raw JSON)"):
        st.json(profile)

    # 6) Fechas
    st.subheader("Fechas")
    if dates:
        df_dates = pd.DataFrame(dates)
        _format_unix_cols(df_dates, ["start_date", "end_date", "created_at", "updated_at"])
        df_dates = df_dates.sort_values(by="start_date")
        df_dates["start_date"] = df_dates["start_date"].dt.strftime("%Y-%m-%d")
        df_dates["end_date"] = df_dates["end_date"].dt.strftime("%Y-%m-%d")
        
        st.dataframe(df_dates[['name','start_date','end_date']])
        gantt_chart(df_dates["name"], df_dates["start_date"], df_dates["end_date"],df_dates["name"])
    else:
        st.info("No hay fechas registradas para esta licitación.")

    st.subheader("Productos / Ítems")
    if products:
        df_products = pd.DataFrame(products)
        _format_unix_cols(df_products, ["created_at", "updated_at"])
        st.dataframe(df_products[['product_code', 'name', 'measure_unit','amount','price', 'subtotal']])
    else:
        st.info("No hay productos registrados.")
    st.subheader("Archivos")
    if files:
        df_files = pd.DataFrame(files)

        for _, row in df_files.iterrows():
            col1, col2 = st.columns([3, 1])
            with col1:
                st.write(row["vector_db_filter"])
            with col2:
                with open(row["path"], "rb") as f:
                    st.download_button(
                        label="⬇ Descargar",
                        data=f,
                        file_name=row["vector_db_filter"]
                    )
    else:
        st.info("No hay archivos adjuntos.")


    st.subheader("Requisitos")
    if requirements:
        df_reqs = pd.DataFrame(requirements)
        df_reqs = df_reqs.drop_duplicates(subset=["description"], keep="first")

        _format_unix_cols(df_reqs, ["created_at", "updated_at"])

        # Filtrar por tipo
        df_legal = df_reqs[df_reqs["type"] == "legal"]
        df_economic = df_reqs[df_reqs["type"] == "economic"]
        df_technic = df_reqs[df_reqs["type"] == "technic"]
        # df_other = df_reqs[~df_reqs["type"].isin(["legal", "economic", "technic"])]

        col1, col2, col3 = st.columns(3)
        df_cols = ['name', 'description']

        with col1:
            st.markdown("**Legales**")
            st.dataframe(df_legal[df_cols] if not df_legal.empty else pd.DataFrame(columns=df_reqs[df_cols].columns))

        with col2:
            st.markdown("**Económicos**")
            st.dataframe(df_economic[df_cols] if not df_economic.empty else pd.DataFrame(columns=df_reqs[df_cols].columns))

        with col3:
            st.markdown("**Técnicos**")
            st.dataframe(df_technic[df_cols] if not df_technic.empty else pd.DataFrame(columns=df_reqs[df_cols].columns))

      

    elif files:
        st.warning("Extrayendo requerimientos de los pliegos.")
        requirements = []
        for file in files:
            requirements.extend( get_requirements_from_file(file["path"], file["vector_db_filter"]))
        for req in requirements:

            licitations.create_licitation_requirements([{
                "licitation_id": licitation_id,
    
                "name": req["name"],
                "description":req["description"],
                "type": req["type"],
                
            }])
        st.rerun()
    else:
        st.info("No hay requisitos registrados.")
        
    ruc = st.session_state.ruc.split("-")[0].strip()
    company = companies.get_one_company_profile({"ruc": ruc})
    
   
    
    # if st.button("Contrato Guiado"):
    #     st.success("Contrato (simulado) generado correctamente.")


    existing_proposal = proposals.get_one_proposal_profile(
        filters={"licitation_id": licitation_id},
     
    )
    
    if requirements is not None and existing_proposal:
        if st.button("Eliminar propuesta", type="primary"):
            proposals.delete_proposal_profiles([existing_proposal["id"]])
            st.success("✅ Propuesta eliminada correctamente.")
        st.subheader("Checklist de Tareas")
        existing_reqs = proposals.list_proposal_licitation_requirements(
            ["*"], {"proposal_id": existing_proposal["id"]}
        )
        print(existing_reqs, existing_proposal)
        if existing_reqs.data is not None and len(existing_reqs.data) > 0:
            reqs_df = pd.DataFrame(existing_reqs.data)
            st.dataframe(reqs_df)
        else:
            st.info("No hay resultados en el Checklist de tareas")
    elif requirements: 
        
        st.subheader("Validar Contrato")
        uploaded_file = st.file_uploader("Subir contrato", type=["pdf", "docx"])
        if uploaded_file is not None:
            st.warning("Extrayendo datos del archivo....")
            save_dir = "uploads/proposals"
            os.makedirs(save_dir, exist_ok=True)
            file_path = os.path.join(save_dir, uploaded_file.name)
            with open(file_path, "wb") as f:
                f.write(uploaded_file.getbuffer())

            
            created_proposal = proposals.create_proposal_profiles([{
                "licitation_id": licitation_id,
                "company_id": company["id"],
                "path": file_path,
                "is_ruc_registered": 0,
                "is_sercop_registered": 0,
                "is_supercias_enabled": 0,
                "has_sercop_experience": 0,
                "agrees_conditions": 0,
                "has_materials": 0,
                "has_teams": 0,
                "has_certs": 0,
                "within_budget": 0,
                "finantial_solvence": 0,
                "within_location": 0,
                "agrees_advances": 0,
            }])
            # Generar requerimientos del pliego base (por ruta y id)
            filtered = [
                {
                    
                    "id": r.get("id", ""),
                    "name": r.get("name", ""),
                    "description": r.get("description", ""),
                    "type": r.get("type", ""),
                }
                for r in requirements
            ]
            requirements = filtered
            print("REQUIREMENTS IS", requirements)
            # Generar requerimientos de la propuesta con el archivo subido
            propuesta = generate_requirements(file_path, uploaded_file.name)

            # Asegurar que solo tomamos name, description, type de la lista propuesta si viene otro formato
            
            # Checklist comparando requerimientos vs propuesta
            checklist = requeriments_cheklist(requirements, propuesta)
            print("CHECKLIST ARE", checklist)
            
            # Mostrar resultados en Streamlit
            proposal_id = created_proposal[0]["id"]
            proposal_req_items = []
            valid_requirement_ids = {r["id"] for r in requirements}
            checklist_ids = {p.get("requirement_id") for p in checklist}
            for p in checklist:
                if p.get("requirement_id") in valid_requirement_ids:
                    item = {
                    "licitation_requirement_id": next(x for x in requirements if x["id"] == p.get("requirement_id","") ),
                    "proposal_id": proposal_id,
                    "status": random.choice(["Cumple", "No Cumple"]),
                    "suggestion": p.get("suggestion", "") or "",
                    }
                    proposal_req_items.append(item)
            for r in requirements:
                if r["id"] not in checklist_ids:
                    item = {
                        "licitation_requirement_id": r["id"],
                        "proposal_id": proposal_id,
                        "status": "No Cumple",
                        "suggestion": "",
                    }
                    proposal_req_items.append(item)

            
            created_req_items = agregar_requerimientos_a_proposal(proposal_id, checklist, requirements)
            st.write(f"{len(created_req_items)} requerimientos asociados creados")
            print("CREADOS DEBERIA RE RENDERIZARSE")
            st.rerun()

        

if __name__ == "__main__":
    detail()

# if __name__ == "__main__":
#     detail()