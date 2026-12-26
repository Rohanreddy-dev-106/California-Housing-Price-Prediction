"""Shared visual styling and UI helpers for the Streamlit dashboard."""

import streamlit as st


def inject_styles():
    st.markdown(
        """
        <style>
        :root {
            --navy: #08111f;
            --panel: #101c2d;
            --panel-soft: #14243a;
            --line: rgba(148, 163, 184, 0.18);
            --text: #f5f7fb;
            --muted: #9aa9bd;
            --blue: #4da3ff;
            --blue-soft: rgba(77, 163, 255, 0.14);
        }
        .stApp { background: var(--navy); color: var(--text); }
        [data-testid="stHeader"] { background: transparent; }
        [data-testid="stSidebar"] {
            background: #0b1728;
            border-right: 1px solid var(--line);
        }
        [data-testid="stMainBlockContainer"] {
            max-width: 1440px;
            padding: 2.25rem 3.25rem 3.5rem;
        }
        [data-testid="stSidebarContent"] {
            padding: 1.5rem 1.15rem 2rem;
        }
        [data-testid="stSidebar"] .stMarkdown h1 { letter-spacing: -0.04em; }
        h1, h2, h3 { letter-spacing: -0.035em; }
        h1 { margin: 0 0 .65rem; }
        h2 { margin: 1.5rem 0 .65rem; }
        h3 { margin: 1.15rem 0 .5rem; }
        [data-testid="stVerticalBlock"] > [data-testid="stMarkdownContainer"] > p {
            line-height: 1.6;
        }
        .hero {
            background: linear-gradient(135deg, #132b48 0%, #0e1b2e 58%, #101a2b 100%);
            border: 1px solid rgba(77, 163, 255, 0.24);
            border-radius: 20px;
            padding: 2rem 2.2rem;
            margin: 0 0 1.5rem;
            box-shadow: 0 18px 55px rgba(0, 0, 0, 0.2);
        }
        .hero-kicker { color: #7fc2ff; font-size: .78rem; font-weight: 700; letter-spacing: .13em; text-transform: uppercase; }
        .hero h1 { color: #fff; font-size: clamp(2rem, 4vw, 3.3rem); margin: .35rem 0 .65rem; }
        .hero p { color: #c3d0df; font-size: 1.05rem; max-width: 760px; margin: 0; line-height: 1.65; }
        .metric-card, .info-card {
            background: var(--panel);
            border: 1px solid var(--line);
            border-radius: 16px;
            padding: 1.05rem 1.15rem;
            min-height: 112px;
            box-sizing: border-box;
        }
        .metric-label { color: var(--muted); font-size: .78rem; font-weight: 700; letter-spacing: .08em; text-transform: uppercase; }
        .metric-value { color: #fff; font-size: 1.65rem; font-weight: 750; margin-top: .55rem; }
        .metric-context { color: #86bfff; font-size: .82rem; margin-top: .25rem; }
        .section-label { color: #7fc2ff; font-size: .78rem; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; margin: 1.3rem 0 .45rem; }
        .info-card h3 { color: #fff; font-size: 1.05rem; margin: 0 0 .45rem; }
        .info-card p { color: var(--muted); line-height: 1.55; margin: 0; }
        .result-card {
            background: linear-gradient(135deg, #12375d, #102239);
            border: 1px solid rgba(77, 163, 255, .42);
            border-radius: 18px;
            padding: 1.5rem;
            margin-top: 1.2rem;
        }
        .result-label { color: #9dccfa; font-size: .78rem; font-weight: 700; letter-spacing: .11em; text-transform: uppercase; }
        .result-price { color: white; font-size: 2.5rem; font-weight: 800; margin: .35rem 0; }
        .result-note { color: #c3d0df; }
        div.stButton > button[kind="primary"] { background: #2389e8; border: 0; border-radius: 10px; font-weight: 700; }
        @media (max-width: 768px) {
            [data-testid="stMainBlockContainer"] { padding: 1.25rem 1rem 2rem; }
            [data-testid="stSidebarContent"] { padding: 1rem .85rem 1.5rem; }
            .hero { padding: 1.35rem; border-radius: 15px; }
            .hero h1 { font-size: 2rem; }
            .metric-card, .info-card { min-height: auto; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def metric_card(label, value, context=""):
    context_html = f'<div class="metric-context">{context}</div>' if context else ""
    st.markdown(
        f'<div class="metric-card"><div class="metric-label">{label}</div>'
        f'<div class="metric-value">{value}</div>{context_html}</div>',
        unsafe_allow_html=True,
    )


def info_card(title, body):
    st.markdown(
        f'<div class="info-card"><h3>{title}</h3><p>{body}</p></div>',
        unsafe_allow_html=True,
    )
