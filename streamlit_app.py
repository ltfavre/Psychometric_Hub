import streamlit as st

st.set_page_config(
    page_title="Psychometrics Hub",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
        @import url("https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap");

        :root {
            --ink: #1f1a44;
            --blue: #2636b8;
            --blue-deep: #182372;
            --violet: #e8e7ff;
            --sun: #ffd64d;
            --paper: #fbfaf7;
        }

        .stApp {
            background: var(--paper);
            color: var(--ink);
            font-family: "DM Sans", sans-serif;
        }

        #MainMenu, footer, header {
            visibility: hidden;
        }

        .block-container {
            max-width: 76rem;
            padding: 1.35rem 2.5rem 3.5rem;
        }

        .brand-bar {
            align-items: center;
            display: flex;
            justify-content: space-between;
            margin-bottom: 3.5rem;
        }

        .brand {
            color: var(--ink);
            font-family: "Space Grotesk", sans-serif;
            font-size: 1.35rem;
            font-weight: 700;
            letter-spacing: -0.04em;
            text-decoration: none;
        }

        .brand-mark {
            color: var(--blue);
            font-size: 1.65rem;
            vertical-align: -0.1rem;
        }

        .brand-note {
            color: #59557a;
            font-size: 0.9rem;
            font-weight: 600;
        }

        .hero {
            background: var(--blue);
            border-radius: 1.75rem;
            color: white;
            min-height: 27rem;
            overflow: hidden;
            padding: 4.5rem 5rem;
            position: relative;
        }

        .hero::after {
            background: var(--sun);
            border-radius: 50%;
            content: "";
            height: 24rem;
            opacity: 0.98;
            position: absolute;
            right: -6rem;
            top: -6rem;
            width: 24rem;
        }

        .eyebrow {
            color: #c9ccff;
            font-size: 0.78rem;
            font-weight: 700;
            letter-spacing: 0.12em;
            margin: 0 0 1.5rem;
            text-transform: uppercase;
        }

        .hero h1 {
            font-family: "Space Grotesk", sans-serif;
            font-size: clamp(3rem, 6vw, 5.8rem);
            font-weight: 600;
            letter-spacing: -0.065em;
            line-height: 0.98;
            margin: 0;
            max-width: 45rem;
            position: relative;
            z-index: 1;
        }

        .hero-copy {
            color: #eef0ff;
            font-size: 1.18rem;
            line-height: 1.55;
            margin: 2rem 0 0;
            max-width: 32rem;
            position: relative;
            z-index: 1;
        }

        .section-heading {
            font-family: "Space Grotesk", sans-serif;
            font-size: 2rem;
            letter-spacing: -0.045em;
            margin: 4.5rem 0 1.5rem;
        }

        .feature-card {
            background: var(--violet);
            border-radius: 1.25rem;
            min-height: 13.5rem;
            padding: 1.65rem;
            transition: transform 0.2s ease, box-shadow 0.2s ease;
        }

        .feature-card.mint {
            background: #e7f4f2;
        }

        .feature-card.peach {
            background: #ffe7d8;
        }

        .feature-card h3 {
            color: var(--ink);
            font-family: "Space Grotesk", sans-serif;
            font-size: 1.35rem;
            letter-spacing: -0.035em;
            margin: 1.2rem 0 0.65rem;
        }

        .feature-card p {
            color: #4c4868;
            line-height: 1.5;
            margin: 0;
        }

        .icon-tile {
            align-items: center;
            background: var(--sun);
            border-radius: 50%;
            display: flex;
            font-size: 1.35rem;
            height: 2.75rem;
            justify-content: center;
            width: 2.75rem;
        }

        .feature-link {
            color: inherit;
            display: block;
            text-decoration: none;
        }

        .feature-link:hover .feature-card {
            box-shadow: 0 12px 26px rgba(31, 26, 68, 0.16);
            transform: translateY(-0.35rem);
        }

        .footer-note {
            border-top: 1px solid #d6d3e1;
            color: #59557a;
            font-size: 0.9rem;
            margin-top: 4rem;
            padding-top: 1.5rem;
        }

        @media (max-width: 700px) {
            .block-container {
                padding: 1rem 1rem 2.5rem;
            }
            .hero {
                min-height: 24rem;
                padding: 3rem 2rem;
            }
            .hero::after {
                height: 12rem;
                right: -5rem;
                top: -5rem;
                width: 12rem;
            }
        }
    </style>

    <div class="brand-bar">
        <a class="brand" href="#"><span class="brand-mark">●</span> Psychometrics Hub</a>
        <span class="brand-note">Psychometrics operations workspace</span>
    </div>

    <section class="hero">
        <p class="eyebrow">Internal proof of concept</p>
        <h1>One hub for psychometrics operations.</h1>
        <p class="hero-copy">
            Give the Pearson Psychometrics team a streamlined workspace for
            governed data, repeatable workflows, and traceable version control.
        </p>
    </section>
    """,
    unsafe_allow_html=True,
)

st.markdown('<h2 class="section-heading">Your workspace</h2>', unsafe_allow_html=True)
left, right = st.columns(2, gap="large")

with left:
    st.markdown(
        """
        <a class="feature-link" href="Catalogs" target="_self">
            <div class="feature-card mint">
                <div class="icon-tile">⌁</div>
                <h3>Catalogs</h3>
                <p>Find approved assessment assets, reference materials, and controlled data resources.</p>
            </div>
        </a>
        """,
        unsafe_allow_html=True,
    )

with right:
    st.markdown(
        """
        <a class="feature-link" href="Toolbox" target="_self">
            <div class="feature-card peach">
                <div class="icon-tile">↗</div>
                <h3>Toolbox</h3>
                <p>Launch governed utilities that reduce manual work across psychometrics workflows.</p>
            </div>
        </a>
        """,
        unsafe_allow_html=True,
    )

left, right = st.columns(2, gap="large")

with left:
    st.markdown(
        """
        <a class="feature-link" href="Status_Tracker" target="_self">
            <div class="feature-card">
                <div class="icon-tile">✓</div>
                <h3>Status Tracker</h3>
                <p>Monitor work in progress, ownership, and delivery milestones in one place.</p>
            </div>
        </a>
        """,
        unsafe_allow_html=True,
    )

with right:
    st.markdown(
        """
        <a class="feature-link" href="Versioning" target="_self">
            <div class="feature-card mint">
                <div class="icon-tile">◌</div>
                <h3>Versioning</h3>
                <p>Review controlled releases, change history, and audit-ready version records.</p>
            </div>
        </a>
        """,
        unsafe_allow_html=True,
    )

st.markdown('<h2 class="section-heading">Team spaces</h2>', unsafe_allow_html=True)
left, middle, right = st.columns(3, gap="large")

with left:
    st.markdown(
        """
        <a class="feature-link" href="PASS" target="_self">
            <div class="feature-card peach">
                <div class="icon-tile">P</div>
                <h3>PASS</h3>
                <p>Access the team workspace for shared processes, resources, and collaboration.</p>
            </div>
        </a>
        """,
        unsafe_allow_html=True,
    )

with middle:
    st.markdown(
        """
        <a class="feature-link" href="Break_Room" target="_self">
            <div class="feature-card mint">
                <div class="icon-tile">☕</div>
                <h3>Break Room</h3>
                <p>Share team updates and connect outside of delivery and data-management work.</p>
            </div>
        </a>
        """,
        unsafe_allow_html=True,
    )

with right:
    st.markdown(
        """
        <a class="feature-link" href="Suggestion_Box" target="_self">
            <div class="feature-card">
                <div class="icon-tile">✎</div>
                <h3>Suggestion Box</h3>
                <p>Capture improvements that make psychometrics operations more efficient and controlled.</p>
            </div>
        </a>
        """,
        unsafe_allow_html=True,
    )

st.markdown(
    '<p class="footer-note">Psychometrics Hub · An internal proof of concept for streamlined, auditable operations.</p>',
    unsafe_allow_html=True,
)
