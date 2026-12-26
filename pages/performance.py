"""Model Performance page."""

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

import config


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
    st.markdown(
        "The table below lists the manually maintained MAE and R² scores "
        "for each model. Metrics are entered by hand (see `MODEL_METRICS` "
        "in `config.py`) and are never recalculated from predictions. "
        "Missing metrics are shown as **Not available**. Models without "
        "a saved `.pkl` file are listed here with **Not available** "
        "metrics; add the file to the project to enable predictions."
    )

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

    st.markdown("### MAE comparison")
    render_metric_chart("mae", higher_is_better=False)
    st.markdown("### R² comparison")
    render_metric_chart("r2", higher_is_better=True)
