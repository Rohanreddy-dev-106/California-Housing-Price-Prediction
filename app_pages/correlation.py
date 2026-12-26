"""Correlation Analysis page."""

import streamlit as st
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

import ml_engine
from ui import info_card, system_header


def render_correlation_page():
    system_header("Data Analytics", len(ml_engine.get_available_models()))
    st.title("DATA ANALYTICS")
    st.caption("[ ANALYTICS MODULE — READY ] Explore engineered features and their relationship to median house value.")

    heatmap_path = ml_engine.find_heatmap_image()
    if heatmap_path is not None:
        st.markdown('<div class="section-label">// FEATURE CORRELATION HEATMAP</div>', unsafe_allow_html=True)
        st.image(heatmap_path, caption="Correlation heatmap of the California Housing features", width="stretch")
    else:
        st.error("Correlation heatmap asset was not found in the Images directory.")

    training_data = ml_engine.load_training_data()
    if training_data is not None:
        st.markdown('<div class="section-label">// TRAINING DATA OVERVIEW</div>', unsafe_allow_html=True)
        st.caption(
            f"The model training dataset contains {len(training_data):,} rows and "
            f"{len(training_data.columns)} columns."
        )

        summary = training_data.describe().transpose().reset_index()
        summary = summary.rename(columns={"index": "Column"})
        st.dataframe(summary, use_container_width=True, hide_index=True)

        st.markdown('<div class="section-label">// LINEAR RELATIONSHIP RANKING</div>', unsafe_allow_html=True)
        numeric_features = [
            column for column in training_data.select_dtypes(include="number").columns
            if column != "median_house_value"
        ]
        ranking = []
        for column in numeric_features:
            correlation = training_data[column].corr(training_data["median_house_value"])
            absolute_correlation = abs(correlation) if pd.notna(correlation) else 0
            if absolute_correlation >= 0.7:
                strength = "Strong linear relationship"
            elif absolute_correlation >= 0.4:
                strength = "Moderate linear relationship"
            elif absolute_correlation >= 0.2:
                strength = "Weak linear relationship"
            else:
                strength = "Very weak linear relationship"
            ranking.append({
                "Rank": 0,
                "Feature": column.replace("_", " ").title(),
                "Pearson Correlation": round(correlation, 3),
                "Importance by Linear Association": strength,
            })
        ranking.sort(key=lambda row: abs(row["Pearson Correlation"]), reverse=True)
        for rank, row in enumerate(ranking, start=1):
            row["Rank"] = rank
        st.dataframe(pd.DataFrame(ranking), use_container_width=True, hide_index=True)
        strongest = ranking[0] if ranking else None
        if strongest:
            st.info(
                f"Strongest linear relationship: {strongest['Feature']} "
                f"(Pearson correlation {strongest['Pearson Correlation']}). "
                "This ranking measures linear association, not causation."
            )

        st.markdown('<div class="section-label">// HOUSE PRICE SCATTER PLOTS</div>', unsafe_allow_html=True)
        data_columns = [
            column for column in training_data.columns
            if column not in {"longitude", "latitude", "ocean_proximity", "median_house_value", ""}
            and training_data[column].dtype.kind in "biufc"
        ]
        st.caption(
            "Each chart below compares one housing feature with the median house value. "
            "The income relationship is especially useful to inspect."
        )
        for column in data_columns:
            figure = px.scatter(
                training_data,
                x=column,
                y="median_house_value",
                opacity=0.28,
                render_mode="webgl",
                template="plotly_dark",
                color_discrete_sequence=["#4da3ff"],
                labels={
                    column: column.replace("_", " ").title(),
                    "median_house_value": "Median House Value ($)",
                },
                title=f"{column.replace('_', ' ').title()} vs Median House Value",
            )
            trend_data = training_data[[column, "median_house_value"]].dropna()
            if len(trend_data) >= 2 and trend_data[column].nunique() > 1:
                coefficients = np.polyfit(
                    trend_data[column], trend_data["median_house_value"], 1
                )
                trend_x = np.linspace(
                    trend_data[column].min(), trend_data[column].max(), 100
                )
                trend_y = np.polyval(coefficients, trend_x)
                figure.add_trace(
                    go.Scatter(
                        x=trend_x,
                        y=trend_y,
                        mode="lines",
                        name="Linear trend",
                        line={"color": "red", "width": 3},
                    )
                )
            figure.update_traces(
                selector={"mode": "markers"},
                marker={"size": 5, "line": {"width": 0}},
                hovertemplate=(
                    f"{column.replace('_', ' ').title()}: %{{x:,.2f}}<br>"
                    "Median House Value: $%{y:,.0f}<extra></extra>"
                ),
            )
            figure.update_layout(height=500)
            figure.update_layout(
                title={"x": 0.02, "xanchor": "left", "font": {"size": 18}},
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(10,16,12,0.9)",
                margin={"l": 55, "r": 25, "t": 60, "b": 50},
                legend={"orientation": "h", "y": 1.02, "yanchor": "bottom"},
                xaxis={
                    "showgrid": True,
                    "gridcolor": "rgba(255,255,255,0.10)",
                    "title": {"text": column.replace("_", " ").title()},
                    "showline": True,
                    "linecolor": "rgba(255,255,255,0.35)",
                },
                yaxis={
                    "showgrid": True,
                    "gridcolor": "rgba(255,255,255,0.10)",
                    "title": {"text": "Median House Value ($)"},
                    "tickprefix": "$",
                    "separatethousands": True,
                    "showline": True,
                    "linecolor": "rgba(255,255,255,0.35)",
                },
            )
            st.plotly_chart(figure, use_container_width=True)
    else:
        st.warning("Training CSV not found at Data/housing.csv.")

    # Display any other images found in the project (e.g. a map).
    for path in ml_engine.find_image_files():
        if path == heatmap_path:
            continue
        st.markdown(f'<div class="section-label">// ASSET: {path.stem.upper()}</div>', unsafe_allow_html=True)
        st.image(path, caption=path.name, width="stretch")

    st.markdown('<div class="section-label">// ANALYTICS NOTES</div>', unsafe_allow_html=True)
    left, right = st.columns(2, gap="medium")
    with left:
        info_card("What is correlation?", "Correlation measures the strength and direction of a linear relationship. Positive values move together, negative values move in opposite directions, and values near zero indicate a weak linear relationship.")
    with right:
        info_card("How to read this asset", "The diagonal is 1.0 because each feature is compared with itself. Focus on the target median_house_value row and the strongest relationships visible in the heatmap.")
