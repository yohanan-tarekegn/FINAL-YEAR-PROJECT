"""Rule-based academic advice (SUC-007, FR-33 to FR-39). No language model and no invented rules.

Each piece of advice is built from the student's own entered data, the published curriculum, the stored external factors and,
where one exists, the latest stored prediction. It states the rules and data it is based on. Where no verified rule covers the
case, or the case is serious, it tells the student to speak with the lecturer or the department (FR-38).

The part of the advice that comes from external factors always follows FACTOR_MARKER, so that it can be cut off when a lecturer
views the history and the student did not share the factor.
"""
from academic.models import AcademicPeriod, AssessmentMark, ExternalFactor, Prerequisite, StudentCourse
from predictions.models import PredictionResult
from students import records, workload

RULE_VERSION = 'advice-rules-1'  # kept with each piece of advice (FR-35)
FACTOR_MARKER = '\n\n[External factors] '
SPEAK = 'Please speak with the lecturer of this course or with your department about it.'
CATEGORY = {'illness': 'illness', 'family': 'a family matter', 'financial': 'a financial matter', 'work': 'work', 'housing': 'housing',
            'internet_power': 'internet or power', 'other': 'another matter'}
LEVEL = {0: 'none', 1: 'a little', 2: 'a lot', 3: 'very serious'}


class AdviceError(Exception):
    pass


def _period():
    return AcademicPeriod.objects.filter(status=AcademicPeriod.OPEN).order_by('-start_date').first()


def _factors(student, period):
    return list(ExternalFactor.objects.filter(student=student, academic_period=period)) if period else []


def _factor_paragraph(factors):
    """FR-36. Only category and level are known. A high level also points to a trusted or responsible person (SUC-007)."""
    factors = [f for f in factors if f.impact_level > 0]
    if not factors:
        return ''
    said = '; '.join(', '.join(CATEGORY[c] for c in f.category_list) + f' (effect: {LEVEL[f.impact_level]})' for f in factors)
    text = f'You told the system that {said} affects your studies this period. This is taken into account by suggesting that you plan the load with care and talk to your lecturers early.'
    if any(f.impact_level == 3 for f in factors):
        text += ' Because the effect is high, please also speak with a person you trust or a responsible person at the university, such as a lecturer or the department head.'
    return FACTOR_MARKER + text


def _prereq_status(progress_by_code, course):
    """met / unmet / unchecked for each prerequisite of `course`."""
    out = []
    for p in Prerequisite.objects.filter(course=course).select_related('prerequisite_course'):
        code = p.prerequisite_course.course_code
        state = progress_by_code.get(code, {}).get('status', 'outstanding')
        out.append((code, 'met' if state == 'completed' else 'unchecked' if state == 'result_entered' else 'unmet'))
    return out


def _latest_prediction(student, student_course):
    return (PredictionResult.objects.filter(prediction_request__student=student, prediction_request__student_course=student_course,
                                            prediction_request__request_status='completed', prediction_request__model_version__is_approved=True)
            .select_related('prediction_request__model_version').prefetch_related('indicators').order_by('-created_at').first())


def _indicator_text(prediction):
    from predictions.features import FEATURE_TEXT
    raised = [FEATURE_TEXT[i.feature_name] for i in prediction.indicators.all() if i.direction == 'raises' and not i.is_external]
    return (' What raised the estimate: ' + ', '.join(raised[:3]) + '.') if raised else ''


def course_risk(student, sc):
    course = sc.course_offering.course
    progress = {c['course_code']: c for c in records.progress(student)['courses']}
    basis = ['Your own entered marks and assessment dates for this course', 'The published curriculum prerequisites of the course']
    lines = []
    marks = list(AssessmentMark.objects.filter(student_course=sc).order_by('due_at'))
    scored = [m for m in marks if m.mark is not None]
    if scored:
        weight, got = sum(float(m.weight) for m in scored), sum(float(m.mark) for m in scored)
        lines.append(f'You have entered marks worth {weight:g} of the course marks and scored {got:g} of them.')
    elif marks:
        lines.append('You have entered the assessments of this course but no marks yet.')
    else:
        lines.append('You have not entered any assessments for this course yet, so there is little to base advice on.')
    upcoming = [m for m in marks if m.mark is None and m.due_at]
    if upcoming:
        lines.append('Assessments still waiting for a mark: ' + ', '.join(
            f'{m.assessment_type} ({m.due_at:%d %b})' for m in upcoming[:5]) + '.')
    unmet = [c for c, s in _prereq_status(progress, course) if s == 'unmet']
    unchecked = [c for c, s in _prereq_status(progress, course) if s == 'unchecked']
    if unmet:
        lines.append(f'Prerequisites you have not completed: {", ".join(unmet)}. This can make the course harder.')
    if unchecked:
        lines.append(f'The result in {", ".join(unchecked)} cannot be judged yet, because the pass mark has not been configured.')
    prediction = _latest_prediction(student, sc)
    if prediction is None:
        lines.append('No prediction exists for this course. There is no approved model yet, so the system cannot say whether the course is at risk.')
        basis.append('No stored prediction')
    else:
        v = prediction.prediction_request.model_version.version_label
        basis.append(f'The latest stored prediction (model version {v}), which is an estimate and not a grade')
        if prediction.is_early_warning:
            lines.append(f'The latest estimate (model version {v}) marks this course as at risk. It is an estimate, not a result.' + _indicator_text(prediction))
        else:
            lines.append(f'The latest estimate (model version {v}) does not mark this course as at risk. It is an estimate, not a result.')
    at_risk = prediction is not None and prediction.is_early_warning
    indicators = {i.feature_name: i.direction for i in prediction.indicators.all()} if prediction is not None else {}
    if at_risk and indicators.get('scored_fraction') == 'raises':  # Table 4.6: a low early mark is a main risk indicator
        lines.append('Your marks so far are one of the main reasons for the estimate. Plan extra study sessions before the next assessment and speak with the course lecturer.')
        basis.append('Advice rule: the course is at risk and low marks so far are a main risk indicator')
    if at_risk and sc.attendance_range in ('below-50', '50-74'):  # Table 4.6: low attendance and at risk
        lines.append('You told the system that your class attendance in this course is low. Attend the remaining classes and ask the lecturer about the topics you missed.')
        basis.append('Advice rule: attendance is low and the course is at risk')
    # No verified rule turns marks into a risk level, so the case is never settled by the system alone (FR-38).
    lines.append(SPEAK)
    factors = _factors(student, sc.course_offering.academic_period)
    return lines, basis, factors, prediction


def course_choice(student):
    data = records.progress(student)
    if not data['courses']:
        raise AdviceError('Choose your programme first, so that your published curriculum can be checked.')
    progress = {c['course_code']: c for c in data['courses']}
    from academic.models import Course
    ready, blocked, unchecked = [], [], []
    for c in data['courses']:
        if c['status'] not in ('outstanding', 'failed'):
            continue
        course = Course.objects.get(course_code=c['course_code'])
        states = _prereq_status(progress, course)
        miss = [code for code, s in states if s == 'unmet']
        if miss:
            blocked.append(f'{c["course_code"]} needs {", ".join(miss)}')
        elif any(s == 'unchecked' for _, s in states):
            unchecked.append(c['course_code'])
        else:
            ready.append(f'{c["course_code"]} (year {c["year_level"]}, semester {c["semester"]})')
    lines = []
    lines.append('Courses of your curriculum whose prerequisites you have completed: ' + (', '.join(ready) if ready else 'none found') + '.')
    if blocked:
        lines.append('Courses you cannot take yet: ' + '; '.join(blocked) + '.')
    if unchecked:
        lines.append(f'Prerequisites of {", ".join(unchecked)} cannot be judged until the pass mark has been configured.')
    if not data['pass_rule_configured']:
        lines.append('Completed and failed courses cannot be told apart yet, because the pass mark has not been configured.')
    lines.append('The curriculum says which courses are planned for each semester. How many credits you may take is decided by your department. Please confirm your choice with them.')
    return lines, ['The published curriculum of your programme and its prerequisites', 'The courses and results you entered'], [], None


def repeated_course(student):
    data = records.progress(student)
    repeated = [c for c in data['courses'] if c['repeated'] or c['attempts'] > 1]
    failed = [c for c in data['courses'] if c['status'] == 'failed']
    dropped = StudentCourse.objects.filter(student=student, course_status=StudentCourse.DROPPED).select_related('course_offering__course')
    lines = []
    if repeated:
        lines.append('Courses you have attempted more than once: ' + ', '.join(f'{c["course_code"]} ({c["attempts"]} attempts)' for c in repeated) + '.')
    if failed:
        lines.append('Courses where your entered result is below the configured pass mark: ' + ', '.join(c['course_code'] for c in failed) + '. They need to be repeated.')
    elif not data['pass_rule_configured']:
        lines.append('Failed courses cannot be identified yet, because the pass mark has not been configured.')
    if dropped:
        lines.append('Courses you marked as dropped: ' + ', '.join(sorted({d.course_offering.course.course_code for d in dropped})) + '.')
    if not (repeated or failed or dropped):
        lines.append('No repeated, failed or dropped courses were found in your entered data.')
    lines.append('The rules on repeating courses (how often, and how the new result counts) are decided by the university and are not held by this system. Please ask your department.')
    return lines, ['The courses and results you entered', 'The pass mark setting, where configured'], [], None


def workload_advice(student):
    period = _period()
    data = workload.build(student, str(period.pk) if period else None)
    if data.get('period') is None:
        raise AdviceError('There is no open academic period to look at.')
    lines = [f'Your courses this period add up to {data["credits"]["total"]:g} credit hours.']
    if data['credits']['concern']:
        lines.append(f'This is above the credit load of {data["credits"]["limit"]:g} that the team set as a concern.')
    for row in data['timetable_overlaps']:
        lines.append(f'{row["course_a"]} and {row["course_b"]} overlap in the timetable.')
    for row in data['exam_conflicts']:
        lines.append(f'{row["course_a"]} and {row["course_b"]} overlap in the examination timetable.')
    for row in data['deadline_concentrations']:
        lines.append(f'{row["count"]} of your assessments fall between {row["from"]:%d %b} and {row["to"]:%d %b}: {", ".join(row["items"])}.')
    for issue in data['prerequisite_issues']:
        lines.append(issue)
    load = data['course_load']
    if load['outcome'] != 'no_change_needed':
        lines.append(f'Difficult courses and credit hours: {load["problem"]}.' if load.get('problem') else 'Course load: see the notes below.')
    for s in load['suggestions']:
        lines.append({'keep': 'Keep', 'drop': 'Drop', 'add': 'Add'}[s['action']] + f' {s["course_code"]} ({s["title"]}): {s["reason"]}')
    lines += load['warnings']
    if load['outcome'] in ('change_suggested', 'period_closed', 'no_change_possible', 'deadline_missing'):
        lines.append(load['advice'])
        lines.append(load['notice'])
    if data['busiest_week_items'] > 1:
        lines.append(f'Your busiest week has {data["busiest_week_items"]} assignments, tests or examinations. Start the largest task earlier and spread the work over the weeks before.')
    if not data['has_concerns']:
        lines.append('No workload concern was found from the data and rules available.')
    lines += data['notes']
    if data['has_concerns']:
        lines.append('Please speak with your department about a clash or an overload; the system only reports it.')
    return lines, ['The published class and examination timetable', 'The credit hours of your courses', 'The assessment dates you entered', 'Configured workload rules, where set'], _factors(student, period), None


def prepare(student, topic, student_course=None):
    """Returns the fields of an AdviceRecord (without saving)."""
    if topic == 'course_risk':
        if student_course is None:
            raise AdviceError('Choose the course you want advice on.')
        lines, basis, factors, prediction = course_risk(student, student_course)
    elif topic == 'course_choice':
        lines, basis, factors, prediction = course_choice(student)
    elif topic == 'repeated_course':
        lines, basis, factors, prediction = repeated_course(student)
    elif topic == 'workload':
        lines, basis, factors, prediction = workload_advice(student)
    else:
        raise AdviceError('Choose one of the listed topics.')
    if topic not in ('course_risk', 'workload'):
        factors = []  # external factors are considered only where they bear on effort and time (FR-36)
    text = '\n'.join(lines) + _factor_paragraph(factors)
    return {'topic': topic, 'student_course': student_course, 'prediction_result': prediction, 'advice_text': text,
            'rule_basis': '; '.join(basis) + '.', 'uses_external_factor': bool(factors), 'rule_version': RULE_VERSION}
