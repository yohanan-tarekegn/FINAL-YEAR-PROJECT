import io
from decimal import Decimal

from django.core.management import call_command
from django.test import Client, TestCase, override_settings

from academic.models import Student
from accounts.models import AuditLog
from accounts.tests.helpers import PASSWORD, make_user
from selection import engine, loader
from selection.models import SelectionAdvice, SelectionOption, SelectionRequest

S = '/api/v1/students/me/selection/'


def crit(t, v, w, m=None):
    return {'criterion_type': t, 'criterion_value': v, 'weight': Decimal(w), 'minimum_score': None if m is None else Decimal(m)}


class FormulaTests(TestCase):
    """The worked example approved for phase 4."""

    results = [{'subject': 'Mathematics', 'score': 78, 'maximum_score': 100}, {'subject': 'Physics', 'score': 55, 'maximum_score': 100}]

    def test_option_a(self):
        r = engine.score_option([crit('subject', 'Mathematics', '0.4'), crit('subject', 'Physics', '0.2'), crit('interest', 'Programming', '0.2'),
                                 crit('strength', 'Problem solving', '0.1'), crit('minimum_result', 'Mathematics', '0.1', '60')],
                                self.results, {'Programming'}, set(), {'Problem solving'})
        self.assertEqual((r['score'], r['coverage']), (Decimal('0.722'), Decimal('1.000')))
        self.assertIn('You listed Problem solving as a weakness.', r['against'])
        self.assertIn('Your Mathematics result of 78% reaches the published minimum of 60%.', r['for'])

    def test_option_b_leaves_unchecked_criteria_out(self):
        r = engine.score_option([crit('subject', 'Mathematics', '0.3'), crit('subject', 'Biology', '0.3'), crit('interest', 'Design', '0.2'),
                                 crit('strength', 'Problem solving', '0.2')], self.results, {'Programming'}, set(), {'Problem solving'})
        self.assertEqual((r['score'], r['coverage'], r['not_checked']), (Decimal('0.334'), Decimal('0.700'), ['Biology']))

    def test_mean_over_sources_and_no_result_means_no_score(self):
        two = [{'subject': 'Mathematics', 'score': 60, 'maximum_score': 100}, {'subject': 'Mathematics', 'score': 90, 'maximum_score': 100}]
        self.assertEqual(engine.score_option([crit('subject', 'Mathematics', '1')], two, set(), set(), set())['score'], Decimal('0.750'))
        self.assertIsNone(engine.score_option([crit('subject', 'Biology', '1')], two, set(), set(), set())['score'])


@override_settings(DEBUG=True)
class ApiBase(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_test_accounts', '--password', PASSWORD, verbosity=0)
        cls.fresh = cls.student('fresh', Student.FIRST_YEAR)
        cls.pre = cls.student('pre', Student.PRE_ENGINEERING)

    @staticmethod
    def student(name, stage):
        user = make_user(name, role='student')
        Student.objects.create(user=user, student_number=f'T/{name}', admission_year=2026, study_stage=stage, visibility_accepted_at='2026-01-01T00:00:00Z')
        return user

    def login(self, name):
        c = Client(enforce_csrf_checks=True)
        c.get('/api/v1/auth/csrf/')
        c.post('/api/v1/auth/login/', {'email': f'{name}@example.test', 'password': PASSWORD}, content_type='application/json',
               HTTP_X_CSRFTOKEN=c.cookies['csrftoken'].value)
        return c

    def call(self, c, method, path, data=None):
        return getattr(c, method)(S + path, data if data is not None else {}, content_type='application/json',
                                  HTTP_X_CSRFTOKEN=c.cookies['csrftoken'].value)

    def request_advice(self, c, results, profile):
        r = self.call(c, 'post', 'requests/').json()
        self.assertEqual(self.call(c, 'put', f"requests/{r['id']}/", {'results': results, 'profile': profile}).status_code, 200)
        return r['id'], self.call(c, 'post', f"requests/{r['id']}/submit/")


class FlowTests(ApiBase):
    G12 = lambda self, subject, score: {'result_source': 'grade_12', 'subject': subject, 'score': score, 'maximum_score': 100}  # noqa: E731

    def test_first_year_gets_ranked_fields_only(self):
        c = self.login('fresh')
        overview = c.get(S).json()
        self.assertEqual({o['name'] for o in overview['options']}, {'Sample Field A', 'Sample Field B'})  # never stage-2 options
        self.assertIn('not a placement decision', overview['disclaimer'])
        rid, res = self.request_advice(c, [self.G12('Mathematics', 78), self.G12('Physics', 55)],
                                       [{'item_type': 'interest', 'topic': 'Programming'}, {'item_type': 'weakness', 'topic': 'Problem solving'}])
        self.assertEqual(res.status_code, 201, res.content)
        advice = res.json()['advice']
        self.assertEqual([(a['option']['name'], a['match_score']) for a in advice], [('Sample Field A', 0.722), ('Sample Field B', 0.334)])  # B: Biology not checked, 70% of its weight
        self.assertTrue(advice[0]['reasons_for'] and advice[0]['reasons_against'])
        self.assertIn('Sample data', advice[0]['option']['source_note'])
        self.assertEqual(SelectionRequest.objects.get(pk=rid).request_status, 'advice_available')
        self.assertTrue(AuditLog.objects.filter(action='selection_advice_created').exists())

    def test_pre_engineering_gets_departments_and_rejects_stage_one_input(self):
        c = self.login('pre')
        self.assertEqual({o['name'] for o in c.get(S).json()['options']}, {'Sample Department X', 'Sample Department Y'})
        r = self.call(c, 'post', 'requests/').json()
        bad = self.call(c, 'put', f"requests/{r['id']}/", {'results': [self.G12('Mathematics', 70)], 'profile': []})
        self.assertEqual(bad.status_code, 400)  # Grade 12 is a stage-1 source
        ok = self.call(c, 'put', f"requests/{r['id']}/", {
            'results': [{'result_source': 'second_semester', 'subject': 'Mathematics', 'score': 80, 'maximum_score': 100},
                        {'result_source': 'second_semester', 'subject': 'Physics', 'score': 70, 'maximum_score': 100}],
            'profile': [{'item_type': 'interest', 'topic': 'Machines'}]})
        self.assertEqual(ok.status_code, 200)
        res = self.call(c, 'post', f"requests/{r['id']}/submit/").json()
        self.assertEqual(res['advice'][0]['option']['name'], 'Sample Department X')

    def test_not_enough_information_states_what_is_missing(self):
        c = self.login('fresh')
        r = self.call(c, 'post', 'requests/').json()
        res = self.call(c, 'post', f"requests/{r['id']}/submit/")
        self.assertEqual(res.status_code, 422)
        self.assertEqual(len(res.json()['missing']), 2)
        self.assertEqual(SelectionRequest.objects.get(pk=r['id']).request_status, 'needs_information')
        self.assertFalse(SelectionAdvice.objects.exists())
        # completing it later works (Figure 4.5: NeedsInformation -> Submitted)
        self.call(c, 'put', f"requests/{r['id']}/", {'results': [self.G12('Mathematics', 78), self.G12('Physics', 55)],
                                                      'profile': [{'item_type': 'interest', 'topic': 'Programming'}]})
        self.assertEqual(self.call(c, 'post', f"requests/{r['id']}/submit/").status_code, 201)

    @override_settings(SELECTION_MIN_COVERAGE='0.9')
    def test_too_little_to_compare_gives_no_ranking(self):
        c = self.login('fresh')
        _, res = self.request_advice(c, [self.G12('Biology', 50)], [{'item_type': 'interest', 'topic': 'Design'}])
        self.assertEqual(res.status_code, 422)
        self.assertIn('Enter results for', res.json()['detail'])
        self.assertFalse(SelectionAdvice.objects.exists())

    def test_validation_and_state(self):
        c = self.login('fresh')
        r = self.call(c, 'post', 'requests/').json()
        url = f"requests/{r['id']}/"
        for results, profile in [([self.G12('Astrology', 50)], []), ([self.G12('Mathematics', 120)], []), ([self.G12('Mathematics', -1)], []),
                                 ([self.G12('Mathematics', 50), self.G12('Mathematics', 60)], []),
                                 ([], [{'item_type': 'interest', 'topic': 'Free text here'}]),
                                 ([], [{'item_type': 'interest', 'topic': 'Design'}, {'item_type': 'weakness', 'topic': 'Design'}])]:
            self.assertEqual(self.call(c, 'put', url, {'results': results, 'profile': profile}).status_code, 400, (results, profile))
        self.assertEqual(self.call(c, 'post', 'requests/').json()['id'], r['id'])  # the open request is reused
        self.assertEqual(self.call(c, 'delete', url).status_code, 204)
        self.assertEqual(self.call(c, 'put', url, {'results': [], 'profile': []}).status_code, 400)  # cancelled

    def test_programme_student_is_told_it_does_not_apply(self):
        c = self.login('selam.b')
        d = c.get(S).json()
        self.assertFalse(d['eligible'])
        self.assertEqual(self.call(c, 'post', 'requests/').status_code, 403)

    def test_no_option_information_is_reported(self):
        SelectionOption.objects.update(is_active=False)
        c = self.login('fresh')
        self.assertFalse(c.get(S).json()['options_available'])
        self.assertEqual(self.call(c, 'post', 'requests/').status_code, 409)


class AccessTests(ApiBase):
    def test_own_requests_only_and_staff_refused(self):
        c = self.login('fresh')
        r = self.call(c, 'post', 'requests/').json()
        other = self.login('pre')
        for method, path in [('get', f"requests/{r['id']}/"), ('put', f"requests/{r['id']}/"), ('post', f"requests/{r['id']}/submit/"), ('delete', f"requests/{r['id']}/")]:
            self.assertEqual(self.call(other, method, path, {'results': [], 'profile': []}).status_code, 404, path)
        for name in ['mulu.t', 'abel.k', 'rahel.m']:
            staff = self.login(name)
            for path in ['', 'requests/', f"requests/{r['id']}/"]:
                self.assertEqual(staff.get(S + path).status_code, 403, (name, path))
        self.assertEqual(Client().get(S).status_code, 401)

    def test_selection_advice_writes_nothing_elsewhere(self):
        from academic.models import StudentCourse, SemesterResult
        before = (StudentCourse.objects.count(), SemesterResult.objects.count())
        c = self.login('fresh')
        self.request_advice(c, [{'result_source': 'grade_12', 'subject': 'Mathematics', 'score': 80, 'maximum_score': 100}],
                            [{'item_type': 'interest', 'topic': 'Programming'}])
        self.assertEqual(before, (StudentCourse.objects.count(), SemesterResult.objects.count()))


class LoaderTests(TestCase):
    HEAD = ','.join(loader.COLUMNS) + '\n'

    def test_csv_loads_all_or_nothing(self):
        good = self.HEAD + '1,Field Z,Desc,Published source 2026,subject,Mathematics,,0.6\n1,Field Z,Desc,Published source 2026,minimum_result,Mathematics,50,0.4\n'
        self.assertEqual(loader.load(loader.parse_csv(io.StringIO(good))), 1)
        self.assertEqual(SelectionOption.objects.get().criteria.count(), 2)
        for bad in [self.HEAD + '3,F,D,S,subject,M,,0.5\n', self.HEAD + '1,F,D,S,minimum_result,M,,0.5\n', self.HEAD + '1,F,D,S,subject,M,,2\n',
                    'wrong,header\n', self.HEAD]:
            with self.assertRaises(loader.LoadError):
                loader.parse_csv(io.StringIO(bad))
