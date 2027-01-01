from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import Client, TestCase

from accounts.models import AuditLog, Role
from accounts.services import create_staff_account
from accounts.tests.helpers import PASSWORD, email_of, make_user
from selection.models import EntryPoint, SelectionOption

URL = '/api/v1/registrar/entry-points/'
HEAD = 'course,section\n'


class EntryPointTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.reg = create_staff_account(email_of('registrar'), 'Reg', Role.REGISTRAR, PASSWORD)
        for u in (cls.reg,):
            u.account_status = 'active'
            u.save()
        cls.student = make_user('stud', Role.STUDENT)
        cls.field = SelectionOption.objects.create(stage=1, name='Sample field', description='d', source_note='fictional')

    def as_user(self, user):
        c = Client()
        c.login(username=user.email, password=PASSWORD) or c.login(email=user.email, password=PASSWORD)
        return c

    def post(self, body, c=None):
        return (c or self.as_user(self.reg)).post(URL, body, content_type='application/json')

    GOOD = {'stage': 1, 'option': 'Sample field', 'entry_year': 2024, 'points': 325, 'maximum_points': 600, 'measurement': 'Grade 12 total'}

    def test_only_the_registrar_reaches_it(self):
        self.assertEqual(Client().get(URL).status_code, 401)
        self.assertEqual(self.as_user(self.student).get(URL).status_code, 403)
        self.assertEqual(self.as_user(self.reg).get(URL).status_code, 200)

    def test_entry_is_stored_with_maximum_and_measurement_and_audited(self):
        res = self.post(self.GOOD)
        self.assertEqual(res.status_code, 201, res.content)
        e = EntryPoint.objects.get()
        self.assertEqual((e.maximum_points, e.measurement, e.provided_by_id), (600, 'Grade 12 total', self.reg.staff_profile.pk))
        self.assertTrue(AuditLog.objects.filter(action='entry_point_added').exists())

    def test_bad_values_duplicates_and_unknown_options_are_refused(self):
        for bad in [{'points': 700}, {'points': -1}, {'maximum_points': 0}, {'entry_year': 1900}, {'measurement': ''}, {'option': 'Nope'}, {'points': 'abc'}, {'stage': 3}]:
            self.assertEqual(self.post({**self.GOOD, **bad}).status_code, 400, bad)
        self.assertEqual(self.post(self.GOOD).status_code, 201)
        self.assertEqual(self.post(self.GOOD).status_code, 400)  # same option, year and measurement
        self.assertEqual(self.post({**self.GOOD, 'measurement': 'CGPA', 'points': 3, 'maximum_points': 4}).status_code, 201)  # another way of measuring

    def upload(self, text, mode):
        f = SimpleUploadedFile('e.csv', text.encode(), content_type='text/csv')
        return self.as_user(self.reg).post(URL + 'upload/', {'file': f, 'mode': mode})

    def test_file_with_a_problem_stores_nothing_and_lists_rows(self):
        head = 'stage,option,entry_year,points,maximum_points,measurement\n'
        res = self.upload(head + '1,Sample field,2023,310,600,Grade 12 total\n1,Sample field,2023,320,600,Grade 12 total\n1,Sample field,2024,999,600,Grade 12 total\n', 'publish')
        self.assertEqual(res.status_code, 400)
        self.assertEqual({e['row'] for e in res.json()['errors']}, {3, 4})
        self.assertEqual(EntryPoint.objects.count(), 0)
        ok = self.upload(head + '1,Sample field,2023,310,600,Grade 12 total\n1,Sample field,2024,325,600,Grade 12 total\n', 'publish')
        self.assertEqual((ok.status_code, EntryPoint.objects.count()), (201, 2))

    def test_delete(self):
        e = self.post(self.GOOD).json()
        self.assertEqual(self.as_user(self.reg).delete(f"{URL}{e['id']}/").status_code, 204)
        self.assertEqual(EntryPoint.objects.count(), 0)
