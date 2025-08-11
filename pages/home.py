import time
import pandas as pd
import streamlit as st
from app.repository import licitations

db = licitations
def create_test_licitacion():
    try:
        # Datos principales de la licitación (tabla licitation_profiles)
        licitation_profile_data = {
            "entity": "Entidad Pública Ejemplo",
            "modality": "Licitación Pública",
            "code": "LP-2025-001",
            "status": "Abierta",
            "object": "Compra de materiales de oficina",
            "reference_budget": 25000.0,
            "country": "Ecuador",
            "province": "Pichincha",
            "city": "Quito",
            "canton": "Quito",
            "address": "Av. Siempre Viva 742",
            "responsible_name": "Juan Pérez",
            "responsible_email": "juan.perez@entidad.gob.ec",
            "reference_link": "http://entidad.gob.ec/licitacion/LP-2025-001",
            # created_at y updated_at se asignan automáticamente en BD
        }

        # Crear perfil de licitación
        result_profile = db.create_licitation_profiles([licitation_profile_data])

        if not result_profile:
            st.error("Error al crear perfil de licitación")
            return

        licitation_id = result_profile[0]["id"]

        # Fechas de la licitación (tabla licitation_dates)
        now = int(time.time())
        dates_data = [
            {
                "licitation_id": licitation_id,
                "name": "Publicación",
                "start_date": now,
                "end_date": now + 7 * 86400,  # 7 días después
            },
            {
                "licitation_id": licitation_id,
                "name": "Recepción de Ofertas",
                "start_date": now + 8 * 86400,
                "end_date": now + 15 * 86400,
            }
        ]
        db.create_licitation_dates(dates_data)

        # Productos solicitados (tabla licitation_products)
        products_data = [
            {
                "licitation_id": licitation_id,
                "name": "Papel A4",
                "product_code": "PA4-01",
                "description": "Papel para impresión tamaño A4",
                "measure_unit": "resmas",
                "amount": 100,
            },
            {
                "licitation_id": licitation_id,
                "name": "Toners de impresora",
                "product_code": "TON-02",
                "description": "Toners para impresoras láser modelo X",
                "measure_unit": "unidades",
                "amount": 10,
            }
        ]
        db.create_licitation_products(products_data)

        # Requisitos (tabla licitation_requirements)
        requirements_data = [
            {
                "licitation_id": licitation_id,
                "name": "Garantía de Cumplimiento",
                "description": "Garantía bancaria o póliza de seguro",
                "type": "Garantía",
            },
            {
                "licitation_id": licitation_id,
                "name": "Experiencia previa",
                "description": "Mínimo 3 años en licitaciones similares",
                "type": "Experiencia",
            }
        ]
        db.create_licitation_requirements(requirements_data)

        st.success(f"Licitación creada con ID {licitation_id}")

    except Exception as e:
        st.error(f"Error al crear licitación de prueba: {e}")

st.set_page_config(
    page_title="SIGLO| Listado",
)


def home():
    st.title("Listado de Licitaciones")
    if "user_role" not in st.session_state or st.session_state.user_role is None:
        st.rerun()
    if "user" not in st.session_state or st.session_state.user is None:
        st.rerun()
    
    if st.button("TEST: Crear Licitación de prueba"):
        create_test_licitacion()
    result = db.list_licitation_profiles(fields=["*"], filters={}, limit=100, page=1)
    licitaciones = result.data if result else []

    if licitaciones:
        df = pd.DataFrame(licitaciones)
        df["updated_at"] = pd.to_datetime(df["updated_at"], unit='s')

        # Encabezados
        headers = ["Ver detalle", "Entidad", "Modalidad", "Código", "Estado", "Actualizado"]
        cols = st.columns([3, 4, 3, 3, 3, 3])

        for col, header in zip(cols, headers):
            col.write(f"**{header}**")

        # Filas
        for _, row in df.iterrows():
            cols = st.columns([3, 4, 3, 3, 3, 3])

            with cols[0]:
                if st.button("Ver Detalle", key=row["id"]):
                    st.session_state.licitation_id = row["id"]
                    st.switch_page("pages/licitation_detail.py")
            with cols[1]:
                st.write(row["entity"])
            with cols[2]:
                st.write(row["modality"])
            with cols[3]:
                st.write(row["code"])
            with cols[4]:
                st.write(row["status"])
            with cols[5]:
                st.write(row["updated_at"].strftime("%Y-%m-%d"))
        # st.dataframe(df)
    else:
        st.info("No hay licitaciones registradas.")


if __name__ == "__main__":
    home()