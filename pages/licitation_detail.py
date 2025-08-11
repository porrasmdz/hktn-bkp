
import json
import streamlit as st
from app.repository.companies import get_one_user, get_one_company_profile 



st.set_page_config(
    page_title="SIGLO| Detalle",
)


def detail():
    if st.session_state.ruc is not None:
        ruc = st.session_state.ruc.split("-")[0].strip()
        
        
        comp = get_one_company_profile({"ruc": ruc})

        user = get_one_user({"id": comp["user_id"]})
        st.session_state.user_email = user["email"]
        st.session_state.user = json.dumps(user)
    st.title(f"Detalle de Licitación {st.session_state.licitation_id if "licitation_id" in st.session_state else 0 }  {st.session_state.ruc }")
   
    st.write("THIS IS DETAIl")  
    if st.button("generar_contrato"):
        st.success("Contrato generado correctamente.")
        
    if st.button("validar_contrato"):
        st.success("Contrato validado correctamente.")

   

if __name__ == "__main__":
    detail()