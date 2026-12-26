"""Dashboard page."""

import streamlit as st

import config
import ml_engine


def render_dashboard():
    st.title("California House Price Prediction")
    st.markdown(
        "The **California House Price Prediction** project applies several "
        "trained regression models to the California Housing dataset in "
        "order to predict `median_house_value` from housing features."
    )

    # Metric cards: selected model, number of available models,
    # and the selected model's manually maintained MAE and R².
    selected = ml_engine.get_selected_model_name()
    available = [entry for entry in ml_engine.get_available_models() if entry["model"] is not None]
    total_available = len(available)

    cols = st.columns(4)
    with cols[0]:
        st.metric("Selected model", selected if selected else "None")
    with cols[1]:
        st.metric("Available models", str(total_available))
    metrics = config.get_metrics_for(selected) if selected else {"mae": None, "r2": None}
    with cols[2]:
        st.metric("MAE", config.format_metric(metrics["mae"], "mae"))
    with cols[3]:
        st.metric("R² score", config.format_metric(metrics["r2"], "r2"))

    st.markdown("### About the prediction system")
    st.markdown(
        "The prediction system loads the trained model selected in the "
        "sidebar, builds a DataFrame with the exact input features the "
        "model expects (including the feature engineering columns), and "
        "passes it through the model's own fitted preprocessing — "
        "imputation, scaling and one-hot encoding are reused from the "
        "saved pipeline. The resulting house price is an estimate, "
        "not an actual valuation."
    )

