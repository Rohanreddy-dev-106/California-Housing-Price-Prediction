"""Shared visual styling and UI helpers for the Streamlit dashboard."""

import streamlit as st


def inject_styles():
    st.markdown(
        """
        <style>
        :root {
            --black: #000000;
            --panel: #0A100C;
            --elevated: #0D1710;
            --line: rgba(0, 255, 65, 0.22);
            --text: #E8F5E9;
            --muted: #9AA89B;
            --green: #00FF41;
            --green-soft: rgba(0, 255, 65, 0.12);
        }
        .stApp { background: radial-gradient(circle at 75% 0%, rgba(0, 143, 17, .12), transparent 32rem), var(--black); color: var(--text); }
        [data-testid="stHeader"] { background: transparent; }
        [data-testid="stSidebar"] {
            background: #050A05;
            border-right: 1px solid var(--line);
        }
        [data-testid="stSidebar"] .stMarkdown h1 { letter-spacing: .08em; color: var(--green); font-family: monospace; font-size: 1.45rem; }
        h1, h2, h3 { letter-spacing: -0.035em; }
        .hero {
            background: linear-gradient(135deg, #0D1710, #050A05 70%);
            border: 1px solid var(--line);
            border-radius: 20px;
            padding: 2rem 2.2rem;
            margin-bottom: 1.4rem;
            box-shadow: 0 18px 55px rgba(0, 0, 0, 0.2);
        }
        .hero-kicker { color: var(--green); font-family: monospace; font-size: .78rem; font-weight: 700; letter-spacing: .13em; text-transform: uppercase; }
        .hero h1 { color: var(--green); font-size: clamp(2rem, 4vw, 3.3rem); margin: .35rem 0 .65rem; }
        .hero p { color: var(--muted); font-size: 1.05rem; max-width: 760px; margin: 0; line-height: 1.65; }
        .metric-card, .info-card {
            background: var(--panel);
            border: 1px solid var(--line);
            border-radius: 16px;
            padding: 1.05rem 1.15rem;
            min-height: 112px;
        }
        .metric-label { color: var(--muted); font-size: .78rem; font-weight: 700; letter-spacing: .08em; text-transform: uppercase; }
        .metric-value { color: var(--green); font-family: monospace; font-size: 1.65rem; font-weight: 750; margin-top: .55rem; }
        .metric-context { color: #8bd49a; font-size: .82rem; margin-top: .25rem; }
        .section-label { color: var(--green); font-family: monospace; font-size: .78rem; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; margin: 1.3rem 0 .45rem; }
        .info-card h3 { color: var(--green); font-size: 1.05rem; margin: 0 0 .45rem; }
        .info-card p { color: var(--muted); line-height: 1.55; margin: 0; }
        .result-card {
            background: linear-gradient(135deg, #0D2B14, #0A100C);
            border: 1px solid rgba(0, 255, 65, .42);
            border-radius: 18px;
            padding: 1.5rem;
            margin-top: 1.2rem;
        }
        .result-label { color: var(--green); font-family: monospace; font-size: .78rem; font-weight: 700; letter-spacing: .11em; text-transform: uppercase; }
        .result-price { color: var(--green); font-family: monospace; font-size: 2.5rem; font-weight: 800; margin: .35rem 0; }
        .result-note { color: var(--muted); }
        div.stButton > button[kind="primary"] { background: transparent; border: 1px solid var(--green); color: var(--green); border-radius: 6px; font-family: monospace; font-weight: 700; }
        div.stButton > button[kind="primary"]:hover { background: var(--green-soft); box-shadow: 0 0 18px rgba(0,255,65,.22); }
        code, [data-testid="stMetricValue"] { color: var(--green); }
        .matrix-status { color: var(--green); font-family: monospace; font-size: .78rem; letter-spacing: .08em; }
        [data-testid="stForm"] {
            background: rgba(10, 16, 12, .72);
            border: 1px solid var(--line);
            border-radius: 14px;
            padding: 1.15rem 1.25rem;
        }
        [data-testid="stForm"] [data-testid="stCaptionContainer"] p {
            color: var(--green);
            font-family: monospace;
            letter-spacing: .08em;
            text-transform: uppercase;
        }
        [data-testid="stTextInput"] label,
        [data-testid="stNumberInput"] label,
        [data-testid="stSelectbox"] label,
        [data-testid="stSlider"] label { color: var(--text); }
        [data-testid="stNumberInput"] input,
        [data-testid="stSelectbox"] [role="combobox"] {
            background: #000000;
            color: var(--green);
            border-color: var(--line);
        }
        [data-testid="stSlider"] [data-baseweb="slider"] > div > div { background: var(--green); }
        [data-testid="stFormSubmitButton"] button {
            width: 100%;
            min-height: 2.8rem;
            background: #000000;
            border: 1px solid var(--green);
            color: var(--green);
            font-family: monospace;
            letter-spacing: .06em;
        }
        [data-testid="stFormSubmitButton"] button:hover { background: var(--green-soft); box-shadow: 0 0 18px rgba(0,255,65,.25); }
        [data-testid="stAlert"] { background: #0A100C; border-color: var(--line); color: var(--green); }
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


def terminal_panel(lines):
    """Render a compact read-only terminal panel."""
    st.code("\n".join(lines), language="text")


def system_header(page_name, model_count):
    st.markdown(
        f'<div class="matrix-status">CALIFORNIA HOUSE PREDICTION // {page_name.upper()} '
        f'&nbsp;&nbsp;● SYSTEM ONLINE &nbsp;|&nbsp; MODELS: {model_count}</div>',
        unsafe_allow_html=True,
    )
