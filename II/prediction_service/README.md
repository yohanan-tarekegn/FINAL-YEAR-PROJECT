# Prediction service

A small FastAPI app that the Django backend calls to get course-level and semester-level estimates. It runs on its own, in its own folder, with its own requirements.

- **It stores nothing and logs no inputs or results.** It never receives a name, email address or student number; it accepts only the numeric inputs listed in `app/main.py` and refuses anything else.
- **It is called only by Django**, with the shared secret in the `X-Service-Key` header (`PREDICTION_SERVICE_KEY`, set in the environment, never committed).
- **There is no trained model yet.** No training data exists, so `app/model.py` `load_model()` returns `None` and every prediction call answers `503 No approved model is loaded`. No accuracy figure is claimed anywhere. When a model has been trained and evaluated on real data and approved, load it in `load_model()` and add a matching approved `ModelVersion` row in Django.
- **Development stub:** `PREDICTION_ENABLE_SAMPLE_STUB=true` makes the service answer with a fictional model whose version label is `sample-0.1`. It is off by default, it was not trained on anything, and the web app shows "Sample data" next to its results. Never enable it in production.

## Run it

```bash
python -m venv .venv && .venv/bin/pip install -r requirements.txt
PREDICTION_SERVICE_KEY=dev-only-secret PREDICTION_ENABLE_SAMPLE_STUB=true .venv/bin/uvicorn app.main:app --port 8001
```

Tell Django where it is (backend environment): `PREDICTION_SERVICE_URL=http://localhost:8001` and the same `PREDICTION_SERVICE_KEY`.

## Test it

```bash
.venv/bin/pip install -r requirements-dev.txt && .venv/bin/pytest
```

## Contract

`POST /v1/predict` with `{"task": "course_level" | "semester_level", "features": {...}}` answers `{"version_label", "risk_probability", "predicted_gpa", "indicators": [{"feature_name", "direction", "contribution", "is_external"}]}`. `GET /health` reports whether a model is loaded.
