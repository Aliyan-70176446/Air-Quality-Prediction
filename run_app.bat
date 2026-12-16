@echo off
title AeroSense AI - Air Quality Prediction
cd /d "%~dp0"
if not exist "models\air_quality_model.joblib" py backend\train_model.py
py -m uvicorn backend.app:app --host 127.0.0.1 --port 8001
pause
