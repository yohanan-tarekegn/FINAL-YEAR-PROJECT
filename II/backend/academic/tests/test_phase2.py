"""Registrar and department head APIs: permissions, department scoping, all-or-nothing files, prerequisite cycles, assignment end."""
import datetime

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import Client, TestCase
from django.utils import timezone

from accounts.models import AuditLog, Role
from accounts.services import create_staff_account
from accounts.tests.helpers import PASSWORD, email_of, make_user
from academic.models import (AcademicPeriod, Course, CourseOffering, CurriculumCourse, CurriculumVersion, Department, LecturerAssignment,
                             Prerequisite, Programme, ScheduleEvent)

R, D = '/api/v1/registrar/', '/api/v1/department/'


class Base(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.cs = Department.objects.create(code='CS', name='Computer Science', prediction_enabled=True)
        cls.it = Department.objects.create(code='IT', name='Information Technology')
        cls.head = create_staff_account(email_of('head.cs'), 'Head CS', Role.HEAD, PASSWORD, department_code='CS')
        cls.head_it = create_staff_account(email_of('head.it'), 'Head IT', Role.HEAD, PASSWORD, department_code='IT')
        cls.lect = create_staff_account(email_of('lect.cs'), 'Lect CS', Role.LECTURER, PASSWORD, department_code='CS')
        cls.lect_it = create_staff_account(email_of('lect.it'), 'Lect IT', Role.LECTURER, PASSWORD, department_code='IT')
        cls.reg = create_staff_account(email_of('registrar'), 'Reg', Role.REGISTRAR, PASSWORD)
        cls.student = make_user('stud', Role.STUDENT)
        for u in (cls.head, cls.head_it, cls.lect, cls.lect_it, cls.reg):
            u.account_status = 'active'
            u.save()
        cls.prog = Programme.objects.create(department=cls.cs, name='Sample programme')
        cls.period = AcademicPeriod.objects.create(academic_year='2026/27', semester=1, start_date=datetime.date(2026, 9, 1),
                                                   end_date=datetime.date(2027, 1, 31))

    def as_user(self, user):
        c = Client()
        self.assertTrue(c.login(username=user.email, password=PASSWORD) or c.login(email=user.email, password=PASSWORD))
        return c

    def post(self, c, url, data=None, **kw):
        return c.post(url, data or {}, content_type='application/json', **kw)


class PermissionTests(Base):
    def test_each_role_only_reaches_its_own_api(self):
        pairs = [(R + 'periods/', self.reg, [self.head, self.lect, self.student]),
                 (D + 'curricula/', self.head, [self.reg, self.lect, self.student])]
        for url, ok, denied in pairs:
            self.assertEqual(self.as_user(ok).get(url).status_code, 200)
            for u in denied:
                self.assertEqual(self.as_user(u).get(url).status_code, 403, (url, u.email))
            self.assertEqual(Client().get(url).status_code, 401)

    def test_head_cannot_open_another_departments_curriculum(self):
        v = CurriculumVersion.objects.create(programme=self.prog, version_label='v1', effective_year=2026)
        self.assertEqual(self.as_user(self.head).get(f'{D}curricula/{v.pk}/').status_code, 200)
        self.assertEqual(self.as_user(self.head_it).get(f'{D}curricula/{v.pk}/').status_code, 404)

    def test_lecturer_assignment_endpoints_are_gone(self):
        """Version 9: the department head no longer assigns lecturers or creates offerings."""
        cl = self.as_user(self.head)
        for url in (f'{D}offerings/', f'{D}offerings/{self.period.pk}/assignments/'):
            self.assertEqual(cl.get(url).status_code, 404, url)


class CurriculumTests(Base):
    def upload(self, v, text, mode='check'):
        f = SimpleUploadedFile('c.csv', text.encode(), content_type='text/csv')
        return self.as_user(self.head).post(f'{D}curricula/{v.pk}/upload/', {'file': f, 'mode': mode})

    def draft(self):
        return CurriculumVersion.objects.create(programme=self.prog, version_label='draft', effective_year=2026)

    HEADER = 'course_code,title,credit_hours,year_level,semester,is_required,prerequisites\n'

    def test_file_with_errors_publishes_nothing_and_lists_rows(self):
        v = self.draft()
        res = self.upload(v, self.HEADER + 'SAMPLE-1,One,3,1,1,yes,\nSAMPLE-2,Two,x,1,1,yes,SAMPLE-9\n', 'publish')
        self.assertEqual(res.status_code, 400)
        rows = {e['row'] for e in res.json()['errors']}
        self.assertEqual(rows, {3})
        self.assertEqual(Course.objects.count(), 0)
        self.assertEqual(CurriculumVersion.objects.get(pk=v.pk).status, 'draft')

    def test_prerequisite_cycle_in_file_is_rejected(self):
        v = self.draft()
        res = self.upload(v, self.HEADER + 'A-1,One,3,1,1,yes,A-2\nA-2,Two,3,1,2,yes,A-1\n', 'publish')
        self.assertEqual(res.status_code, 400)
        self.assertIn('circle', str(res.json()['errors']))
        self.assertEqual(Course.objects.count(), 0)

    def test_valid_file_publishes_and_audits(self):
        v = self.draft()
        res = self.upload(v, self.HEADER + 'A-1,One,3,1,1,yes,\nA-2,Two,3,1,2,no,A-1\n', 'publish')
        self.assertEqual(res.status_code, 201, res.content)
        v.refresh_from_db()
        self.assertEqual((v.status, v.published_by_id), ('published', self.head.pk))
        self.assertEqual(Prerequisite.objects.count(), 1)
        self.assertTrue(AuditLog.objects.filter(action='curriculum_published').exists())
        self.assertEqual(self.as_user(self.head).patch(f'{D}curricula/{v.pk}/courses/{Course.objects.first().pk}/', {'year_level': 2},
                                                       content_type='application/json').status_code, 400)

    def test_bad_file_types_are_refused(self):
        v = self.draft()
        self.assertEqual(self.upload(v, 'nothing here').status_code, 400)
        self.assertEqual(self.upload(v, 'course_code\nA-1\n').status_code, 400)

    def test_prerequisite_cycle_through_the_form_is_rejected(self):
        a = Course.objects.create(course_code='A-1', title='A', credit_hours=3)
        b = Course.objects.create(course_code='A-2', title='B', credit_hours=3)
        cl = self.as_user(self.head)
        self.assertEqual(cl.put(f'{D}courses/{a.pk}/prerequisites/', {'prerequisites': ['A-2']}, content_type='application/json').status_code, 200)
        res = cl.put(f'{D}courses/{b.pk}/prerequisites/', {'prerequisites': ['A-1']}, content_type='application/json')
        self.assertEqual(res.status_code, 400)
        self.assertIn('circle', res.json()['detail'])


class ScheduleTests(Base):
    HEADER = 'course_code,section,event_type,starts_at,ends_at,room,lecturer_email\n'

    def setUp(self):
        c = Course.objects.create(course_code='SAMPLE-1', title='One', credit_hours=3)
        self.o = CourseOffering.objects.create(course=c, academic_period=self.period, section='A')
        self.cl = self.as_user(self.reg)

    def upload(self, text, mode='publish'):
        f = SimpleUploadedFile('s.csv', text.encode(), content_type='text/csv')
        return self.cl.post(f'{R}periods/{self.period.pk}/upload/', {'file': f, 'mode': mode})

    def test_errors_save_nothing(self):
        res = self.upload(self.HEADER + 'SAMPLE-1,A,class,2026-10-12 08:30,2026-10-12 10:30,R1,'+self.lect.email+'\nSAMPLE-1,A,class,2026-10-12 10:30,2026-10-12 09:30,R1,'+self.lect.email+'\n'
                          'NOPE-1,A,class,2026-10-13 08:30,2026-10-13 10:30,R1\nSAMPLE-1,A,class,2030-01-01 08:30,2030-01-01 09:30,R1,'+self.lect.email+'\n')
        self.assertEqual(res.status_code, 400)
        self.assertEqual({e['row'] for e in res.json()['errors']}, {3, 4, 5})
        self.assertEqual(ScheduleEvent.objects.count(), 0)

    def test_valid_upload_then_publish(self):
        self.assertEqual(self.upload(self.HEADER + 'SAMPLE-1,A,class,2026-10-12 08:30,2026-10-12 10:30,R1,'+self.lect.email+'\n'
                                     'SAMPLE-1,A,examination,2027-01-20 09:00,2027-01-20 12:00,H2,\n').status_code, 201)
        self.assertEqual(ScheduleEvent.objects.count(), 2)
        pub = self.cl.post(f'{R}periods/{self.period.pk}/publish/', {}, content_type='application/json')
        self.assertEqual(pub.status_code, 200, pub.content)
        self.period.refresh_from_db()
        self.assertEqual((self.period.status, self.period.published_by_id), ('published', self.reg.pk))
        self.assertEqual(ScheduleEvent.objects.filter(event_type='semester_date').count(), 2)
        self.assertTrue(AuditLog.objects.filter(action='schedule_published').exists())

    def test_room_and_section_clashes_block_publishing(self):
        c2 = Course.objects.create(course_code='SAMPLE-2', title='Two', credit_hours=3)
        CourseOffering.objects.create(course=c2, academic_period=self.period, section='A')
        # a long event first, a short one inside it, and a third overlapping the long one: neighbours alone would miss it
        self.assertEqual(self.upload(self.HEADER + 'SAMPLE-1,A,class,2026-10-12 08:00,2026-10-12 12:00,R1,'+self.lect.email+'\n'
                                     'SAMPLE-1,A,class,2026-10-13 08:00,2026-10-13 09:00,R2,'+self.lect.email+'\n'
                                     'SAMPLE-2,A,class,2026-10-12 09:00,2026-10-12 09:30,R1,'+self.lect.email+'\n'
                                     'SAMPLE-2,A,class,2026-10-12 11:00,2026-10-12 11:30,R1,'+self.lect.email+'\n', mode='publish').status_code, 201)
        checks = self.cl.get(f'{R}periods/{self.period.pk}/publish/').json()
        text = ' '.join(c['text'] for c in checks['checks'] if not c['ok'])
        self.assertIn('Room clashes', text)
        self.assertFalse(checks['can_publish'])
        self.assertEqual(self.cl.post(f'{R}periods/{self.period.pk}/publish/', {}, content_type='application/json').status_code, 400)
        ScheduleEvent.objects.all().delete()
        self.upload(self.HEADER + 'SAMPLE-1,A,class,2026-10-12 08:00,2026-10-12 10:00,R1,'+self.lect.email+'\nSAMPLE-1,A,examination,2026-10-12 09:00,2026-10-12 11:00,R2,\n', mode='publish')
        checks = self.cl.get(f'{R}periods/{self.period.pk}/publish/').json()
        self.assertIn('Section clashes', ' '.join(c['text'] for c in checks['checks'] if not c['ok']))
        self.assertFalse(checks['can_publish'])

    def test_period_form_validation(self):
        bad = self.post(self.cl, R + 'periods/', {'academic_year': '2026/30', 'semester': 1, 'start_date': '2026-09-01', 'end_date': '2027-01-01', 'add_drop_deadline': '2026-09-15'})
        self.assertEqual(bad.status_code, 400)
        dup = self.post(self.cl, R + 'periods/', {'academic_year': '2026/27', 'semester': 1, 'start_date': '2026-09-01', 'end_date': '2027-01-01', 'add_drop_deadline': '2026-09-15'})
        self.assertEqual(dup.status_code, 400)


class TimetableLecturerTests(Base):
    """Version 9: the class timetable names the lecturer of each section; publishing creates the offerings' lecturer links."""

    def setUp(self):
        self.course = Course.objects.create(course_code='SAMPLE-1', title='One', credit_hours=3)
        self.cl = self.as_user(self.reg)

    def row(self, **kw):
        row = {'course_code': 'SAMPLE-1', 'section': 'A', 'event_type': 'class', 'starts_at': '2026-10-12 08:30', 'ends_at': '2026-10-12 10:30',
               'lecturer_email': self.lect.email}
        row.update(kw)
        return self.post(self.cl, f'{R}periods/{self.period.pk}/events/', row)

    def test_class_row_creates_offering_but_no_link_until_publish(self):
        self.assertEqual(self.row().status_code, 201)
        o = CourseOffering.objects.get(course=self.course, academic_period=self.period, section='A')
        self.assertFalse(LecturerAssignment.objects.filter(course_offering=o).exists())
        self.assertEqual(self.post(self.cl, f'{R}periods/{self.period.pk}/publish/').status_code, 200)
        self.assertTrue(LecturerAssignment.objects.filter(course_offering=o, staff=self.lect.staff_profile).exists())

    def test_unknown_lecturer_or_course_is_an_error_row(self):
        self.assertEqual(self.row(lecturer_email='nobody@example.test').status_code, 400)
        self.assertEqual(self.row(lecturer_email='').status_code, 400)
        self.assertEqual(self.row(course_code='NOPE-1').status_code, 400)
        self.assertFalse(CourseOffering.objects.exists())

    def test_examination_needs_a_class_section_first(self):
        res = self.row(event_type='examination', lecturer_email='')
        self.assertEqual(res.status_code, 400)
        self.row()
        self.assertEqual(self.row(event_type='examination', lecturer_email='', starts_at='2027-01-20 09:00', ends_at='2027-01-20 12:00').status_code, 201)

    def test_corrected_timetable_moves_the_link(self):
        self.row()
        self.post(self.cl, f'{R}periods/{self.period.pk}/publish/')
        old = self.cl.get(f'{R}periods/{self.period.pk}/events/').json()['events'][0]
        self.assertEqual(self.cl.delete(f'{R}events/{old["id"]}/').status_code, 204)
        self.row(lecturer_email=self.lect_it.email)
        o = CourseOffering.objects.get(course=self.course)
        self.assertEqual({a.staff_id for a in LecturerAssignment.objects.filter(course_offering=o)}, {self.lect_it.staff_profile.pk})

    def test_publish_is_blocked_when_a_class_row_has_no_lecturer(self):
        from academic.models import ScheduleEvent
        o = CourseOffering.objects.create(course=self.course, academic_period=self.period, section='A')
        ScheduleEvent.objects.create(academic_period=self.period, course_offering=o, event_type='class', title='x',
                                     starts_at=timezone.make_aware(datetime.datetime(2026, 10, 12, 8)), ends_at=timezone.make_aware(datetime.datetime(2026, 10, 12, 9)))
        self.assertEqual(self.post(self.cl, f'{R}periods/{self.period.pk}/publish/').status_code, 400)


class DifficultyAndDeadlineTests(Base):
    """Version 9: difficulty labels on curriculum courses, and the add and drop deadline of a semester."""
    HEADER = 'course_code,title,credit_hours,year_level,semester,is_required,prerequisites,difficulty\n'

    def draft(self):
        return CurriculumVersion.objects.create(programme=self.prog, version_label='d', effective_year=2026)

    def upload(self, v, text, mode='check'):
        f = SimpleUploadedFile('c.csv', text.encode(), content_type='text/csv')
        return self.as_user(self.head).post(f'{D}curricula/{v.pk}/upload/', {'file': f, 'mode': mode})

    def test_file_sets_labels_and_a_wrong_label_is_a_row_error(self):
        v = self.draft()
        self.assertEqual(self.upload(v, self.HEADER + 'A-1,One,3,1,1,yes,,impossible\n').status_code, 400)
        self.assertEqual(self.upload(v, self.HEADER + 'A-1,One,3,1,1,yes,,Hard\nA-2,Two,3,1,2,yes,,\n', 'publish').status_code, 201)
        labels = dict(CurriculumCourse.objects.filter(curriculum_version=v).values_list('course__course_code', 'difficulty_label'))
        self.assertEqual(labels, {'A-1': 'hard', 'A-2': ''})

    def test_head_labels_a_course_and_publish_warns_about_the_rest(self):
        v = self.draft()
        c1, c2 = (Course.objects.create(course_code=f'B-{i}', title='t', credit_hours=3) for i in (1, 2))
        for c in (c1, c2):
            CurriculumCourse.objects.create(curriculum_version=v, course=c, year_level=1, semester=1)
        cl = self.as_user(self.head)
        self.assertEqual(cl.patch(f'{D}curricula/{v.pk}/courses/{c1.pk}/', {'difficulty_label': 'medium'}, content_type='application/json').status_code, 200)
        self.assertEqual(cl.patch(f'{D}curricula/{v.pk}/courses/{c1.pk}/', {'difficulty_label': 'extreme'}, content_type='application/json').status_code, 400)
        ready = cl.get(f'{D}curricula/{v.pk}/publish/').json()
        self.assertTrue(ready['can_publish'])
        self.assertTrue(any('no difficulty label' in w and 'B-2' in w for w in ready['warnings']))
        detail = cl.get(f'{D}curricula/{v.pk}/').json()
        self.assertEqual((detail['course_count'], detail['unlabelled_count']), (2, 1))

    def test_period_needs_a_deadline_within_the_semester(self):
        cl = self.as_user(self.reg)
        base = {'academic_year': '2027/28', 'semester': 1, 'start_date': '2027-09-01', 'end_date': '2028-01-15'}
        self.assertEqual(self.post(cl, R + 'periods/', base).status_code, 400)
        self.assertEqual(self.post(cl, R + 'periods/', {**base, 'add_drop_deadline': '2028-03-01'}).status_code, 400)
        ok = self.post(cl, R + 'periods/', {**base, 'add_drop_deadline': '2027-09-15'})
        self.assertEqual((ok.status_code, ok.json()['add_drop_deadline']), (201, '2027-09-15'))
        changed = cl.patch(f"{R}periods/{ok.json()['id']}/", {'add_drop_deadline': '2027-09-20'}, content_type='application/json')
        self.assertEqual(changed.json()['add_drop_deadline'], '2027-09-20')

    def test_old_period_without_a_deadline_warns_but_can_still_be_published(self):
        cl = self.as_user(self.reg)
        checks = cl.get(f'{R}periods/{self.period.pk}/publish/').json()['checks']
        self.assertTrue(any('add or drop' in c['text'] and not c['ok'] and not c['blocking'] for c in checks))
