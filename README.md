# California House Price Prediction

A Streamlit app that applies several trained regression models to the
California Housing dataset to predict `median_house_value` from housing
features. Users select a model in the sidebar and can explore the
dashboard, make predictions, view model performance, and see feature
correlations.

## Features

- **Sidebar navigation** between five pages:
  - **Dashboard** – metric cards (selected model, available models, MAE, R²) and an explanation of the prediction system.
  - **House Price Prediction** – input form for the selected model's features, with optional fields left empty to use the training median imputation.
  - **Model Performance** – per-model MAE and R² comparison.
  - **Correlation Analysis** – feature correlation heatmap and explanations.
  - **About Project** – project details.
- **Model discovery** – `.pkl` files in `Models/` (singular `Model/` also accepted) are loaded lazily; each must be a fitted scikit-learn `Pipeline` (preprocessing + estimator). Only fully loadable models are selectable.
- **Input feature specs** in `config.py` define widgets (number inputs, sliders, select) and validation bounds per feature. Optional features (e.g. derived ratios) may be left empty.
- **Reproducible predictions** – preprocessing is reused from the saved pipeline; nothing is refit on user input.

## Project structure

```
app.py                  # entry point: sidebar navigation, model selection
config.py               # paths, model metrics, feature specs (widget kinds, bounds, defaults)
ml_engine.py            # model discovery/loading, prediction, heatmap/image lookup
pages/
  dashboard.py          # Dashboard page
  prediction.py         # House Price Prediction page (input form + prediction)
  performance.py        # Model Performance page
  correlation.py        # Correlation Analysis page
  about.py              # About Project page
Models/                 # saved .pkl pipelines
Images/                 # heatmap and other images
```

## Setup

Python 3.12+ recommended.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Usage

1. Start the app: `streamlit run app.py`.
2. Pick a model in the sidebar (models appear only if their `.pkl` loads).
3. Navigate pages via the sidebar. On **House Price Prediction**, fill the required inputs; optional ones can be left empty to use the training median imputation. Press **Predict house price**.

## Configuration notes

- `config.FEATURE_SPECS` maps each input feature to a widget spec:
  - `kind`: `"number"` (number input), `"slider"`, or `"select"`.
  - `min` / `max`: optional bounds for number inputs and sliders. Features without them (currently only `total_rooms`) accept any value.
  - `optional`: `True` allows empty input (treated as missing/NaN and imputed by the fitted pipeline).
- `config.MODEL_METRICS` holds manually maintained MAE/R² per model display name.
- Model selection is stored in session state under the key `selected_model`.

## Dependencies

`streamlit>=1.40`, `scikit-learn==1.9.1`, `pandas`, `numpy`, `matplotlib`, `pillow` (see `requirements.txt`).

## License

For personal/educational use.
