import pandas as pd
import streamlit as st
from app.repository import companies
from app.components import dialogs
from pages import login
db = companies
company_dialog = dialogs.create_company_dialog
users_dialog = dialogs.create_user_dialog

st.set_page_config(
    page_title="SIGLO| Inicio",
)


def home():
    st.title("SIGLO")

    if "user_role" not in st.session_state or st.session_state.user_role is None:
        st.switch_page("main.py")

    st.write("HELLO WORLD")
   

if __name__ == "__main__":
    pages = [
        st.Page(home, title="Inicio"),
    ]
    pg = st.navigation(pages)
    pg.run()