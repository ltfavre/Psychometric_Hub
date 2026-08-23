import streamlit as st

st.set_page_config(page_title="Catalogs | Psychometrics Hub", page_icon="🧠", layout="wide")

st.title("Catalogs")
st.write(
    "A controlled source of truth for approved assessment assets, documentation, and data resources."
)

st.info("Proof of concept: this area will surface searchable, approved catalog records with ownership and audit context.")
st.page_link("streamlit_app.py", label="Back to Home", icon="←")
