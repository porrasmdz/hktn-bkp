import pandas as pd
import streamlit as st
from app.repository import companies
from app.components import dialogs

db = companies
company_dialog = dialogs.create_company_dialog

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

if __name__ == "__main__":
    main()