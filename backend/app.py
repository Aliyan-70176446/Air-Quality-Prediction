"""FastAPI service for air-quality category prediction."""
from pathlib import Path
import json
import math
import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "models" / "air_quality_model.joblib"
METRICS_PATH = ROOT / "models" / "metrics.json"
if not MODEL_PATH.exists():
    raise RuntimeError("Model file missing. Run: python backend/train_model.py")

bundle = joblib.load(MODEL_PATH)
model = bundle["model"]
FEATURES = bundle["features"]
metrics = json.loads(METRICS_PATH.read_text())
app = FastAPI(title="Air Quality Prediction API", version="1.0.0")

class AirQualityInput(BaseModel):
    Temperature: float
    Humidity: float
    PM2_5: float = Field(..., alias="PM2.5")
    PM10: float
    NO2: float
    SO2: float
    CO: float
    Proximity_to_Industrial_Areas: float
    Population_Density: float
    class Config:
        populate_by_name = True

@app.get("/api/health")
def health():
    return {"status": "ok", "model": metrics["selected_model"]}

@app.get("/api/metrics")
def get_metrics():
    return metrics

@app.post("/api/predict")
def predict(payload: AirQualityInput):
    raw = payload.model_dump(by_alias=True)
    row = {name: raw[name] for name in FEATURES}
    if not all(math.isfinite(float(v)) for v in row.values()):
        raise HTTPException(status_code=422, detail="All input values must be finite numbers.")
    frame = pd.DataFrame([row], columns=FEATURES)
    predicted = str(model.predict(frame)[0])
    probabilities = {}
    if hasattr(model, "predict_proba"):
        probs = model.predict_proba(frame)[0]
        probabilities = {str(label): float(prob) for label, prob in zip(model.classes_, probs)}
    return {"prediction": predicted, "probabilities": probabilities,
            "model": metrics["selected_model"],
            "note": "Prediction is a model estimate based on the supplied dataset, not an official air-quality measurement."}

app.mount("/", StaticFiles(directory=ROOT / "frontend", html=True), name="frontend")
