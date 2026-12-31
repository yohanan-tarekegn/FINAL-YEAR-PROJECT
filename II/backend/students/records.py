"""Progress from what the student entered (FR-53, FR-54). Everything is student-reported; nothing here reads the prediction tables."""
import csv
import io
from collections import defaultdict

from academic.models import CurriculumCourse, SemesterResult, StudentCourse
from accounts.academic_rules import pass_threshold, rules_are_sample

SOURCE = 'student_reported'


def _f(value):
    return None if value is None else float(value)


def profile(student):
    user, programme = student.user, student.programme
    return {
        'full_name': user.full_name, 'email': user.email,
        'student_number': student.student_number, 'admission_year': student.admission_year,
        'academic_status': student.academic_status, 'study_stage': student.study_stage,
        'programme_name': programme.name if programme else None,
        'department_name': programme.department.name if programme else None,
        'curriculum_version': student.curriculum_version.version_label if student.curriculum_version_id else None,
    }


def progress(student):
    """Classifies the courses of the student's curriculum. Without a configured pass rule nothing is called passed or failed."""
    threshold = pass_threshold()
    trend = [{'label': r.academic_period.label, 'semester_gpa': float(r.semester_gpa), 'cgpa': _f(r.cgpa), 'credits_taken': r.credits_taken}
             for r in SemesterResult.objects.filter(student=student).select_related('academic_period').order_by('academic_period__start_date')]
    base = {'source': SOURCE, 'pass_rule_configured': threshold is not None, 'rules_are_sample': rules_are_sample(), 'gpa_trend': trend}
    if not student.curriculum_version_id:
        return {**base, 'curriculum': None, 'required_credits': None, 'totals': {}, 'courses': [], 'extra_courses': []}
    rows = list(CurriculumCourse.objects.filter(curriculum_version_id=student.curriculum_version_id)
                .select_related('course').order_by('year_level', 'semester', 'course__course_code'))
    entries = defaultdict(list)
    for e in (StudentCourse.objects.filter(student=student).exclude(course_status=StudentCourse.DROPPED)
              .select_related('course_offering__course').order_by('attempt_number', 'course_offering__academic_period__start_date')):
        entries[e.course_offering.course_id].append(e)

    def passed(e):
        return threshold is not None and e.grade_point is not None and e.grade_point >= threshold

    out, totals = [], defaultdict(lambda: {'courses': 0, 'credits': 0})
    for row in rows:
        mine = entries.get(row.course_id, [])
        done = [e for e in mine if e.course_status == StudentCourse.COMPLETED]
        ongoing = [e for e in mine if e.course_status in (StudentCourse.PLANNED, StudentCourse.IN_PROGRESS)]
        if any(passed(e) for e in done):
            state = 'completed'
        elif ongoing:
            state = 'in_progress' if any(e.course_status == StudentCourse.IN_PROGRESS for e in ongoing) else 'planned'
        elif done and threshold is None:
            state = 'result_entered'  # a grade was entered but there is no approved pass mark to judge it
        elif done:
            state = 'failed'
        else:
            state = 'outstanding'
        shown = done[-1] if done else None
        totals[state]['courses'] += 1
        totals[state]['credits'] += row.course.credit_hours
        out.append({'course_code': row.course.course_code, 'title': row.course.title, 'credit_hours': row.course.credit_hours,
                    'is_required': row.is_required, 'year_level': row.year_level, 'semester': row.semester, 'status': state,
                    'repeated': len(done) > 1, 'attempts': len(mine), 'final_grade': shown.final_grade if shown else None})
    in_curriculum = {r.course_id for r in rows}
    extra = [{'course_code': es[0].course_offering.course.course_code, 'title': es[0].course_offering.course.title}
             for cid, es in entries.items() if cid not in in_curriculum]
    return {**base, 'curriculum': {'version_label': student.curriculum_version.version_label},
            'required_credits': sum(r.course.credit_hours for r in rows), 'totals': dict(totals), 'courses': out, 'extra_courses': extra}


def _cell(value):
    """A spreadsheet treats a cell that starts with = + - or @ as a formula, so such text is written with a leading apostrophe."""
    text = '' if value is None else str(value)
    return "'" + text if text[:1] in ('=', '+', '-', '@') else text


def progress_csv(student):
    data = progress(student)
    out = io.StringIO()
    w = csv.writer(out)
    w.writerow(['Student-reported progress summary. Not an official record.'])
    w.writerow(['Student number', _cell(student.student_number)])
    w.writerow([])
    w.writerow(['Course code', 'Title', 'Credit hours', 'Planned year', 'Planned semester', 'Required', 'Status', 'Repeated', 'Final grade'])
    for c in data['courses']:
        w.writerow([_cell(c['course_code']), _cell(c['title']), c['credit_hours'], c['year_level'], c['semester'],
                    'yes' if c['is_required'] else 'no', c['status'], 'yes' if c['repeated'] else 'no', _cell(c['final_grade'])])
    w.writerow([])
    w.writerow(['Semester', 'Semester GPA', 'CGPA', 'Credits taken'])
    for t in data['gpa_trend']:
        w.writerow([_cell(t['label']), t['semester_gpa'], t['cgpa'] if t['cgpa'] is not None else '', t['credits_taken']])
    return out.getvalue()
