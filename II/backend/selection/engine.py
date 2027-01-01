"""The match score and the entry point estimate of selection advice (Tables 4.8 and 4.9). Pure functions: no database writes.

    match = results x 50% + interests matched x 30% + strengths matched x 20% - 10 points if a stated weakness is important

  results            the weighted mean of the student's results in the option's result subjects (subject weights of the option). When a
                     subject has results from two sources, the sources count by the shares in settings.SELECTION_RULES.
  interests matched  the share of the student's interests that belong to the option (its interest topics)
  strengths matched  the share of the main strengths of the option (its strength topics) that the student has
  weakness           -10 points once, when a weakness of the student is one of the main strengths of the option
A score below 0 is shown as 0. A subject with no result entered cannot be checked: it is left out of the results part and listed as
not checked. The entry point estimate is separate and never part of the match score."""
from decimal import ROUND_HALF_UP, Decimal

from django.conf import settings

ZERO, ONE, HUNDRED = Decimal('0'), Decimal('1'), Decimal('100')


def rules():
    return settings.SELECTION_RULES


def rule_version():
    return rules()['version']


def source_weights(stage):
    return rules()['first_year_sources' if stage == 1 else 'pre_engineering_sources']


def _fractions(results, weights):
    """subject -> weighted mean result as a fraction (0 to 1) over the sources entered for it."""
    by = {}
    for r in results:
        by.setdefault(r['subject'], []).append((Decimal(r['score']) / Decimal(r['maximum_score']),
                                                (weights or {}).get(r.get('source'), ONE)))
    return {k: sum(f * w for f, w in v) / sum(w for _, w in v) for k, v in by.items()}


def score_option(criteria, results, interests, strengths, weaknesses, weights=None):
    """criteria: dicts with criterion_type, criterion_value, minimum_score, weight. Returns the score (0 to 1) or None when no result
    subject of the option could be checked, the checked share of the subject weight, the parts in points, and the reasons."""
    r = rules()
    fractions = _fractions(results, weights)
    subjects = [c for c in criteria if c['criterion_type'] == 'subject']
    topics = lambda kind: {c['criterion_value'] for c in criteria if c['criterion_type'] == kind}  # noqa: E731
    pros, cons, unchecked = [], [], []
    total = sum((Decimal(c['weight']) for c in subjects), ZERO)
    checked = weighted = ZERO
    for c in subjects:
        value, w = c['criterion_value'], Decimal(c['weight'])
        if value not in fractions:
            unchecked.append(value)
            continue
        checked += w
        weighted += w * fractions[value]
        (pros if fractions[value] >= Decimal('0.6') else cons).append(f'Your {value} result is {round(fractions[value] * 100)}%.')
    for c in criteria:  # a minimum that the university published is shown as a reason; it is not part of the score
        if c['criterion_type'] == 'minimum_result' and c['criterion_value'] in fractions:
            need, frac = Decimal(c['minimum_score']), fractions[c['criterion_value']]
            ok = frac * 100 >= need
            (pros if ok else cons).append(f'Your {c["criterion_value"]} result of {round(frac * 100)}% '
                                          f'{"reaches" if ok else "is below"} the published minimum of {need.normalize():f}%.')
    coverage = ZERO if total == 0 else checked / total
    if checked == 0:
        return {'score': None, 'coverage': ZERO, 'for': pros, 'against': cons, 'not_checked': sorted(set(unchecked)), 'parts': None}

    results_part = weighted / checked
    own_interests, option_interests = set(interests), topics('interest')
    matched = own_interests & option_interests
    interest_part = Decimal(len(matched)) / len(own_interests) if own_interests else ZERO
    main = topics('strength')
    have = main & set(strengths)
    strength_part = Decimal(len(have)) / len(main) if main else ZERO
    hurt = sorted(main & set(weaknesses))

    parts = {'results': results_part * r['results'] * HUNDRED, 'interests': interest_part * r['interests'] * HUNDRED,
             'strengths': strength_part * r['strengths'] * HUNDRED, 'weakness': -(r['weakness_penalty'] * HUNDRED) if hurt else ZERO}
    score = max(ZERO, sum(parts.values(), ZERO) / HUNDRED)
    if own_interests:
        pros.append(f'{len(matched)} of your {len(own_interests)} interests belong to this option.') if matched else cons.append('None of your interests belong to this option.')
    else:
        cons.append('You chose no interests, so this part of the score is 0.')
    if main:
        (pros if have else cons).append(f'You have {len(have)} of the {len(main)} main strengths of this option ({", ".join(sorted(main))}).')
    for t in hurt:
        cons.append(f'You listed {t} as a weakness, and it is important for this option (-{(r["weakness_penalty"] * HUNDRED).normalize():f} points).')
    return {'score': score.quantize(Decimal('0.001'), rounding=ROUND_HALF_UP), 'coverage': coverage.quantize(Decimal('0.001')), 'for': pros, 'against': cons,
            'not_checked': sorted(set(unchecked)), 'parts': {k: float(v.quantize(Decimal('0.1'))) for k, v in parts.items()}}


def min_coverage():
    return Decimal(str(getattr(settings, 'SELECTION_MIN_COVERAGE', '0.5')))


def rank(options, results, interests, strengths, weaknesses, weights=None):
    """options: [(option, [criteria dicts])]. Returns ranked (option, row) pairs by match score only, or None when no option has
    enough of its result subjects checked."""
    scored = []
    for option, criteria in options:
        row = score_option(criteria, results, interests, strengths, weaknesses, weights)
        if row['score'] is not None and row['coverage'] >= min_coverage():
            scored.append((option, row))
    if not scored:
        return None
    scored.sort(key=lambda x: (-x[1]['score'], x[0].name))
    return scored


def entry_estimate(entries, student_points):
    """entries: (entry_year, points, maximum_points, measurement) of one option. Only years measured in the same way (same measurement and
    maximum) as the newest year are compared. With fewer than three comparable years the past values are returned without an estimate.
    The estimate is the weighted mean of the last three years (weights 1, 2, 3, newest largest); the range is the estimate plus or minus the
    largest change between two consecutive years (Table 4.9)."""
    need = rules()['entry_years']
    rows = sorted(entries, key=lambda e: e[0])
    if not rows:
        return {'measurement': None, 'maximum': None, 'years': [], 'estimate': None, 'low': None, 'high': None, 'result': 'not_estimated'}
    newest = rows[-1]
    same = [e for e in rows if e[3].lower() == newest[3].lower() and e[2] == newest[2]]
    out = {'measurement': newest[3], 'maximum': float(newest[2]), 'years': [{'year': e[0], 'points': float(e[1])} for e in same],
           'estimate': None, 'low': None, 'high': None, 'result': 'not_estimated'}
    if len(same) < need:
        return out
    last = same[-need:]
    weights = range(1, need + 1)
    estimate = sum(Decimal(e[1]) * w for e, w in zip(last, weights)) / sum(weights)
    change = max(abs(Decimal(b[1]) - Decimal(a[1])) for a, b in zip(last, last[1:]))
    q = Decimal('0.01')
    low, high = (estimate - change).quantize(q), (estimate + change).quantize(q)
    out.update(estimate=float(estimate.quantize(q)), low=float(low), high=float(high))
    if student_points is not None:
        p = Decimal(student_points)
        out['result'] = 'above' if p > high else 'below' if p < low else 'within'
    return out
