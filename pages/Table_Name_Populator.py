import streamlit as st

from tool_gui import render_tool_gui

st.set_page_config(page_title="Table Name Populator | Psychometrics Hub", page_icon="🧠")
render_tool_gui(
    "Table Name Populator",
    "Apply consistent, governed naming conventions to psychometrics data tables.",
)
