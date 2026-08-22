import streamlit as st

st.set_page_config(
    page_title="Suggestion Box | Psychometrics Hub",
    page_icon="🧠",
    layout="wide",
)

st.title("Suggestion Box")
st.write(
    "Capture ideas that improve the team's workflow efficiency, data governance, and auditability."
)

st.info("Proof of concept: suggestions will be stored and routed for review once the team backlog is connected.")

st.page_link("streamlit_app.py", label="Back to Home", icon="←")
