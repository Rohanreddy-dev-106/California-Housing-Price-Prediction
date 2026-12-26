"""Dashboard page."""

import streamlit as st

import config
import ml_engine
from ui import info_card, metric_card, system_header


def render_dashboard():
    system_header("System Dashboard", len(ml_engine.get_available_models()))
    st.markdown(
        '<div class="hero"><div class="hero-kicker">[ SYSTEM INITIALIZED ] // CALIFORNIA HOUSE PREDICTION</div>'
        '<h1>CALIFORNIA HOUSE<br>PREDICTION</h1>'
        '<p>Estimate California home values with a fitted scikit-learn pipeline, '
        'reusable preprocessing, and transparent model performance metrics.</p></div>',
        unsafe_allow_html=True,
    )
    if st.button("[ LAUNCH PREDICTION TERMINAL ]", type="primary"):
        st.session_state["navigation_target"] = "PREDICTION TERMINAL"
        st.rerun()

    # Metric cards: selected model, number of available models,
    # and the selected model's manually maintained MAE and R².
    selected = ml_engine.get_selected_model_name()
    available = [entry for entry in ml_engine.get_available_models() if entry["model"] is not None]
    total_available = len(available)

    feature_count = len(ml_engine.get_model_input_features(available[0]["model"])) if available else 0
    cols = st.columns(5, gap="medium")
    with cols[0]:
        metric_card("Selected model", selected if selected else "None", "Active pipeline")
    with cols[1]:
        metric_card("Available models", str(total_available), "Loaded successfully")
    with cols[2]:
        metric_card("Input features", str(feature_count), "Expected by the pipeline")
    metrics = config.get_metrics_for(selected) if selected else {"mae": None, "r2": None}
    with cols[3]:
        metric_card("MAE", config.format_metric(metrics["mae"], "mae"), "Lower is better")
    with cols[4]:
        metric_card("R² score", config.format_metric(metrics["r2"], "r2"), "Higher is better")

    st.markdown('<div class="section-label">// PROJECT OVERVIEW</div>', unsafe_allow_html=True)
    left, right = st.columns(2, gap="medium")
    with left:
        info_card("Dataset overview", "The California Housing dataset uses location, household, population, room, and income signals to estimate median house value.")
    with right:
        info_card("Prediction workflow", "Inputs are assembled in the exact feature order expected by the selected fitted pipeline. Imputation, scaling, encoding, and feature engineering remain inside the existing project logic.")
    st.markdown('<div class="section-label">// SYSTEM ACTIVITY</div>', unsafe_allow_html=True)
    st.code("[ SYSTEM ] CALIFORNIA HOUSING PREDICTION INITIALIZED\n[ STATUS ] MODEL FILES AVAILABLE\n[ STATUS ] PREDICTION ENGINE READY\n[ STATUS ] ANALYTICS MODULE READY", language="text")

