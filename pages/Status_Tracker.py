import streamlit as st

st.set_page_config(
    page_title="Status Tracker | Psychometrics Hub",
    page_icon="🧠",
    layout="wide",
)

st.title("Status Tracker")
st.write(
    "Track psychometrics work from intake to release, with clear ownership, status, and delivery visibility."
)

st.info("Proof of concept: this area will provide a single operational view of active work and blockers.")
st.page_link("streamlit_app.py", label="Back to Home", icon="←")
