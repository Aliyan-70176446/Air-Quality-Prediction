# Air Quality Prediction — AeroSense AI

A machine-learning project that classifies air quality into Good, Moderate, Poor, or Hazardous categories using environmental and pollutant measurements.

## Project overview
- Dataset: 5,000 records and 9 input features.
- Target: `Air Quality` (multiclass classification).
- Models compared: Dummy baseline, Logistic Regression, Decision Tree, Random Forest, and Extra Trees.
- Selection: 5-fold stratified cross-validation using macro F1.
- Selected model in the supplied evaluation: Extra Trees.
- Held-out test accuracy: 95.3%; macro F1: 0.9308.

## Project structure
- `backend/`: FastAPI prediction API and model training script.
- `frontend/`: HTML, CSS, and JavaScript interface.
- `notebooks/`: Jupyter notebook for exploration, training, and evaluation.
- `reports/`: model evaluation report.
- `models/metrics.json`: recorded evaluation metrics.
- `tests/`: prediction smoke test.

## Setup
Use Python 3.10 or newer.

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

Place `updated_pollution_dataset.csv` in `data/`, then train the model:

```bash
python backend/train_model.py
```

Start the local web application:

```bash
uvicorn backend.app:app --host 127.0.0.1 --port 8001
```

Open http://127.0.0.1:8001.

## API
- `GET /api/health`
- `GET /api/metrics`
- `POST /api/predict`

## Important note about project assets
The trained Joblib model and dataset are not included in this GitHub upload. Add the original dataset as `data/updated_pollution_dataset.csv` and run the training command above to generate `models/air_quality_model.joblib` and refresh `models/metrics.json`.

## Limitations
This is an academic demonstration based on the supplied dataset. The model's scores do not guarantee performance in other locations, seasons, sensors, or measurement systems. It is not an official air-quality monitoring or medical tool.

## Contributors
- Syed Rayyan Gilani — SAP ID 70176570
- Aliyan Tanveer Baig — SAP ID 70176446
- Section: BSAI-5A
