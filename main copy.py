import pandas as pd
import streamlit as st
from app.repository import companies
from app.components import dialogs
from pages import login
db = companies
company_dialog = dialogs.create_company_dialog
users_dialog = dialogs.create_user_dialog

st.set_page_config(
    page_title="SIGLO| Inicio",
)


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
   
if __name__ == "__main__":
    if "user" in st.session_state and st.session_state.user is not None:
        # Ya está loggeado → ir a la app directamente
        st.switch_page("pages/home.py")
    else:
        # No loggeado → mostrar menú de acceso
        pages = [
            st.Page(access, title="Inicio"),
            st.Page("pages/login.py", title="Inicio de Sesión"),
            st.Page("pages/register.py", title="Registro"),
        ]
        pg = st.navigation(pages, position="top")
        pg.run()