"""Department head dashboard and programme overview: counts only."""
from academic.models import AcademicPeriod, Course, CurriculumVersion, Registration, SemesterSummary, Student
from accounts.config_settings import pass_threshold
from .builders import ACTIVE, avg


def dashboard_payload(department):
    students = Student.objects.filter(programme__department=department)
    period = AcademicPeriod.objects.filter(status='open').order_by('-start_date').first()
    regs = Registration.objects.filter(student__in=students, registration_status__in=ACTIVE, offering__academic_period=period) if period else Registration.objects.none()
    latest = {}
    for s in SemesterSummary.objects.filter(student__in=students).order_by('academic_period__start_date'):
        latest[s.student_id] = s
    return {
        'department': {'code': department.department_code, 'name': department.department_name},
        'open_period': period.label if period else None,
        'student_count': students.count(), 'programme_count': department.programmes.count(),
        'registrations_in_open_period': regs.count(), 'courses_in_open_period': regs.values('offering__course').distinct().count(),
        'average_cumulative_gpa': avg(s.cumulative_gpa for s in latest.values()),
        'pass_mark_configured': pass_threshold() is not None,
    }


def programmes_payload(department):
    out = []
    for p in department.programmes.order_by('programme_code'):
        versions = []
        for v in CurriculumVersion.objects.filter(programme=p).order_by('-effective_from'):
            versions.append({'version_name': v.version_name, 'effective_from': v.effective_from, 'effective_to': v.effective_to,
                             'student_count': v.students.count(),
                             'courses': [{'course_code': r.course.course_code, 'course_title': r.course.course_title, 'credit_hours': float(r.course.credit_hours),
                                          'requirement_type': r.requirement_type, 'recommended_year': r.recommended_year, 'recommended_semester': r.recommended_semester}
                                         for r in v.courses.select_related('course').order_by('recommended_year', 'recommended_semester', 'course__course_code')]})
        out.append({'programme_code': p.programme_code, 'programme_name': p.programme_name, 'student_count': p.students.count(), 'curricula': versions})
    return {'department': department.department_name, 'programmes': out}
