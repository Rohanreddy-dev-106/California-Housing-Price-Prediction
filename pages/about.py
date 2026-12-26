"""About Project page."""

import streamlit as st


def render_about_page():
    st.title("About Project")
    st.caption("A portfolio-ready overview of the California Housing regression workflow.")
    st.markdown(
        "A Streamlit application for the California House Price Prediction "
        "project. It loads the trained model files from the `Models/` "
        "directory and exposes dashboards, predictions, model performance "
        "metrics and the original correlation heatmap."
    )

    st.markdown("### Project details")
    st.markdown(
        "- **Dataset:** California Housing"
    )
    st.markdown("- **Problem type:** Supervised Machine Learning")
    st.markdown("- **Task:** Regression")
    st.markdown("- **Target variable:** `median_house_value`")
    st.markdown("- **Algorithm:** Multiple Regression Models")
    st.markdown("- **Development language:** Python")
    st.markdown(
        "- **Libraries:** Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn and Streamlit"
    )

    st.markdown("### Workflow")
    st.markdown(
        "Data Exploration → Data Cleaning → Feature Engineering → "
        "Data Preprocessing → Model Training → Model Evaluation → "
        "House Price Prediction"
    )
    st.markdown(
        "The application does not retrain the models; it reuses the "
        "saved pipelines and manually maintained metrics."
    )
