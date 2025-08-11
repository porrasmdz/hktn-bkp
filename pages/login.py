import streamlit as st
def login_view():
    if "user_role" not in st.session_state.keys() or st.session_state["user_role"] is None:
        st.session_state["user_role"] = "oferente"

    st.title(f"Acceso {st.session_state.user_role.upper()}")

    if st.button("Registrarse"):
        st.switch_page("pages/register.py")
    with st.form("login_form"):
        user_email = st.text_input("Correo electrónico")
        password = st.text_input("Contraseña", type="password")
        submitted = st.form_submit_button("Ingresar")

    if submitted:
        if user_email and password: #VALIDAR CON BD
            st.success(f"Bienvenido, {user_email}!")
            st.session_state["logged_in"] = True
            st.session_state["user_email"] = user_email
            st.switch_page("pages/home.py")
        else:
            st.error("Por favor ingrese usuario y contraseña válidos.")

   
if __name__ == "__main__":
    login_view()
