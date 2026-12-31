import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)
KEY = {'X-Service-Key': 'test-key'}
COURSE = {'task': 'course_level', 'features': {'scored_fraction': 0.4, 'prior_cgpa': None, 'attempt_number': 1}}


@pytest.fixture(autouse=True)
def env(monkeypatch):
    monkeypatch.setenv('PREDICTION_SERVICE_KEY', 'test-key')
    monkeypatch.delenv('PREDICTION_ENABLE_SAMPLE_STUB', raising=False)


def test_without_a_trained_model_the_service_says_so_and_gives_no_number():
    res = client.post('/v1/predict', json=COURSE, headers=KEY)
    assert res.status_code == 503
    assert 'risk_probability' not in res.json()
    assert client.get('/health').json() == {'status': 'ok', 'model_loaded': False, 'sample': False}


def test_stub_is_off_by_default_and_labelled_sample_when_enabled(monkeypatch):
    monkeypatch.setenv('PREDICTION_ENABLE_SAMPLE_STUB', 'true')
    res = client.post('/v1/predict', json=COURSE, headers=KEY)
    assert res.status_code == 200
    body = res.json()
    assert body['version_label'].startswith('sample-')
    assert 0 <= body['risk_probability'] <= 1 and body['predicted_gpa'] is None
    semester = client.post('/v1/predict', json={'task': 'semester_level', 'features': {'prior_semester_gpa': 3.0, 'mean_scored_fraction': 0.7}}, headers=KEY).json()
    assert 0 <= semester['predicted_gpa'] <= 4 and semester['risk_probability'] is None
    assert client.get('/health').json()['sample'] is True


def test_secret_key_is_required():
    assert client.post('/v1/predict', json=COURSE).status_code == 401
    assert client.post('/v1/predict', json=COURSE, headers={'X-Service-Key': 'wrong'}).status_code == 401


def test_no_key_configured_refuses_everything(monkeypatch):
    monkeypatch.delenv('PREDICTION_SERVICE_KEY')
    assert client.post('/v1/predict', json=COURSE, headers=KEY).status_code == 503


@pytest.mark.parametrize('features', [{'student_name': 1}, {'email': 1}, {'student_number': 5}, {'scored_fraction': 'abc'}])
def test_identifiers_and_non_numbers_are_refused(features, monkeypatch):
    monkeypatch.setenv('PREDICTION_ENABLE_SAMPLE_STUB', 'true')
    assert client.post('/v1/predict', json={'task': 'course_level', 'features': features}, headers=KEY).status_code == 422


def test_unknown_task_and_extra_fields_are_refused(monkeypatch):
    monkeypatch.setenv('PREDICTION_ENABLE_SAMPLE_STUB', 'true')
    assert client.post('/v1/predict', json={'task': 'other', 'features': {}}, headers=KEY).status_code == 422
    assert client.post('/v1/predict', json={**COURSE, 'name': 'x'}, headers=KEY).status_code == 422
