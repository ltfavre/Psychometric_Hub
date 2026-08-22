import streamlit as st

from tool_gui import render_tool_gui

st.set_page_config(page_title="Table Shell Generator | Psychometrics Hub", page_icon="🧠")
render_tool_gui(
    "Table Shell Generator",
    "Generate a controlled table structure from approved psychometrics templates.",
)
