
import streamlit as st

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
    access()

