"""The only code that talks to the prediction service. Student identity never goes in a call: only a task name and numeric inputs.
Nothing is logged here, so inputs and results stay out of logs."""
import json
import urllib.error
import urllib.request

from django.conf import settings


class ServiceUnavailable(Exception):
    """The service is not configured, stopped, slow, or answered with something unusable."""


class NoApprovedModel(ServiceUnavailable):
    """The service is running but has no model to use."""


def predict(task, features):
    url = getattr(settings, 'PREDICTION_SERVICE_URL', '')
    key = getattr(settings, 'PREDICTION_SERVICE_KEY', '')
    if not url or not key:
        raise ServiceUnavailable('not configured')
    req = urllib.request.Request(
        url.rstrip('/') + '/v1/predict', data=json.dumps({'task': task, 'features': features}).encode(), method='POST',
        headers={'Content-Type': 'application/json', 'X-Service-Key': key})
    try:
        with urllib.request.urlopen(req, timeout=float(getattr(settings, 'PREDICTION_SERVICE_TIMEOUT', 10))) as res:
            body = json.loads(res.read(1_000_000))
    except urllib.error.HTTPError as e:
        if e.code == 503:
            raise NoApprovedModel('no model') from None
        raise ServiceUnavailable(f'status {e.code}') from None
    except (urllib.error.URLError, TimeoutError, OSError, ValueError):
        raise ServiceUnavailable('unreachable') from None
    if not isinstance(body, dict):
        raise ServiceUnavailable('bad answer')
    return body
