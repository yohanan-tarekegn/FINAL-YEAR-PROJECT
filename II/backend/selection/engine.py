"""The match score. Pure functions: no database writes, no language model.

    match score = sum(weight x criterion score) / sum(weight)      over the criteria that could be checked

Criterion scores are between 0 and 1:
  subject         the student's result as a fraction of its maximum (the mean when the subject came from several sources)
  interest        1 if the student chose the topic as an interest, else 0
  strength        1 if the student chose it as a strength, else 0 (a topic chosen as a weakness is reported against the option)
  minimum_result  1 if the student's result in percent reaches the officially published minimum, else 0
A subject or minimum criterion with no result entered cannot be checked: it is left out of both sums and shown as not checked."""
from decimal import Decimal

from django.conf import settings

ZERO = Decimal('0')


def _percent(results):
    """subject -> mean result as a fraction (0 to 1) over all sources entered for it."""
    by = {}
    for r in results:
        by.setdefault(r['subject'], []).append(Decimal(r['score']) / Decimal(r['maximum_score']))
    return {k: sum(v) / len(v) for k, v in by.items()}


def score_option(criteria, results, interests, strengths, weaknesses):
    """criteria: dicts with criterion_type, criterion_value, minimum_score, weight. Returns the score, the checked share of the
    weight, and the reasons for and against."""
    fractions = _percent(results)
    total = checked = weighted = ZERO
    pros, cons, unchecked = [], [], []
    for c in criteria:
        w, kind, value = Decimal(c['weight']), c['criterion_type'], c['criterion_value']
        total += w
        if kind in ('subject', 'minimum_result'):
            if value not in fractions:
                unchecked.append(value)
                continue
            frac = fractions[value]
            if kind == 'subject':
                s = frac
                (pros if frac >= Decimal('0.6') else cons).append(f'Your {value} result is {round(frac * 100)}%.')
            else:
                need = Decimal(c['minimum_score'])
                s = Decimal(1) if frac * 100 >= need else ZERO
                (pros if s else cons).append(f'Your {value} result of {round(frac * 100)}% '
                                             f'{"reaches" if s else "is below"} the published minimum of {need.normalize():f}%.')
        elif kind == 'interest':
            s = Decimal(1) if value in interests else ZERO
            (pros if s else cons).append(f'{value} is {"one of" if s else "not among"} your interests.')
        else:
            s = Decimal(1) if value in strengths else ZERO
            if value in weaknesses:
                cons.append(f'You listed {value} as a weakness.')
            elif s:
                pros.append(f'{value} is one of your strengths.')
            else:
                cons.append(f'{value} is not among your strengths.')
        checked += w
        weighted += w * s
    score = (weighted / checked) if checked else None
    return {'score': None if score is None else score.quantize(Decimal('0.001')),
            'coverage': ZERO if total == 0 else (checked / total).quantize(Decimal('0.001')),
            'for': pros, 'against': cons, 'not_checked': sorted(set(unchecked))}


def min_coverage():
    return Decimal(str(getattr(settings, 'SELECTION_MIN_COVERAGE', '0.5')))


def rank(options, results, interests, strengths, weaknesses):
    """options: [(option, [criteria dicts])]. Returns ranked rows, or None when no option has enough of its criteria checked."""
    scored = []
    for option, criteria in options:
        r = score_option(criteria, results, interests, strengths, weaknesses)
        if r['score'] is not None and r['coverage'] >= min_coverage():
            scored.append((option, r))
    if not scored:
        return None
    scored.sort(key=lambda x: (-x[1]['score'], x[0].name))
    return scored
