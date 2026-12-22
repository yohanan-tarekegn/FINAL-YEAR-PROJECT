from rest_framework.exceptions import ValidationError
from rest_framework.views import exception_handler


def _first_message(errors):
    if isinstance(errors, dict):
        for value in errors.values():
            return _first_message(value)
    if isinstance(errors, (list, tuple)):
        return _first_message(errors[0]) if errors else None
    return str(errors)


def api_exception_handler(exc, context):
    """Add a `detail` message to validation errors, which is what the front end shows."""
    response = exception_handler(exc, context)
    if response is not None and isinstance(exc, ValidationError):
        errors = response.data
        if not (isinstance(errors, dict) and 'detail' in errors):
            response.data = {'detail': _first_message(errors) or 'The request could not be completed.', 'errors': errors}
    return response
