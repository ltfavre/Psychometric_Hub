import streamlit as st

st.set_page_config(page_title="Toolbox | Psychometrics Hub", page_icon="🧠", layout="wide")

st.markdown(
    """
    <style>
        @import url("https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap");
        .stApp { background: #fbfaf7; color: #1f1a44; font-family: "DM Sans", sans-serif; }
        #MainMenu, footer, header { visibility: hidden; }
        .block-container { max-width: 76rem; padding: 2rem 2.5rem 3.5rem; }
        .eyebrow { color: #2636b8; font-size: .78rem; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; }
        h1 { font-family: "Space Grotesk", sans-serif; font-size: 3.5rem !important; letter-spacing: -.06em; }
        .intro { color: #59557a; font-size: 1.15rem; max-width: 38rem; }
        .tool-link { color: inherit; display: block; text-decoration: none; }
        .tool-card { background: #e8e7ff; border-radius: 1.25rem; min-height: 13rem; padding: 1.5rem; transition: transform .2s ease, box-shadow .2s ease; }
        .tool-link:hover .tool-card { box-shadow: 0 12px 26px rgba(31, 26, 68, .16); transform: translateY(-.35rem); }
        .tool-card.mint { background: #e7f4f2; }
        .tool-card.peach { background: #ffe7d8; }
        .tool-icon { align-items: center; background: #ffd64d; border-radius: 50%; display: flex; font-size: 1.2rem; height: 2.6rem; justify-content: center; width: 2.6rem; }
        .tool-card h3 { font-family: "Space Grotesk", sans-serif; font-size: 1.25rem; letter-spacing: -.035em; margin: 1rem 0 .55rem; }
        .tool-card p { color: #59557a; line-height: 1.45; margin: 0; }
    </style>
    <p class="eyebrow">Controlled operations toolkit</p>
    <h1>Toolbox</h1>
    <p class="intro">Run repeatable psychometrics workflows with stronger data controls, less manual effort, and clearer auditability.</p>
    """,
    unsafe_allow_html=True,
)

tools = [
    (
        "Table Shell Generator",
        "Generate governed table structures from an approved template.",
        "▤",
        "Table_Shell_Generator",
        "mint",
    ),
    (
        "Table Name Populator",
        "Apply consistent naming conventions across controlled data tables.",
        "Aa",
        "Table_Name_Populator",
        "peach",
    ),
    (
        "Table Data Populator",
        "Populate approved tables with validated data for downstream use.",
        "↧",
        "Table_Data_Populator",
        "",
    ),
    (
        "Stratification Optimization Engine",
        "Run a transparent optimization workflow with traceable inputs and outputs.",
        "◫",
        "Stratification_Optimization_Engine",
        "peach",
    ),
    (
        "Handsmoothing Engine",
        "Apply documented smoothing rules through a consistent, reviewable process.",
        "⌁",
        "Handsmoothing_Engine",
        "",
    ),
    (
        "Code Translator",
        "Convert approved code and rules between formats while preserving traceability.",
        "↔",
        "Code_Translator",
        "mint",
    ),
]

for row_start in range(0, len(tools), 3):
    columns = st.columns(3, gap="large")
    for column, (title, description, icon, route, accent) in zip(
        columns, tools[row_start : row_start + 3]
    ):
        with column:
            st.markdown(
                f"""
                <a class="tool-link" href="{route}" target="_self">
                    <div class="tool-card {accent}">
                        <div class="tool-icon">{icon}</div>
                        <h3>{title}</h3>
                        <p>{description}</p>
                    </div>
                </a>
                """,
                unsafe_allow_html=True,
            )

st.page_link("streamlit_app.py", label="Back to Home", icon="←")
