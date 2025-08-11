import pandas as pd
import streamlit as st
from app.repository import companies
from app.components import dialogs

db = companies
company_dialog = dialogs.create_company_dialog
users_dialog = dialogs.create_user_dialog

st.set_page_config(
    page_title="SIGLO| Inicio",
)

def main():
    st.title("Compañías")

    paged_companies = db.list_company_profiles(fields=["*"], filters={}, limit=100, page=1)
    companies = paged_companies.data

    if companies:
        df = pd.DataFrame(companies)
        columns_to_show = ["id", "ruc", "social_reason"]
        df = df[columns_to_show]
        st.dataframe(df)
    else:
        st.write("No hay compañías registradas.")

    if st.button("Agregar Nueva Compañía"):
        company_dialog()
    if st.button("Agregar Nuevo Usuario"):
        users_dialog()
def access():
    st.title("SIGLO | Acceso")

    if "user_role" not in st.session_state:
        st.session_state.user_role = None

    with st.expander("Acceso", expanded=True):
        if st.button("Acceder como Licitador"):
            st.session_state.user_role = "licitador"
            st.rerun()  
        if st.button("Acceder como Oferente"):
            st.session_state.user_role = "oferente"
            st.rerun()  

   
    if st.session_state.user_role:
        st.success(f"Has seleccionado: {st.session_state.user_role}")
        st.write(f"Redirigiendo a la página de login para {st.session_state.user_role}...")
        

if __name__ == "__main__":
    access()