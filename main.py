import json
import streamlit as st
import os
import zipfile
from app.repository import companies
from pages.login import login_view
from pages.register import register
db = companies
# Inicializar estado
zip_path = "app.zip"
if os.path.exists(zip_path):
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(".")
if "user_role" not in st.session_state:
    st.session_state.user_role = None
# if "user_email" not in st.session_state:
#     st.session_state.user_email = None
# if "user" not in st.session_state:
#     st.session_state.user = None

ROLES = [None, "licitador", "oferente"]

# Páginas comunes
login = login_view


logout_page = st.Page("pages/access.py", title="Cerrar sesión", icon=":material/logout:")

licitador_pages = [
    st.Page("pages/offers.py", title="Oferta", default=(st.session_state.user_role=="licitador")),
    
    st.Page("pages/home.py", title="Licitaciones"),
    st.Page("pages/licitation_detail.py", title="Lic Detalle"),
]
oferente_pages = [
    
    st.Page("pages/home.py", title="Licitaciones", default=(st.session_state.user_role=="oferente")),
    st.Page("pages/licitation_detail.py", title="Lic Detalle"),
]

page_dict = {}

def access():
    st.title("SIGLO")
    if "user_role" not in st.session_state:
        st.session_state.user_role = None
    with st.expander("Acceso", expanded=True):
        if st.button("Acceder como Licitador"):
            st.session_state.user_role = "licitador"
            st.switch_page("pages/login.py")
        if st.button("Acceder como Oferente"):
            st.session_state.user_role = "oferente"
            st.switch_page("pages/login.py")

if st.session_state.user_role in ["licitador"] and "user" in st.session_state and st.session_state["user"] is not None:
    page_dict["Licitador"] = licitador_pages
if st.session_state.user_role in ["oferente"] and "user" in st.session_state and st.session_state["user"] is not None:
    page_dict["Oferente"] = oferente_pages


if page_dict:  

    if "user" not in st.session_state or st.session_state["user"] is None:
        pass

    else:
        # st.sidebar.write(st.session_state.user_email if "user_email" in st.session_state else "")

        user_id = json.loads(st.session_state.user)["id"]
        comps = db.list_company_profiles(["*"], {"user_id": user_id})
        if comps.data and len(comps.data) > 0:
            st.session_state.ruc = f"{comps.data[0]['ruc']} - {comps.data[0]['social_reason']}"
        else:
            st.session_state.ruc = ""
        
        st.sidebar.selectbox(
            "Compañía",
            list(f"{c['ruc']} - {c['social_reason']}" for c in comps.data) if list(comps.data) else [],
            key="ruc"
        )

    pg = st.navigation(page_dict)
    
else:  
    pg = st.navigation([
        st.Page(access, title="Inicio"),
        st.Page("pages/login.py", title="Inicio de Sesión"),
        st.Page("pages/register.py", title="Registro")
    ], position="top")

pg.run()
