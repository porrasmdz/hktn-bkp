import streamlit as st

def login_view():
    st.title("SIGLO | Login")

    with st.form("login_form"):
        user_email = st.text_input("Correo electrónico")
        password = st.text_input("Contraseña", type="password")
        submitted = st.form_submit_button("Ingresar")

    if submitted:
        if user_email and password: #VALIDAR CON BD
            st.success(f"Bienvenido, {user_email}!")
            st.session_state["logged_in"] = True
            st.session_state["user_email"] = user_email
        else:
            st.error("Por favor ingrese usuario y contraseña válidos.")

    if st.button("Registrarse"):
        st.info("Redirigiendo a registro... (implementar redirección)")

if __name__ == "__main__":
    login_view()
