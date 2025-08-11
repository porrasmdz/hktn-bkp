
import json
import streamlit as st
from app.repository import companies, scraping_data
from app.components import dialogs
from pages import login

db = companies
scraping_db = scraping_data
def create_scraping_company():
    try:
        json_input = st.text_area(
            "Datos de la compañía (JSON)", 
           value=json.dumps({
                "ruc": "1790012345001",
                "social_reason": "Mi Empresa Ejemplo S.A.",
                "legal_situation": "ACTIVA",
                "constitution_date": 1672531200,  # timestamp UNIX
                "company_type": "SOCIEDAD ANÓNIMA",
                "country": "Ecuador",
                "city": "Quito",
                "region": "Sierra",
                "province": "Pichincha",
                "canton": "Quito",
                "main_economic_activity": "Comercio al por mayor",
                "suscripted_capital": 100000.00,
                "supercias_compliant": 1,
                "sri_compliant": 1
            }, indent=4),
            height=300
        )
        company_data = {
            "ruc": "1790012345001",
            "data": json_input
        }

        result = scraping_data.create_SUPERCIAS_scraping_data([company_data])

        if result:
            st.success(f"Compañía creada con ID {result[0]['id']}")
        else:
            st.error("No se pudo crear la compañía.")
    
    except json.JSONDecodeError:
        st.error("El texto ingresado no es un JSON válido.")


#agg funcion para buscar en bases scraping o en company profile

def register():
    st.title("Registrarse")
    if st.button("TEST: Crear Compañía en Scraping Data"):
        create_scraping_company()
    not_ruc = True
    if not_ruc:
        st.info("Para ingresar al sistema necesitamos validar su ruc")
       
    ruc = st.text_input("RUC")
    company_found = None

    if st.button("Validar RUC"):
        if not ruc:
            st.warning("El RUC es obligatorio.")
        else:
            not_ruc = False
            result = scraping_db.list_SUPERCIAS_scraping_data(
                fields=["*"], 
                filters={"ruc": ruc}, 
                limit=1, 
                page=1
            )
            if result.data:
                company_found = result.data[0]
                company_data = json.loads(company_found["data"])
                
                st.success(f"Empresa encontrada: {company_found['ruc']} - {company_data["social_reason"]}")
                st.session_state.company_found = company_found
            else:
                st.error("No se encontró ninguna empresa con ese RUC.")

   
    if "company_found" in st.session_state:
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
                "password": password  # En producción: hashear
            }
            created_users = db.create_users([new_user])

            if not created_users:
                st.error("Error al crear el usuario.")
                return

            user_id = created_users[0]["id"]

            # 2️⃣ Crear company_profile usando datos del scraping
            cd = st.session_state.company_found
            ruc = cd["ruc"]
            cd = json.loads(cd["data"])
            new_company_profile = {
                "user_id": user_id,
                "ruc": ruc,
                "social_reason": cd.get("social_reason", ""),
                "legal_situation": cd.get("legal_situation", ""),
                "constitution_date": cd.get("constitution_date", None),
                "company_type": cd.get("company_type", ""),
                "country": cd.get("country", ""),
                "city": cd.get("city", ""),
                "region": cd.get("region", ""),
                "province": cd.get("province", ""),
                "canton": cd.get("canton", ""),
                "main_economic_activity": cd.get("main_economic_activity", ""),
                "suscripted_capital": cd.get("suscripted_capital", 0),
                "supercias_compliant": cd.get("supercias_compliant", 0),
                "sri_compliant": cd.get("sri_compliant", 0)
            }
            created_profile = db.create_company_profiles([new_company_profile])

            if created_profile:
                st.success(f"Usuario creado con ID {user_id} y perfil de compañía creado con ID {created_profile[0]['id']}")
                st.switch_page("pages/login.py")
            else:
                st.error("Usuario creado, pero error al crear el perfil de compañía.")
if __name__ == "__main__":
    register()
