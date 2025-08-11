
import json
import pandas as pd
import streamlit as st
from app.components.charts import gantt_chart
from app.repository.companies import get_one_user, get_one_company_profile 

from app.repository import licitations, companies

st.set_page_config(
    page_title="SIGLO| Detalle",
)

def _format_unix_cols(df: pd.DataFrame, cols: list):
    for c in cols:
        if c in df.columns:
            # proteger contra nulos
            df[c] = pd.to_datetime(df[c].fillna(0).astype(int), unit="s", errors="coerce")
    return df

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
        st.dataframe(df_products[['product_code', 'name', 'description', 'measure_unit','amount']])
    else:
        st.info("No hay productos registrados.")

    st.subheader("Requisitos")
    if requirements:
        df_reqs = pd.DataFrame(requirements)
        _format_unix_cols(df_reqs, ["created_at", "updated_at"])

        # Filtrar por tipo
        df_legal = df_reqs[df_reqs["type"] == "legal"]
        df_economic = df_reqs[df_reqs["type"] == "economic"]
        df_technic = df_reqs#[df_reqs["type"] == "technic"]
        # df_other = df_reqs[~df_reqs["type"].isin(["legal", "economic", "technic"])]

        col1, col2, col3 = st.columns(3)
        df_cols = ['name']

        with col1:
            st.markdown("**Legales**")
            st.dataframe(df_legal[df_cols] if not df_legal.empty else pd.DataFrame(columns=df_reqs[df_cols].columns))

        with col2:
            st.markdown("**Económicos**")
            st.dataframe(df_economic[df_cols] if not df_economic.empty else pd.DataFrame(columns=df_reqs[df_cols].columns))

        with col3:
            st.markdown("**Técnicos**")
            st.dataframe(df_technic[df_cols] if not df_technic.empty else pd.DataFrame(columns=df_reqs[df_cols].columns))

      

    else:
        st.info("No hay requisitos registrados.")


    st.subheader("Archivos")
    if files:
        df_files = pd.DataFrame(files)
        st.dataframe(df_files)

    else:
        st.info("No hay archivos adjuntos.")


    st.subheader("Guía Para Crear Contrato")

    
    if st.button("Contrato Guiado"):
        creating_contract = True
        st.success("Contrato (simulado) generado correctamente.")


        
    st.subheader("Validar Contrato")
    uploaded_file = st.file_uploader("Subir contrato", type=["pdf", "docx"])
    if uploaded_file is not None:
        validating_contract = True
        st.subheader("Checklist de Tareas")
        st.subheader("Riesgos encontrados")
            
            # st.success("Contrato (simulado) validado correctamente.")

if __name__ == "__main__":
    detail()

# if __name__ == "__main__":
#     detail()