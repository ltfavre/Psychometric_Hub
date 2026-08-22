import streamlit as st

from tool_gui import render_tool_gui

st.set_page_config(page_title="Handsmoothing Engine | Psychometrics Hub", page_icon="🧠")
render_tool_gui(
    "Handsmoothing Engine",
    "Apply documented smoothing rules through a consistent, reviewable workflow.",
)
