"""House Price Prediction page."""

import streamlit as st

import config
import ml_engine
from ui import metric_card, system_header


def _add_engineered_features(values):
    """Create the same features used when the saved model was trained."""
    total_rooms = values.get("total_rooms")
    total_bedrooms = values.get("total_bedrooms")
    population = values.get("population")
    households = values.get("households")
    median_income = values.get("median_income")

    if values.get("rooms_per_household") is None and households not in (None, 0):
        values["rooms_per_household"] = total_rooms / households
    if values.get("population_per_household") is None and households not in (None, 0):
        values["population_per_household"] = population / households
    if values.get("rooms_per_person") is None and population not in (None, 0):
        values["rooms_per_person"] = total_rooms / population
    if values.get("bedrooms_per_room") is None and total_rooms not in (None, 0):
        values["bedrooms_per_room"] = total_bedrooms / total_rooms
    if values.get("population_per_room") is None and total_rooms not in (None, 0):
        values["population_per_room"] = population / total_rooms
    if values.get("income_squared") is None and median_income is not None:
        values["income_squared"] = median_income ** 2

    return values


def _feature_groups(features):
    """Group the model input features into logical UI groups."""
    groups = []
    derived_features = {
        feature
        for group_name, group_features in config.FEATURE_GROUPS
        if group_name == "Derived features (calculated from the housing inputs)"
        for feature in group_features
    }
    for group_name, group_features in config.FEATURE_GROUPS:
        if group_name == "Derived features (calculated from the housing inputs)":
            continue
        subset = [f for f in features if f in group_features]
        if subset:
            groups.append((group_name, subset))
    seen = set()
    for _, group_features in groups:
        seen.update(group_features)
    rest = [f for f in features if f not in seen and f not in derived_features]
    if rest:
        groups.append(("Other input features", rest))
    return groups


def _render_input_form(features, ocean_options):
    """Render the prediction form and return (values, submitted)."""
    values = {}
    with st.form("prediction_form"):
        for group_name, group_features in _feature_groups(features):
            st.caption(group_name)
            if group_name == "Derived features (calculated from the housing inputs)":
                st.caption(
                    "Optional: leave these empty and they will be calculated from "
                    "the housing inputs above."
                )
            # Keep controls readable on narrower screens instead of putting
            # every field in one very wide row.
            columns = st.columns(min(len(group_features), 3))
            for i, feature in enumerate(group_features):
                spec = config.FEATURE_SPECS.get(feature)
                if spec is None:
                    spec = {
                        "label": feature,
                        "kind": "number",
                        "min": 0,
                        "default": None,
                        "optional": True,
                    }
                with columns[i % len(columns)]:
                    if spec["kind"] == "select":
                        options = ocean_options if feature == "ocean_proximity" else (spec["options"] or [])
                        if options:
                            values[feature] = st.selectbox(
                                spec["label"], options, index=0
                            )
                        else:
                            values[feature] = None
                    elif spec["kind"] == "slider":
                        if spec["optional"] and spec["default"] is None:
                            # sliders require a default value
                            values[feature] = st.slider(
                                spec["label"], spec["min"], value=spec["min"]
                            )
                        else:
                            values[feature] = st.slider(
                                spec["label"], spec["min"], value=spec["default"]
                            )
                    else:
                        kwargs = {}
                        # Streamlit requires min_value, max_value, and value
                        # to use the same numeric type. Some derived-feature
                        # defaults are floats while their minimum is `0`.
                        numeric_values = [
                            spec.get(name)
                            for name in ("min", "max", "default")
                            if spec.get(name) is not None
                        ]
                        use_float = any(
                            isinstance(number, float)
                            for number in numeric_values
                        )

                        def numeric_value(number):
                            if number is None:
                                return None
                            return float(number) if use_float else int(number)

                        if "min" in spec:
                            kwargs["min_value"] = numeric_value(spec["min"])
                        if "max" in spec:
                            kwargs["max_value"] = numeric_value(spec["max"])
                        if spec["optional"] and spec["default"] is None:
                            kwargs["value"] = None
                        else:
                            kwargs["value"] = numeric_value(spec["default"])
                        kwargs["help"] = (
                            "Leave empty to use the training median imputation."
                            if spec["optional"]
                            else None
                        )
                        values[feature] = st.number_input(
                            spec["label"],
                            **kwargs,
                        )
        submitted = st.form_submit_button("[ EXECUTE PRICE PREDICTION ]", type="primary")
    return values, submitted


def render_prediction_page():
    system_header("Prediction Terminal", len(ml_engine.get_available_models()))
    st.title("PREDICTION TERMINAL")
    st.caption("[ PREDICTION ENGINE — READY ]")
    st.markdown('<div class="section-label">// INPUT PARAMETERS</div>', unsafe_allow_html=True)
    entry = ml_engine.get_selected_model_entry()
    if entry is None or entry["model"] is None:
        st.warning("No model selected. Choose a model in the sidebar.")
        return

    model = entry["model"]
    model_name = entry["name"]
    features = ml_engine.get_model_input_features(model)
    ocean_options = ml_engine.get_ocean_proximity_options(model)

    values, submitted = _render_input_form(features, ocean_options)

    if not submitted:
        return

    # Validate required inputs.
    missing = [
        f for f in features
        if not config.FEATURE_SPECS.get(f, {}).get("optional", True) and values.get(f) is None
    ]
    if missing:
        st.error("Please provide values for: " + ", ".join(missing))
        return

    ocean_proximity = values.get("ocean_proximity")
    if ocean_proximity is not None and ocean_proximity not in ocean_options:
        st.error(
            "Ocean Proximity must be one of: " + ", ".join(ocean_options)
        )
        return

    # Build the input values; missing optional values become NaN
    # so the fitted imputer in the saved pipeline handles them.
    input_values = {}
    for feature in features:
        value = values.get(feature)
        input_values[feature] = None if value is None else value
    input_values = _add_engineered_features(input_values)

    try:
        prediction = ml_engine.predict_house_price(model, input_values)
    except Exception as exc:
        st.error(f"Prediction failed: {exc}")
        return

    metrics = config.get_metrics_for(model_name)

    st.markdown('<div class="section-label">// PREDICTION GENERATED</div>', unsafe_allow_html=True)
    price_col, info_col = st.columns([2, 1])
    with price_col:
        st.markdown(
            f'<div class="result-card"><div class="result-label">Estimated median house value</div>'
            f'<div class="result-price">${prediction:,.0f}</div>'
            f'<div class="result-note">Generated by the {model_name} pipeline</div></div>',
            unsafe_allow_html=True,
        )
    with info_col:
        metric_card("Model", model_name)
        metric_card("Model R²", config.format_metric(metrics["r2"], "r2"))

    st.markdown(
        "Predicted values are estimates generated by a Machine Learning "
        "model and should not be considered actual property valuations."
    )
