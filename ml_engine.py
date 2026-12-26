"""Model discovery, loading, and prediction helpers.

The saved ``.pkl`` files contain complete fitted scikit-learn
Pipelines (preprocessing + estimator). Because the preprocessing
objects are already fitted and serialized inside the pipeline, they
are reused as-is: no preprocessing step is ever fit on user input.

Only models whose file exists and whose pickle loads successfully are
treated as available; everything else is reported as an error.
"""

from pathlib import Path
import pickle

import numpy as np
import pandas as pd
import streamlit as st
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

import config


# ---------------------------------------------------------------------------
# Training data analytics
# ---------------------------------------------------------------------------

@st.cache_data
def load_training_data():
    """Load the CSV used for the housing model analytics page."""
    data_path = config.PROJECT_DIR / "Data" / "housing.csv"
    if not data_path.is_file():
        return None
    return pd.read_csv(data_path)


# ---------------------------------------------------------------------------
# Model discovery and loading
# ---------------------------------------------------------------------------

@st.cache_resource
def load_model(path_str):
    """Load a .pkl file and return the object it contains.

    Only objects that are scikit-learn Pipelines (preprocessing +
    estimator) can be used for prediction.
    """
    path = Path(path_str)
    with open(path, "rb") as f:
        obj = pickle.load(f)
    if not isinstance(obj, Pipeline):
        raise ValueError(
            f"{path.name} does not contain a scikit-learn Pipeline. "
            "Predictions require a complete pipeline "
            "(preprocessing steps + estimator)."
        )
    return obj


def find_model_files():
    """Return the sorted list of .pkl files in the project."""
    files = []
    for directory in config.MODEL_DIRS:
        if directory.is_dir():
            files.extend(sorted(directory.glob("*.pkl")))
    for path in sorted(config.PROJECT_DIR.glob("*.pkl")):
        if path not in files:
            files.append(path)
    seen = set()
    unique = []
    for path in files:
        if path not in seen:
            seen.add(path)
            unique.append(path)
    return unique


def get_available_models():
    """Discover model files and load the ones that work.

    Returns a list of dicts, one per discovered file:
      {"name": display name, "path": str, "model": Pipeline or None,
       "error": str or None}
    """
    models = []
    for path in find_model_files():
        name = config.display_name_from_filename(path)
        entry = {"name": name, "path": str(path), "model": None, "error": None}
        try:
            entry["model"] = load_model(str(path))
        except Exception as exc:  # corrupt file, wrong object, version mismatch, ...
            entry["error"] = f"{type(exc).__name__}: {exc}"
        models.append(entry)
    return models


def get_model(name):
    """Return the model entry for a display name (or None)."""
    for entry in get_available_models():
        if entry["name"] == name:
            return entry
    return None


# ---------------------------------------------------------------------------
# Selected model helpers
# ---------------------------------------------------------------------------

def get_selected_model_name():
    """Return the currently selected model display name (or None)."""
    if "selected_model" in st.session_state:
        return st.session_state["selected_model"]
    return None


def get_selected_model_entry():
    """Return the model entry for the selected model (or None)."""
    name = get_selected_model_name()
    if name is None:
        return None
    return get_model(name)


# ---------------------------------------------------------------------------
# Preprocessing / prediction
# ---------------------------------------------------------------------------

def get_model_input_features(model):
    """Input feature names expected by a model.

    Prefers the feature names recorded when the model was fitted with
    a DataFrame; falls back to the known California Housing features.
    """
    if hasattr(model, "feature_names_in_"):
        return list(model.feature_names_in_)
    return list(config.DEFAULT_INPUT_FEATURES)


def get_ocean_proximity_options(model):
    """Ocean Proximity categories from the fitted OneHotEncoder."""
    if not isinstance(model, Pipeline):
        return list(config.DEFAULT_OCEAN_PROXIMITY)
    for _name, step in model.steps:
        if not isinstance(step, ColumnTransformer):
            continue
        for t in step.transformers_:
            est = t[1]
            if isinstance(est, OneHotEncoder):
                return [str(c) for c in est.categories_[0]]
    return list(config.DEFAULT_OCEAN_PROXIMITY)


def build_feature_frame(values, features):
    """Build a one-row DataFrame with the model's expected input columns.

    Missing values (None) become NaN so the fitted imputer inside the
    pipeline replaces them, exactly like during training.
    """
    frame = pd.DataFrame(index=[0])
    for feature in features:
        value = values.get(feature, np.nan)
        if value is None:
            value = np.nan
        frame[feature] = value
    return frame


def predict_house_price(model, values):
    """Run the selected model on the user-provided values."""
    features = get_model_input_features(model)
    frame = build_feature_frame(values, features)
    predictions = model.predict(frame)
    return float(np.asarray(predictions).ravel()[0])


# ---------------------------------------------------------------------------
# Correlation heatmap
# ---------------------------------------------------------------------------

def find_image_files():
    """Return all image files found in the project directories."""
    candidates = []
    for directory in config.IMAGE_DIRS:
        if directory.is_dir():
            for pattern in ("*.png", "*.jpg", "*.jpeg"):
                candidates.extend(sorted(directory.glob(pattern)))
    for path in sorted(config.PROJECT_DIR.glob("*.png")):
        if path not in candidates:
            candidates.append(path)
    seen = set()
    unique = []
    for path in candidates:
        if path not in seen:
            seen.add(path)
            unique.append(path)
    return unique


def find_heatmap_image():
    """Locate the correlation heatmap image shipped in the project.

    Preference order:
      1. a file whose name mentions "heatmap";
      2. the only image found in the project directories;
      3. otherwise the first image whose name does not look like a map
         (the project's correlation heatmap is the one that is not a map).
    """
    candidates = find_image_files()
    for path in candidates:
        if "heatmap" in path.name.lower():
            return path
    if len(candidates) == 1:
        return candidates[0]
    for path in candidates:
        if "map" not in path.name.lower():
            return path
    return None
