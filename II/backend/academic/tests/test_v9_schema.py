"""Version 9 schema (Tables 4.12 to 4.17): new fields start empty, and nothing is invented for existing rows."""
import datetime
from decimal import Decimal

from django.db import IntegrityError, transaction
from django.test import TestCase

from academic.models import AcademicPeriod, Course, CourseOffering, CurriculumCourse, CurriculumVersion, Department, Programme
from planning.models import CourseLoadSuggestion, WorkloadRecord
from predictions.models import ModelVersion, PredictionModel
from selection.models import SelectionOption


class V9SchemaTests(TestCase):
    def test_new_fields_start_empty_and_are_never_guessed(self):
        dept = Department.objects.create(code='CS', name='Computer Science')
        prog = Programme.objects.create(department=dept, name='Sample programme')
        version = CurriculumVersion.objects.create(programme=prog, version_label='v', effective_year=2026)
        course = Course.objects.create(course_code='S-1', title='One', credit_hours=3)
        row = CurriculumCourse.objects.create(curriculum_version=version, course=course, year_level=1, semester=1)
        period = AcademicPeriod.objects.create(academic_year='2026/27', semester=1, start_date=datetime.date(2026, 9, 1), end_date=datetime.date(2027, 1, 1))
        self.assertEqual(row.difficulty_label, '')
        self.assertIsNone(period.add_drop_deadline)
        option = SelectionOption.objects.create(stage=1, name='Sample field', description='d', source_note='s')
        self.assertEqual(option.required_stream, '')
        pm = PredictionModel.objects.create(task_type='course_level', learning_type='classification', target_definition='t')
        mv = ModelVersion.objects.create(prediction_model=pm, version_label='sample-1', algorithm='a', trained_at=datetime.datetime.now(datetime.timezone.utc))
        self.assertEqual((mv.feature_set, mv.uses_external_factors), ('records_only', False))
        mv.feature_set = 'full'
        self.assertTrue(mv.uses_external_factors)

    def test_course_load_suggestion_only_keeps_drops_or_adds(self):
        course = Course.objects.create(course_code='S-2', title='Two', credit_hours=3)
        period = AcademicPeriod.objects.create(academic_year='2026/27', semester=1, start_date=datetime.date(2026, 9, 1), end_date=datetime.date(2027, 1, 1))
        offering = CourseOffering.objects.create(course=course, academic_period=period, section='A')
        self.assertTrue(CourseLoadSuggestion._meta.get_field('action'))
        from accounts.tests.helpers import make_user
        from accounts.models import Role
        from academic.models import Student
        student = Student.objects.create(user=make_user('stud', Role.STUDENT), student_number='SAMPLE-1', admission_year=2023, study_stage='programme',
                                         visibility_accepted_at=datetime.datetime.now(datetime.timezone.utc))
        record = WorkloadRecord.objects.create(student=student, academic_period=period, total_credits=3, findings={})
        CourseLoadSuggestion.objects.create(workload_record=record, course_offering=offering, action='keep', reason='r')
        with self.assertRaises(IntegrityError), transaction.atomic():
            CourseLoadSuggestion.objects.create(workload_record=record, course_offering=offering, action='delete', reason='r')
        self.assertEqual(record.load_level, '')
        self.assertEqual(record.busiest_week_items, 0)
