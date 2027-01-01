"""The model behind the service.

There is NO trained model yet (no training data exists), so `load_model()` returns None and the service answers 503
"no approved model". When a model has been trained on real data, evaluated and approved, it is loaded here.

The development stub below is fictional. It is used only when PREDICTION_ENABLE_SAMPLE_STUB=true, its version label starts
with "sample-", and it was not trained or evaluated on anything. It must never be used to show real students a result.
"""
import os

STUB_LABEL = 'sample-0.1'


def _clamp(x, low, high):
    return max(low, min(high, x))


def _num(features, name, default=0.0):
    v = features.get(name)
    return float(v) if isinstance(v, (int, float)) else default


class SampleStub:
    version_label = STUB_LABEL

    def predict(self, task, features):
        if task == 'course_level':
            fraction = _num(features, 'scored_fraction', 0.5)
            p = _clamp(0.9 - 0.8 * fraction + 0.05 * (_num(features, 'course_difficulty', 2) - 2) + 0.05 * (_num(features, 'attempt_number', 1) - 1), 0.0, 1.0)
            indicators = [('scored_fraction', 'lowers' if fraction >= 0.5 else 'raises', abs(fraction - 0.5)),
                          ('course_difficulty', 'raises', 0.05 * abs(_num(features, 'course_difficulty', 2) - 2))]
            return {'risk_probability': round(p, 3), 'predicted_gpa': None, 'indicators': _fmt(indicators)}
        prior, mean = _num(features, 'prior_semester_gpa', 2.0), _num(features, 'mean_scored_fraction', 0.5)
        gpa = _clamp(0.5 * prior + 0.5 * (mean * 4), 0.0, 4.0)
        return {'risk_probability': None, 'predicted_gpa': round(gpa, 2),
                'indicators': _fmt([('prior_semester_gpa', 'raises' if prior >= 2 else 'lowers', abs(prior - 2) / 4),
                                    ('mean_scored_fraction', 'raises' if mean >= 0.5 else 'lowers', abs(mean - 0.5))])}


def _fmt(rows):
    return [{'feature_name': n, 'direction': d, 'contribution': round(c, 4), 'is_external': False} for n, d, c in rows if c > 0]


def load_model():
    if os.environ.get('PREDICTION_ENABLE_SAMPLE_STUB', '').lower() == 'true':
        return SampleStub()
    return None
