import streamlit as st

from tool_gui import render_tool_gui

st.set_page_config(page_title="Table Data Populator | Psychometrics Hub", page_icon="🧠")
render_tool_gui(
    "Table Data Populator",
    "Populate approved tables with validated data for downstream psychometrics workflows.",
)
