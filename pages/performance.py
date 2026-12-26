"""Model Performance page."""

import matplotlib.pyplot as plt
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

import config
import ml_engine
from ui import metric_card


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


def render_metric_chart(metric_key, higher_is_better):
    """Bar chart of the models that have a manually maintained value."""
    names = [
        name for name, metrics in config.MODEL_METRICS.items()
        if metrics[metric_key] is not None
    ]
    if not names:
        st.info(f"No {metric_key} values are available.")
        return

    values = [config.MODEL_METRICS[name][metric_key] for name in names]
    if higher_is_better:
        best_index = max(range(len(values)), key=lambda i: values[i])
    else:
        best_index = min(range(len(values)), key=lambda i: values[i])
    colors = ["#4C72B0" if i == best_index else "#B0B0B0" for i in range(len(values))]

    if metric_key == "mae":
        ylabel = "Mean Absolute Error (MAE)"
        title = "MAE comparison (lower is better)"
        label_fmt = lambda v: f" {v:,.0f}"
    else:
        ylabel = "R² score"
        title = "R² comparison (higher is better)"
        label_fmt = lambda v: f" {v:.1%}"

    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.bar(names, values, color=colors)
    for i, value in enumerate(values):
        ax.text(i, value, label_fmt(value), ha="left", va="center")
    ax.set_ylabel(ylabel)
    ax.set_title(title)
    lower = min(0, min(values))
    upper = max(0, max(values))
    padding = max((upper - lower) * 0.15, 1)
    ax.set_ylim(lower - padding, upper + padding)
    ax.tick_params(axis="x", labelrotation=25)
    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)


def render_performance_page():
    st.title("Model Performance")
    st.caption(
        "The table below lists the manually maintained MAE and R² scores "
        "for each model. Metrics are entered by hand (see `MODEL_METRICS` "
        "in `config.py`) and are never recalculated from predictions. "
        "Missing metrics are shown as **Not available**. Models without "
        "a saved `.pkl` file are listed here with **Not available** "
        "metrics; add the file to the project to enable predictions."
    )

    available = [entry for entry in ml_engine.get_available_models() if entry["model"] is not None]
    if available:
        selected = st.selectbox("Compare loaded model", [entry["name"] for entry in available])
        metrics = config.get_metrics_for(selected)
        first, second = st.columns(2)
        with first:
            metric_card("R² score", config.format_metric(metrics["r2"], "r2"), "Selected model")
        with second:
            metric_card("MAE", config.format_metric(metrics["mae"], "mae"), "Selected model")

    table = render_metrics_table()
    st.dataframe(table, use_container_width=True, hide_index=True)

    st.markdown("### Mean Absolute Error (MAE)")
    st.markdown(
        "MAE is the mean absolute difference between the predicted and "
        "actual house prices. Lower is better."
    )
    st.markdown("### R² score")
    st.markdown(
        "R² is the proportion of the variance in the target variable that is "
        "explained by the model. Higher is better."
    )

    chart_rows = [
        (name, metrics["mae"], metrics["r2"])
        for name, metrics in config.MODEL_METRICS.items()
        if metrics["mae"] is not None or metrics["r2"] is not None
    ]
    if chart_rows:
        st.markdown("### Loaded metric comparison")
        names = [row[0] for row in chart_rows]
        fig = go.Figure()
        r2_values = [row[2] * 100 if row[2] is not None else None for row in chart_rows]
        fig.add_trace(go.Bar(name="R² score (%)", x=names, y=r2_values, marker_color="#4da3ff"))
        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(16,28,45,.7)",
            yaxis_title="Score (%)",
            margin=dict(l=20, r=20, t=20, b=70),
            height=360,
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No manually maintained metrics are available for charting yet.")
