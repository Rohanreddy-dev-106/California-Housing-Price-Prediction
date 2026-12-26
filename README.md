# California House Price Prediction

A Streamlit web application for exploring the California Housing dataset and estimating a California census block's median house value with a fitted scikit-learn regression pipeline.

> The directory is named `HousePreduction` in this repository. The project title uses the conventional spelling “House Price Prediction.”

## What this project does

The application combines a saved machine-learning model with an interactive analytics dashboard. Users can choose a trained model, enter housing information, generate an estimated median house value, compare displayed model metrics, inspect correlations, and review the project workflow.

The application does not retrain a model when a prediction is submitted. It loads the serialized fitted pipeline and reuses the preprocessing steps stored inside it.

## Main features

The sidebar provides five pages:

1. **System Dashboard** – selected model, available model count, input feature count, MAE, R², and workflow overview.
2. **Prediction Terminal** – input form for the selected pipeline and estimated house value output.
3. **Model Comparison** – displayed MAE and R² values for configured regression models.
4. **Data Analytics** – descriptive statistics, Pearson correlations, and interactive Plotly scatter plots from `Data/housing.csv`.
5. **Project Information** – project and implementation details.

### Model discovery

At startup, the app searches for `.pkl` files in `Models/`, `Model/`, and the project root. Each file must contain a fitted scikit-learn `Pipeline`. Files that fail to load are excluded from the selector and their errors are shown in the sidebar.

The repository currently includes `Models/california_housing_linear_regression.pkl`.

### Prediction behaviour

The selected pipeline is expected to contain the preprocessing and estimator used during training. The app builds a pandas DataFrame in the feature order expected by that pipeline and calls `predict`.

The form supports numeric inputs, sliders, and a select box for `ocean_proximity`. Derived features may be left empty and are calculated when possible:

| Derived feature | Calculation |
| --- | --- |
| `rooms_per_household` | `total_rooms / households` |
| `population_per_household` | `population / households` |
| `rooms_per_person` | `total_rooms / population` |
| `bedrooms_per_room` | `total_bedrooms / total_rooms` |
| `population_per_room` | `population / total_rooms` |
| `income_squared` | `median_income ** 2` |

Remaining optional missing values are passed to the fitted pipeline's imputer, assuming the pipeline was trained to handle them.

## Dataset

`Data/housing.csv` contains 20,640 rows and these columns:

| Column | Description |
| --- | --- |
| `longitude`, `latitude` | Geographic location of the block |
| `housing_median_age` | Median age of houses in the block |
| `total_rooms`, `total_bedrooms` | Total rooms and bedrooms |
| `population`, `households` | Block population and household count |
| `median_income` | Median income in $10,000 units |
| `median_house_value` | Target value in dollars |
| `ocean_proximity` | Categorical location group relative to the ocean |

The CSV is used for runtime analytics. The app does not fit a new model from it.

## Requirements

- Python 3.12 or a compatible version supported by the pinned scikit-learn release
- Streamlit 1.40 or newer
- scikit-learn 1.9.1, pandas, NumPy, Matplotlib, Pillow, and Plotly

See [`requirements.txt`](requirements.txt) for dependency declarations.

## Installation and local setup

From the project directory:

```bash
cd HousePreduction
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

On Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

## Run the application

With the virtual environment activated:

```bash
streamlit run app.py
```

Open the local URL printed by Streamlit, normally `http://localhost:8501`. Stop the server with `Ctrl+C`.

## Typical usage

1. Start Streamlit and select a model in the sidebar.
2. Open **Prediction Terminal**.
3. Enter the required location and housing values.
4. Leave derived fields blank to calculate them automatically.
5. Click **Execute Price Prediction**.
6. Review the estimate and model information.

`median_income` is not a raw annual dollar amount: `4.0` represents approximately $40,000.

## Project structure

```text
HousePreduction/
├── app.py                         # Streamlit entry point and navigation
├── config.py                      # Paths, feature metadata, and metrics
├── ml_engine.py                   # Data/model loading and prediction helpers
├── ui.py                          # Shared styling and UI components
├── app_pages/                     # Dashboard, prediction, analytics, etc.
├── Data/housing.csv               # California Housing dataset
├── Models/*.pkl                   # Serialized fitted pipelines
├── Images/                        # Heatmap and visual assets
├── .streamlit/config.toml         # Streamlit configuration
└── requirements.txt               # Python dependencies
```

## Configuration

Most configuration lives in `config.py`:

- `MODEL_DIRS` and `IMAGE_DIRS` define searched directories.
- `MODEL_METRICS` contains manually maintained MAE and R² display values.
- `DEFAULT_INPUT_FEATURES` provides fallback feature order.
- `FEATURE_SPECS` defines labels, widget types, defaults, bounds, and optional fields.
- `FEATURE_GROUPS` controls prediction-form sections.

### Adding a model

1. Train a fitted scikit-learn `Pipeline` containing all required preprocessing and the regression estimator.
2. Save it as a `.pkl` file in `Models/`.
3. Confirm its input names and data types match the form configuration.
4. Add its MAE and R² to `MODEL_METRICS` if metrics should be displayed.
5. Restart or refresh Streamlit.

A standalone estimator is not sufficient: the current app requires a complete fitted `Pipeline`.

## Evaluation metrics

- **MAE (Mean Absolute Error):** average absolute prediction error, in dollars here; lower is better.
- **R²:** variation explained relative to a baseline; higher is generally better.

Values in `MODEL_METRICS` are manually maintained and are not recomputed by the app. Document the dataset split and evaluation procedure whenever updating them.

## Troubleshooting

### No model appears

Confirm that a `.pkl` exists in `Models/`, `Model/`, or the project root, and that it contains a fitted scikit-learn `Pipeline`. Check the sidebar's **Model load details** for the exact error. Pickle files can also require the Python and scikit-learn versions used to create them.

### Analytics cannot load data

Confirm that `Data/housing.csv` exists relative to the project directory and run Streamlit from `HousePreduction`.

### Prediction fails after changing a model

Check that the new pipeline expects the feature names and data types supplied by `config.py` and `prediction.py`. Categorical values must match the fitted encoder's categories.

## Limitations and responsible use

- Predictions are estimates, not professional property valuations.
- No confidence interval or uncertainty estimate is currently provided.
- Displayed metrics may become stale when a model changes.
- Correlation is descriptive and does not establish causation.
- Historical training data may contain limitations or bias.
- Do not use an output as the sole basis for financial, lending, legal, or real-estate decisions.

## License

For personal and educational use. No separate open-source license is currently declared in this repository.
