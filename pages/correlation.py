"""Correlation Analysis page."""

import streamlit as st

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
