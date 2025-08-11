
import json
import os
import pandas as pd
import streamlit as st
from app.components.charts import gantt_chart
from app.repository.companies import get_one_user, get_one_company_profile 

from app.repository import licitations

st.set_page_config(
    page_title="SIGLO| Ofertas",
)
def offers():
    st.title("Subir propuestas a licitación")

    # Input link o ID de licitación
    licitation_link = st.text_input("Ingresa el link o ID de tu licitación")

    licitation_data = None
    if licitation_link:
        # Aquí podrías parsear el ID si es parte de la URL
        # Ejemplo simple: extraer id del query param si está
        

        licitation_data = licitations.get_one_licitation_profiles({"reference_link": licitation_link})
        if licitation_data:
            st.success(f"Licitación encontrada: {licitation_data['entity']} - {licitation_data['code']}")
        else:
            st.error("No se encontró la licitación con ese ID.")
    

    # Si se encontró la licitación, mostrar uploader de zip
    if licitation_data:
        uploaded_file = st.file_uploader("Sube tu archivo ZIP con las propuestas", type=["zip"])

        if uploaded_file is not None:
            # Aquí podrías guardar el archivo en servidor, o procesarlo
            save_path = os.path.join("uploads", f"propuestas_lic_{licitation_data['id']}.zip")
            with open(save_path, "wb") as f:
                f.write(uploaded_file.getbuffer())
            st.success("Archivo subido correctamente")

            if st.button("Enviar propuestas"):
                # Aquí podrías guardar registro, enviar email, lo que necesites
                st.success("Propuestas enviadas con éxito")


if __name__ == "__main__":
    offers()
