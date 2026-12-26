"""Main Streamlit application.

Sidebar navigation + model selection; pages live in the `pages/`
package. Models are discovered from the `.pkl` files in the project
directories and loaded lazily (cached with `st.cache_resource`).
"""

import streamlit as st

import ml_engine

st.set_page_config(
    page_title="California House Price Prediction",
    layout="wide",
)

PAGES = [
    "Dashboard",
    "House Price Prediction",
    "Model Performance",
    "Correlation Analysis",
    "About Project",
]

# Discover the model files once per run.
ALL_MODELS = ml_engine.get_available_models()
AVAILABLE_MODELS = [entry for entry in ALL_MODELS if entry["model"] is not None]
SELECTABLE_NAMES = [entry["name"] for entry in AVAILABLE_MODELS]
FAILED_MODELS = [entry for entry in ALL_MODELS if entry["model"] is None]

# Sidebar navigation.
st.sidebar.title("California House Price Prediction")
st.sidebar.caption("Multi-model California Housing price prediction")

page = st.sidebar.selectbox("Navigation", PAGES)

# Model selection (stored in session state under "selected_model").
if SELECTABLE_NAMES:
    st.sidebar.selectbox("Model", SELECTABLE_NAMES, key="selected_model")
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
if page == "Dashboard":
    from pages.dashboard import render_dashboard
    render_dashboard()
elif page == "House Price Prediction":
    from pages.prediction import render_prediction_page
    render_prediction_page()
elif page == "Model Performance":
    from pages.performance import render_performance_page
    render_performance_page()
elif page == "Correlation Analysis":
    from pages.correlation import render_correlation_page
    render_correlation_page()
elif page == "About Project":
    from pages.about import render_about_page
    render_about_page()
