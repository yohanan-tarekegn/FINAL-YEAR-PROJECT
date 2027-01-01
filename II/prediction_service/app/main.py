"""Prediction service. It is called only by the Django backend, holds no student data and stores nothing.

It never receives a name, email address or student number: only a task name and numeric inputs. Inputs and results are not
logged. Calls must carry the shared secret in the X-Service-Key header."""
import hmac
import os
from typing import Optional

from fastapi import Depends, FastAPI, Header, HTTPException
from pydantic import BaseModel, ConfigDict, field_validator

from . import model as model_module

TASKS = ('course_level', 'semester_level')
# The only inputs accepted. Anything else (for example a name or an identifier) is refused.
FEATURES = {
    'scored_fraction', 'scored_weight', 'prior_cgpa', 'course_difficulty', 'attempt_number', 'total_credits',
    'busiest_week', 'study_hours', 'attendance', 'external_factor_level',
    'prior_semester_gpa', 'courses_in_period', 'mean_scored_fraction',
}

app = FastAPI(title='Prediction service', docs_url=None, redoc_url=None, openapi_url=None)


def check_key(x_service_key: Optional[str] = Header(default=None)):
    expected = os.environ.get('PREDICTION_SERVICE_KEY', '')
    if not expected:
        raise HTTPException(503, 'The service has no secret key configured.')
    if x_service_key is None or not hmac.compare_digest(x_service_key.encode(), expected.encode()):
        raise HTTPException(401, 'Not allowed.')


class PredictIn(BaseModel):
    model_config = ConfigDict(extra='forbid')
    task: str
    features: dict[str, Optional[float]]

    @field_validator('task')
    @classmethod
    def _task(cls, v):
        if v not in TASKS:
            raise ValueError('unknown task')
        return v

    @field_validator('features')
    @classmethod
    def _features(cls, v):
        unknown = set(v) - FEATURES
        if unknown:
            raise ValueError('these inputs are not accepted')
        return v


@app.get('/health')
def health():
    m = model_module.load_model()
    return {'status': 'ok', 'model_loaded': m is not None, 'sample': isinstance(m, model_module.SampleStub)}


@app.post('/v1/predict', dependencies=[Depends(check_key)])
def predict(body: PredictIn):
    m = model_module.load_model()
    if m is None:
        raise HTTPException(503, 'No approved model is loaded.')
    out = m.predict(body.task, body.features)
    return {'version_label': m.version_label, **out}
