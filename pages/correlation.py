"""Correlation Analysis page."""

import streamlit as st

import ml_engine


def render_correlation_page():
    st.title("Correlation Analysis")
    st.caption("Explore how the engineered California Housing features relate to one another and to median house value.")

    heatmap_path = ml_engine.find_heatmap_image()
    if heatmap_path is not None:
        st.subheader("Feature Correlation Heatmap")
        st.image(
            heatmap_path,
            caption="Correlation heatmap of the California Housing features",
            use_container_width=True,
        )

    # Display any other images found in the project (e.g. a map).
    for path in ml_engine.find_image_files():
        if path == heatmap_path:
            continue
        st.image(path, caption=path.name, use_container_width=True)

    st.markdown("### What is correlation?")
    st.markdown(
        "Correlation measures the strength and direction of a linear "
        "relationship between two variables."
    )
    st.markdown(
        "- **Positive correlation:** when one variable increases, the "
        "other tends to increase as well."
    )
    st.markdown(
        "- **Negative correlation:** when one variable increases, the "
        "other tends to decrease."
    )
    st.markdown(
        "- **Weak or no correlation:** the values are close to zero, so "
        "there is no predictable relationship."
    )
    st.markdown(
        "Each row and column of the heatmap is one feature of the "
        "California Housing dataset (longitude, latitude, housing_median_age, "
        "total_rooms, total_bedrooms, population, households, median_income, "
        "ocean_proximity, rooms_per_household, population_per_household, "
        "rooms_per_person, bedrooms_per_room, population_per_room, "
        "income_squared), plus the target `median_house_value`. The "
        "diagonal entries are 1.0 (each feature with itself)."
    )
    st.markdown(
        "The heatmap shows how the features relate to each other and to "
        "`median_house_value`; the strongest relationships visible in the "
        "image are the ones to inspect first."
    )
