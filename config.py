"""Central configuration for the Streamlit application.

This module only holds constants and small helpers: project paths,
the manually maintained model metrics, and metadata about the input
features expected by the trained models.
"""

from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent

# Directories that may contain model files and heatmap images.
# The project currently uses "Models" and "Images"; the singular
# variants are also accepted so the app keeps working if the
# directory names change.
MODEL_DIRS = [PROJECT_DIR / "Model", PROJECT_DIR / "Models"]
IMAGE_DIRS = [PROJECT_DIR / "Image", PROJECT_DIR / "Images"]

# Manually maintained evaluation metrics.
# Key: model display name (see display_name_from_filename()).
# Value: {"mae": <float or None>, "r2": <float or None>}
# Add new entries here (or new keys) whenever you train another model.
MODEL_METRICS = {
    "Linear Regression": {"mae": 47394.49, "r2": 0.6810},
    "SGD Regressor": {"mae": None, "r2": None},
    "Ridge Regression": {"mae": None, "r2": None},
    "Lasso Regression": {"mae": None, "r2": None},
    "ElasticNet": {"mae": None, "r2": None},
    "Decision Tree Regressor": {"mae": None, "r2": None},
    "Random Forest Regressor": {"mae": None, "r2": None},
    "Gradient Boosting Regressor": {"mae": None, "r2": None},
}

# Fallback input feature order, used when a model does not expose
# feature names (e.g. a model trained on a plain numpy array).
DEFAULT_INPUT_FEATURES = [
    "longitude",
    "latitude",
    "housing_median_age",
    "total_rooms",
    "total_bedrooms",
    "population",
    "households",
    "median_income",
    "ocean_proximity",
    "rooms_per_household",
    "population_per_household",
    "rooms_per_person",
    "bedrooms_per_room",
    "population_per_room",
    "income_squared",
]

# Default ocean_proximity options, used only when no model is loaded
# to inspect the fitted OneHotEncoder categories.
DEFAULT_OCEAN_PROXIMITY = [
    "<1% ocean",
    "INLAND",
    "ISLAND",
    "NEAR BAY",
    "NEAR OCEAN",
]

# Widget configuration for each input feature.
# kind is one of: "number", "slider", "select".
# "optional": True means the widget may be left empty; the value is
# then treated as missing and the fitted imputer in the saved
# pipeline replaces it, exactly like during training.
FEATURE_SPECS = {
    "longitude": {
        "label": "Longitude",
        "kind": "number",
        "min": -124.5,
        "default": -118.02,
        "optional": False,
    },
    "latitude": {
        "label": "Latitude",
        "kind": "number",
        "min": 32.0,
        "default": 33.93,
        "optional": False,
    },
    "housing_median_age": {
        "label": "Housing Median Age",
        "kind": "slider",
        "min": 1,
        "default": 35,
        "optional": False,
    },
    "total_rooms": {
        "label": "Total Rooms",
        "kind": "number",
        "default": 2400,
        "optional": False,
    },
    "total_bedrooms": {
        "label": "Total Bedrooms",
        "kind": "number",
        "min": 0,
        "default": 398,
        "optional": False,
    },
    "population": {
        "label": "Population",
        "kind": "number",
        "min": 0,
        "default": 1218,
        "optional": False,
    },
    "households": {
        "label": "Households",
        "kind": "number",
        "min": 1,
        "default": 408,
        "optional": False,
    },
    "median_income": {
        # The dataset stores income in units of $10,000 (for example, 3.87
        # means approximately $38,700), not as a raw dollar amount.
        "label": "Median Income ($10,000 units)",
        "kind": "number",
        "min": 0.0,
        "default": 4.1312,
        "optional": False,
    },
    "ocean_proximity": {
        "label": "Ocean Proximity",
        "kind": "select",
        "options": None,  # filled from the loaded model
        "optional": False,
    },
    "rooms_per_household": {
        "label": "Rooms Per Household",
        "kind": "number",
        "min": 0,
        "default": 5.882352941176471,
        "optional": True,
    },
    "population_per_household": {
        "label": "Population Per Household",
        "kind": "number",
        "min": 0,
        "default": 2.985294117647059,
        "optional": True,
    },
    "rooms_per_person": {
        "label": "Rooms Per Person",
        "kind": "number",
        "min": 0,
        "default": 1.9704433497536946,
        "optional": True,
    },
    "bedrooms_per_room": {
        "label": "Bedrooms Per Room",
        "kind": "number",
        "min": 0,
        "default": 0.16583333333333333,
        "optional": True,
    },
    "population_per_room": {
        "label": "Population Per Room",
        "kind": "number",
        "min": 0,
        "default": 0.5075,
        "optional": True,
    },
    "income_squared": {
        "label": "Income Squared",
        "kind": "number",
        "min": 0.0,
        "default": 17.06681344,
        "optional": True,
    },
}

# Logical groups of input features for the prediction form.
FEATURE_GROUPS = [
    ("Location", ["longitude", "latitude"]),
    (
        "Housing",
        [
            "housing_median_age",
            "total_rooms",
            "total_bedrooms",
            "population",
            "households",
            "median_income",
            "ocean_proximity",
        ],
    ),
    (
        "Derived features (calculated from the housing inputs)",
        [
            "rooms_per_household",
            "population_per_household",
            "rooms_per_person",
            "bedrooms_per_room",
            "population_per_room",
            "income_squared",
        ],
    ),
]


def display_name_from_filename(filename):
    """Derive a display name from a model file name.

    Examples:
        california_housing_linear_regression.pkl -> Linear Regression
        ridge_regression.pkl                       -> Ridge Regression
        elastic_net.pkl                             -> ElasticNet
    """
    stem = Path(filename).stem.strip().lower()
    for prefix in ("california_housing_", "calhousing_"):
        if stem.startswith(prefix):
            stem = stem[len(prefix):]
            break
    if "linear_regression" in stem or stem.startswith("linear"):
        return "Linear Regression"
    if "ridge" in stem:
        return "Ridge Regression"
    if "lasso" in stem:
        return "Lasso Regression"
    if "elastic" in stem:
        return "ElasticNet"
    if "sgd" in stem:
        return "SGD Regressor"
    if "random_forest" in stem or stem.startswith("random"):
        return "Random Forest Regressor"
    if "gradient" in stem or "boost" in stem:
        return "Gradient Boosting Regressor"
    if "decision" in stem or stem.startswith("tree"):
        return "Decision Tree Regressor"
    # Fallback: humanize the stem.
    pretty = stem.replace("_", " ").replace("-", " ").strip()
    return pretty.title() if pretty else Path(filename).stem


def get_metrics_for(name):
    """Return the manually maintained metrics for a model display name."""
    return MODEL_METRICS.get(name, {"mae": None, "r2": None})


def format_metric(value, kind):
    """Format a metric for display.

    Missing metrics are shown as "Not available" (never as zero).
    """
    if value is None:
        return "Not available"
    if kind == "mae":
        return f"${value:,.2f}"
    return f"{value:.2%}"
