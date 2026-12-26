"""About Project page."""

import streamlit as st
import ml_engine
from ui import info_card, system_header


def render_about_page():
    system_header("Project Information", len(ml_engine.get_available_models()))
    st.title("PROJECT INFORMATION")
    st.caption("[ DOCUMENTATION MODULE — READY ] Technical documentation for the California House Prediction system.")
    st.markdown('<div class="section-label">// PROJECT OBJECTIVE</div>', unsafe_allow_html=True)
    st.markdown("Estimate California median house values with supervised regression while preserving the fitted preprocessing pipeline used during training.")

    st.markdown('<div class="section-label">// SYSTEM SPECIFICATION</div>', unsafe_allow_html=True)
    left, right = st.columns(2, gap="medium")
    with left:
        info_card("Dataset", "California Housing dataset; target variable: median_house_value. The application exposes the engineered location, household, room, population, and income signals expected by the saved pipeline.")
        info_card("Preprocessing", "The serialized scikit-learn pipeline owns preprocessing. User inputs are passed in the expected schema; fitted imputation, scaling, and categorical encoding are reused without refitting.")
    with right:
        info_card("Feature engineering", "The prediction interface calculates the ratio and squared-income features required by the existing model before inference.")
        info_card("Evaluation", "MAE measures average absolute prediction error in dollars. R² describes the proportion of target variance explained by the model.")

    st.markdown('<div class="section-label">// TECHNOLOGY STACK</div>', unsafe_allow_html=True)
    st.code("Python  |  NumPy  |  Pandas  |  Scikit-learn\nStreamlit  |  Matplotlib  |  Plotly  |  Pillow", language="text")
    st.caption("Saved pipelines are loaded for inference only. The application does not retrain or rewrite model files.")
