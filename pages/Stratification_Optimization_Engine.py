import streamlit as st

from tool_gui import render_tool_gui

st.set_page_config(
    page_title="Stratification Optimization Engine | Psychometrics Hub",
    page_icon="🧠",
)
render_tool_gui(
    "Stratification Optimization Engine",
    "Run a transparent stratification optimization workflow with traceable inputs and outputs.",
)
