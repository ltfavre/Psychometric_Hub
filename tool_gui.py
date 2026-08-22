import streamlit as st


def render_tool_gui(title: str, description: str) -> None:
    st.markdown(
        """
        <style>
            .stApp { background: #fbfaf7; color: #1f1a44; }
            #MainMenu, footer, header { visibility: hidden; }
            .block-container { max-width: 70rem; padding-top: 2rem; }
        </style>
        """,
        unsafe_allow_html=True,
    )
    st.title(title)
    st.write(description)
    st.info(
        "Proof of concept: this page will host the controlled interface, input validation, and audit trail for this workflow."
    )
    st.page_link("pages/Toolbox.py", label="Back to Toolbox", icon="←")
