import streamlit as st
import time
from app.repository import companies

db = companies

@st.dialog("Agregar Nueva Compañía")
def create_company_dialog():
    paged_users = db.list_users(fields=["id", "email"], filters={}, limit=100, page=1)
    users_list = paged_users.data if paged_users.data else []
    options = ["-- Seleccione un usuario --"] + [f"{u['email']} (ID: {u['id']})" for u in users_list]
    selection = st.selectbox("Usuario asociado", options)

    if selection == "-- Seleccione un usuario --":
        st.warning("Por favor, seleccione un usuario para continuar.")
        return 
    
    user_id = int(selection.split("ID: ")[1].rstrip(")"))

    ruc = st.text_input("RUC")
    social_reason = st.text_input("Razón Social")
    legal_situation = st.text_input("Situación Legal")
    constitution_date = st.date_input("Fecha Constitución")
    company_type = st.text_input("Tipo de Compañía")
    country = st.text_input("País")
    city = st.text_input("Ciudad")
    region = st.text_input("Región")
    province = st.text_input("Provincia")
    canton = st.text_input("Cantón")
    main_economic_activity = st.text_input("Actividad Económica Principal")
    suscripted_capital = st.number_input("Capital Suscripto", format="%.2f")
    supercias_compliant = st.checkbox("Cumple Supercias")
    sri_compliant = st.checkbox("Cumple SRI")

    if st.button("Agregar Compañía"):
        new_company = {
            "user_id": user_id if user_id != 0 else None,
            "ruc": ruc,
            "social_reason": social_reason,
            "legal_situation": legal_situation,
            "constitution_date": int(time.mktime(constitution_date.timetuple())),
            "company_type": company_type,
            "country": country,
            "city": city,
            "region": region,
            "province": province,
            "canton": canton,
            "main_economic_activity": main_economic_activity,
            "suscripted_capital": suscripted_capital,
            "supercias_compliant": 1 if supercias_compliant else 0,
            "sri_compliant": 1 if sri_compliant else 0,
        }
        created = db.create_company_profiles([new_company])
        if created:
            st.success(f"Compañía con ID {created[0]['id']} agregada.")
            st.rerun()
        else:
            st.error("Error al crear la compañía.")

@st.dialog("Crear Nuevo Usuario")
def create_user_dialog():
    email = st.text_input("Email")
    password = st.text_input("Contraseña", type="password")
    password_confirm = st.text_input("Confirmar Contraseña", type="password")

    if st.button("Crear Usuario"):
        if not email:
            st.warning("El email es obligatorio.")
            return
        if not password:
            st.warning("La contraseña es obligatoria.")
            return
        if password != password_confirm:
            st.warning("Las contraseñas no coinciden.")
            return
        
        new_user = {
            "email": email,
            "password": password #HASHEAR, ESTO ES UNA DEMO
          
        }
        
        created = db.create_users([new_user]) 
        if created:
            st.success(f"Usuario con ID {created[0]['id']} creado.")
            st.rerun()
        else:
            st.error("Error al crear el usuario.")