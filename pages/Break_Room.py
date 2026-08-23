import streamlit as st

st.set_page_config(page_title="Break Room | Psychometrics Hub", page_icon="🧠", layout="wide")

st.title("Break Room")
st.write("A dedicated team space for informal updates, connection, and community.")

st.info("Proof of concept: this area will support lightweight team communication outside operational workflows.")
st.page_link("streamlit_app.py", label="Back to Home", icon="←")
