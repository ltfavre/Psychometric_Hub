import streamlit as st

from tool_gui import render_tool_gui

st.set_page_config(page_title="Code Translator | Psychometrics Hub", page_icon="🧠")
render_tool_gui(
    "Code Translator",
    "Convert approved code and rules between formats while preserving traceability.",
)
