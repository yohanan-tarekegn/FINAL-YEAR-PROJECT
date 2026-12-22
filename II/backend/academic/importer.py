"""Approved-file import of registrations, final results and semester summaries (SUC-015, FR-28, FR-29).

Every row is validated against the existing records. Valid rows are saved in one transaction; invalid rows are reported
with their line number and reason. An import never changes or replaces an existing record: a row that repeats an
existing record is rejected. A failure while saving rolls the whole file back.
"""
import csv
import io
from decimal import Decimal, InvalidOperation

from django.db import transaction
from django.utils import timezone

from .models import (AcademicPeriod, CourseOffering, CourseResult, Registration, SemesterSummary, Student)

MAX_ROWS = 5000
MAX_BYTES = 2_000_000
REGISTRATION_STATUSES = {'recorded', 'registered', 'rejected', 'withdrawn', 'completed'}
RESULT_STATUSES = {'final', 'incomplete', 'supplementary pending'}


class ImportFileError(ValueError):
    """The file as a whole cannot be read (wrong format, missing columns, too large)."""


# kind -> (required columns, optional columns)
FORMATS = {
    'registrations': (['student_number', 'course_code', 'academic_year', 'semester'],
                      ['section', 'attempt_number', 'registration_status']),
    'results': (['student_number', 'course_code', 'academic_year', 'semester'],
                ['section', 'attempt_number', 'total_score', 'letter_grade', 'grade_points', 'result_status']),
    'summaries': (['student_number', 'academic_year', 'semester', 'semester_credits'],
                  ['semester_gpa', 'cumulative_gpa']),
}


def parse(kind, text):
    if kind not in FORMATS:
        raise ImportFileError('Choose what kind of data this file contains.')
    if len(text.encode('utf-8', 'ignore')) > MAX_BYTES:
        raise ImportFileError('The file is too large. Split it into smaller files.')
    required, optional = FORMATS[kind]
    reader = csv.DictReader(io.StringIO(text.lstrip('\ufeff'), newline=''))
    header = [h.strip() for h in (reader.fieldnames or [])]
    if not header:
        raise ImportFileError('The file is empty.')
    reader.fieldnames = header
    missing = [c for c in required if c not in header]
    unknown = [c for c in header if c not in required + optional]
    if missing:
        raise ImportFileError('Missing columns: ' + ', '.join(missing) + '.')
    if unknown:
        raise ImportFileError('Unsupported columns: ' + ', '.join(unknown) + '.')
    if len(set(header)) != len(header):
        raise ImportFileError('A column name appears twice.')
    rows = []
    for line, raw in enumerate(reader, start=2):  # line 1 is the header
        if None in raw:  # more cells than headers
            rows.append((line, None))
            continue
        rows.append((line, {k: (v or '').strip() for k, v in raw.items()}))
        if len(rows) > MAX_ROWS:
            raise ImportFileError(f'A file can hold at most {MAX_ROWS} rows.')
    if not rows:
        raise ImportFileError('The file has no data rows.')
    return rows


def _decimal(row, name, low=Decimal('0'), high=Decimal('9999.99'), places=2):
    raw = row.get(name, '')
    if raw == '':
        return None
    try:
        value = Decimal(raw)
    except InvalidOperation:
        raise ValueError(f'{name} must be a number.')
    if not value.is_finite() or value < low or value > high:
        raise ValueError(f'{name} is out of range.')
    if -value.as_tuple().exponent > places:
        raise ValueError(f'{name} can have at most {places} decimal places.')
    return value


class Lookup:
    """Cached lookups so a large file does not query the database once per row."""

    def __init__(self):
        self.students = {s.student_number: s for s in Student.objects.all()}
        self.periods = {(p.academic_year, p.semester): p for p in AcademicPeriod.objects.all()}
        self.offerings = {}
        for o in CourseOffering.objects.select_related('course'):
            self.offerings.setdefault((o.course.course_code, o.academic_period_id), []).append(o)

    def student(self, row):
        s = self.students.get(row['student_number'])
        if s is None:
            raise ValueError('Unknown student number.')
        return s

    def period(self, row):
        p = self.periods.get((row['academic_year'], row['semester']))
        if p is None:
            raise ValueError('Unknown academic year and semester.')
        return p

    def offering(self, row, period):
        found = self.offerings.get((row['course_code'], period.pk), [])
        if row.get('section'):
            found = [o for o in found if o.section == row['section']]
        if not found:
            raise ValueError('No offering of that course (and section) in that period.')
        if len(found) > 1:
            raise ValueError('That course has several sections in this period. Add the section column value.')
        return found[0]


def _attempt(row):
    raw = row.get('attempt_number') or '1'
    if not raw.isdigit() or int(raw) < 1 or int(raw) > 20:
        raise ValueError('attempt_number must be a whole number from 1 to 20.')
    return int(raw)


def _registration_row(row, look, seen):
    student, period = look.student(row), look.period(row)
    offering, attempt = look.offering(row, period), _attempt(row)
    status = row.get('registration_status') or 'registered'
    if status not in REGISTRATION_STATUSES:
        raise ValueError('registration_status must be one of: ' + ', '.join(sorted(REGISTRATION_STATUSES)) + '.')
    key = (student.pk, offering.pk, attempt)
    if key in seen or Registration.objects.filter(student=student, offering=offering, attempt_number=attempt).exists():
        raise ValueError('That registration already exists.')
    seen.add(key)
    return dict(student=student, offering=offering, attempt_number=attempt, registration_status=status)


def _result_row(row, look, seen):
    student, period = look.student(row), look.period(row)
    offering, attempt = look.offering(row, period), _attempt(row)
    registration = Registration.objects.filter(student=student, offering=offering, attempt_number=attempt).first()
    if registration is None:
        raise ValueError('There is no registration for this student, course and attempt. Import registrations first.')
    if registration.pk in seen or CourseResult.objects.filter(registration=registration).exists():
        raise ValueError('A final result already exists for this registration.')
    total = _decimal(row, 'total_score')
    points = _decimal(row, 'grade_points', high=Decimal('9.99'))
    grade = row.get('letter_grade') or None
    if grade and len(grade) > 5:
        raise ValueError('letter_grade is too long.')
    status = row.get('result_status') or 'final'
    if status not in RESULT_STATUSES:
        raise ValueError('result_status must be one of: ' + ', '.join(sorted(RESULT_STATUSES)) + '.')
    if status == 'final' and total is None and grade is None and points is None:
        raise ValueError('A final result needs a score, a letter grade or grade points.')
    seen.add(registration.pk)
    return dict(registration=registration, total_score=total, letter_grade=grade, grade_points=points, result_status=status)


def _summary_row(row, look, seen):
    student, period = look.student(row), look.period(row)
    credits = _decimal(row, 'semester_credits', high=Decimal('9999.9'), places=1)
    if credits is None:
        raise ValueError('semester_credits is required.')
    key = (student.pk, period.pk)
    if key in seen or SemesterSummary.objects.filter(student=student, academic_period=period).exists():
        raise ValueError('A summary already exists for this student and period.')
    seen.add(key)
    return dict(student=student, academic_period=period, semester_credits=credits,
                semester_gpa=_decimal(row, 'semester_gpa', high=Decimal('9.99')),
                cumulative_gpa=_decimal(row, 'cumulative_gpa', high=Decimal('9.99')))


def _save_registration(d, now):
    Registration.objects.create(registered_at=now, **d)


def _save_result(d, now):
    CourseResult.objects.create(finalized_at=now, finalized_by=None, **d)
    Registration.objects.filter(pk=d['registration'].pk).update(registration_status='completed')


def _save_summary(d, now):
    SemesterSummary.objects.create(source='official', calculated_at=now, **d)


HANDLERS = {'registrations': (_registration_row, _save_registration),
            'results': (_result_row, _save_result),
            'summaries': (_summary_row, _save_summary)}


def run(kind, text, commit):
    """Validate every row; when `commit` is true, save the valid ones. Returns the report."""
    rows = parse(kind, text)
    check, save = HANDLERS[kind]
    look, seen, valid, rejected = Lookup(), set(), [], []
    for line, row in rows:
        if row is None:
            rejected.append({'line': line, 'reason': 'The row has more cells than the header.'})
            continue
        try:
            valid.append((line, check(row, look, seen)))
        except ValueError as e:
            rejected.append({'line': line, 'reason': str(e), 'student_number': row.get('student_number', '')})
    if commit and valid:
        now = timezone.now()
        with transaction.atomic():
            for _, data in valid:
                save(data, now)
    return {'kind': kind, 'total': len(rows), 'accepted': len(valid), 'rejected': rejected[:200],
            'rejected_count': len(rejected), 'saved': bool(commit and valid)}
