"""Model Performance page."""

import pandas as pd
import streamlit as st

import config
import ml_engine
from ui import metric_card, system_header


def render_metrics_table():
    """Build the comparison table from the manually maintained MODEL_METRICS."""
    rows = []
    for name, metrics in config.MODEL_METRICS.items():
        rows.append(
            {
                "Model": name,
                "MAE": config.format_metric(metrics["mae"], "mae"),
                "R² Score": config.format_metric(metrics["r2"], "r2"),
            }
        )
    return pd.DataFrame(rows)


def render_performance_page():
    system_header("Model Comparison", len(ml_engine.get_available_models()))
    st.title("MODEL COMPARISON")
    st.caption("[ MODEL STATUS — READY ] Review the metrics for the selected model.")
    available = [entry for entry in ml_engine.get_available_models() if entry["model"] is not None]
    if available:
        selected = st.selectbox("Compare loaded model", [entry["name"] for entry in available])
        metrics = config.get_metrics_for(selected)
        first, second = st.columns(2)
        with first:
            metric_card("R² score", config.format_metric(metrics["r2"], "r2"), "Selected model")
        with second:
            metric_card("MAE", config.format_metric(metrics["mae"], "mae"), "Selected model")


