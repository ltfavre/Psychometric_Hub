import streamlit as st

st.set_page_config(page_title="Versioning | Psychometrics Hub", page_icon="🧠", layout="wide")

st.title("Versioning")
st.write(
    "Maintain an auditable record of data, configuration, and release changes across psychometrics work."
)

st.info("Proof of concept: this area will expose release lineage, approvals, and change history.")
st.page_link("streamlit_app.py", label="Back to Home", icon="←")
