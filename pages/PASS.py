import streamlit as st

st.set_page_config(page_title="PASS | Psychometrics Hub", page_icon="🧠", layout="wide")

st.title("PASS")
st.write("A shared workspace for the PASS process, supporting resources, and team coordination.")

st.info("Proof of concept: this area will consolidate PASS-specific guidance, records, and workflow status.")
st.page_link("streamlit_app.py", label="Back to Home", icon="←")
