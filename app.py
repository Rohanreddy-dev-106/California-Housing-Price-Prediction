"""Main Streamlit application.

Sidebar navigation + model selection; pages live in the `pages/`
package. Models are discovered from the `.pkl` files in the project
directories and loaded lazily (cached with `st.cache_resource`).
"""

import streamlit as st

import ml_engine
from ui import inject_styles

st.set_page_config(
    page_title="California House Prediction",
    layout="wide",
)
inject_styles()

PAGES = [
    "SYSTEM DASHBOARD",
    "PREDICTION TERMINAL",
    "MODEL COMPARISON",
    "DATA ANALYTICS",
    "PROJECT INFORMATION",
]

# Discover the model files once per run.
ALL_MODELS = ml_engine.get_available_models()
AVAILABLE_MODELS = [entry for entry in ALL_MODELS if entry["model"] is not None]
SELECTABLE_NAMES = [entry["name"] for entry in AVAILABLE_MODELS]
FAILED_MODELS = [entry for entry in ALL_MODELS if entry["model"] is None]

# Sidebar navigation.
with st.sidebar:
    st.title("California House Prediction")
    st.caption("Housing Intelligence System")
    st.caption("SYSTEM VERSION 1.0")

    st.divider()
    pending_page = st.session_state.pop("navigation_target", None)
    if pending_page in PAGES:
        st.session_state["navigation_page"] = pending_page
    page = st.selectbox(
        "Navigation",
        PAGES,
        key="navigation_page",
        label_visibility="collapsed",
    )

    st.divider()
    st.subheader("Active model")

# Model selection (stored in session state under "selected_model").
if SELECTABLE_NAMES:
    st.sidebar.selectbox(
        "Choose a trained model",
        SELECTABLE_NAMES,
        key="selected_model",
    )
else:
    st.sidebar.info("No trained model files found.")

if FAILED_MODELS:
    st.sidebar.warning(
        "Could not load: " + ", ".join(entry["name"] for entry in FAILED_MODELS)
    )
    # Keep the deployment failure actionable instead of leaving the app with
    # no selectable model and no indication of why it was unavailable.
    with st.sidebar.expander("Model load details"):
        for entry in FAILED_MODELS:
            st.caption(f"{entry['name']}: {entry['error']}")

# Dispatch to the selected page.
if page == "SYSTEM DASHBOARD":
    from app_pages.dashboard import render_dashboard
    render_dashboard()
elif page == "PREDICTION TERMINAL":
    from app_pages.prediction import render_prediction_page
    render_prediction_page()
elif page == "MODEL COMPARISON":
    from app_pages.performance import render_performance_page
    render_performance_page()
elif page == "DATA ANALYTICS":
    from app_pages.correlation import render_correlation_page
    render_correlation_page()
elif page == "PROJECT INFORMATION":
    from app_pages.about import render_about_page
    render_about_page()
