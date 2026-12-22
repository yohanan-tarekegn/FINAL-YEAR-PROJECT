from datetime import date, timedelta

from django.core.management import call_command
from django.test import Client, TestCase, override_settings

from academic.models import Student
from accounts.models import AuditLog, Notification
from accounts.tests.helpers import PASSWORD
from placement.models import (AcademicField, EligibilityEvaluation, EngineeringProgrammeOption, PlacementCycle, PlacementDecision,
                              PlacementRecommendation, PolicyVersion, StudentFieldSelection)

SEL = '/api/v1/students/me/selection/'
PL = '/api/v1/placement/'


@override_settings(DEBUG=True)
class PlacementTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_test_accounts', '--password', PASSWORD, verbosity=0)
        cls.cycle = PlacementCycle.objects.get()
        cls.selam = Student.objects.get(user__username='selam.b')
        cls.yonas = Student.objects.get(user__username='yonas.g')

    def login(self, u):
        c = Client(enforce_csrf_checks=True)
        c.get('/api/v1/auth/csrf/')
        c.post('/api/v1/auth/login/', {'username': u, 'password': PASSWORD}, content_type='application/json', HTTP_X_CSRFTOKEN=c.cookies['csrftoken'].value)
        return c

    def call(self, c, m, url, data=None):
        return getattr(c, m)(url, data, content_type='application/json', HTTP_X_CSRFTOKEN=c.cookies['csrftoken'].value)

    def prefer(self, c, stage='stage_one', n=2):
        qs = AcademicField.objects.filter(is_active=True) if stage == 'stage_one' else EngineeringProgrammeOption.objects.all()
        items = [{'id': str(x.pk), 'interest_notes': 'I like it'} for x in list(qs.order_by('pk'))[:n]]
        return self.call(c, 'put', SEL + 'preferences/', {'stage': stage, 'preferences': items})

    def evaluate(self, c, stage='stage_one'):
        return self.call(c, 'post', SEL + 'evaluate/', {'stage': stage})

    # --- access ---
    def test_roles(self):
        for u in ['selam.b', 'mulu.t', 'hana.g', 'abel.k', 'dawit.a']:
            c = self.login(u)
            for r in ['cycles', 'fields', 'engineering-options', 'policies', 'policy-versions', 'selections', 'evaluations', 'decisions']:
                self.assertEqual(c.get(f'{PL}{r}/').status_code, 403, (u, r))
                self.assertEqual(self.call(c, 'post', f'{PL}{r}/', {}).status_code, 403, (u, r))
        for u in ['mulu.t', 'hana.g', 'abel.k', 'dawit.a', 'rahel.m']:
            self.assertEqual(self.login(u).get(SEL).status_code, 403, u)
        self.assertEqual(Client().get(SEL).status_code, 401)
        self.assertEqual(Client().get(PL + 'cycles/').status_code, 401)

    # --- student flow ---
    def test_stage_one_flow_gives_advice_with_policy_version_and_no_decision(self):
        c = self.login('selam.b')
        d = c.get(SEL).json()
        self.assertEqual(d['cycle']['name'], 'Sample selection cycle')
        self.assertTrue(d['stages']['stage_one']['available'] and d['stages']['stage_one']['policy_ready'])
        self.assertFalse(d['stages']['stage_two']['available'])
        self.assertEqual(self.prefer(c).json(), {'saved': 2})
        ev = self.evaluate(c).json()
        self.assertEqual((ev['status'], ev['outcome']), ('completed', 'needs_review'))
        self.assertEqual(ev['policy_version']['version_number'], 1)
        self.assertEqual(len(ev['comparison']), 2)
        self.assertIn('advice only', ev['comparison'][0]['explanation'])
        self.assertIsNone(c.get(SEL).json()['stages']['stage_one']['decision'])
        self.assertFalse(PlacementDecision.objects.exists())

    def test_blocked_without_preferences_or_verified_policy(self):
        c = self.login('selam.b')
        ev = self.evaluate(c).json()
        self.assertEqual(ev['status'], 'blocked')
        self.assertIn('preference', ' '.join(ev['reasons']))
        self.assertEqual(ev['comparison'], [])
        self.prefer(c)
        PolicyVersion.objects.filter(eligibility_policy__stage='stage_one').update(verification_status='unverified')
        ev = self.evaluate(c).json()
        self.assertEqual(ev['status'], 'blocked')
        self.assertIn('not been verified', ' '.join(ev['reasons']))
        self.assertFalse(PlacementRecommendation.objects.exists())

    def test_blocked_when_policy_outdated_or_stage_closed(self):
        c = self.login('selam.b')
        self.prefer(c)
        PolicyVersion.objects.filter(eligibility_policy__stage='stage_one').update(effective_to=date.today() - timedelta(days=1))
        self.assertIn('not in effect', ' '.join(self.evaluate(c).json()['reasons']))
        PolicyVersion.objects.update(effective_to=None)
        PlacementCycle.objects.update(stage_one_start=date.today() + timedelta(days=5))
        self.assertIn('not open today', ' '.join(self.evaluate(c).json()['reasons']))

    def test_stage_two_only_for_pre_engineering_students(self):
        c = self.login('selam.b')
        self.assertEqual(self.call(c, 'post', SEL + 'evaluate/', {'stage': 'stage_two'}).status_code, 403)
        self.assertEqual(self.prefer(c, 'stage_two').status_code, 403)
        y = self.login('yonas.g')
        d = y.get(SEL).json()['stages']['stage_two']
        self.assertTrue(d['available'])
        self.assertFalse(d['policy_ready'])  # sample Stage Two policy is unverified
        self.prefer(y, 'stage_two')
        ev = self.evaluate(y, 'stage_two').json()
        self.assertEqual(ev['status'], 'blocked')
        PolicyVersion.objects.filter(eligibility_policy__stage='stage_two').update(verification_status='verified')
        self.assertEqual(self.evaluate(y, 'stage_two').json()['status'], 'completed')

    def test_preference_validation(self):
        c = self.login('selam.b')
        field = AcademicField.objects.first()
        inactive = AcademicField.objects.create(placement_cycle=self.cycle, field_code='X', field_name='Old', is_active=False)
        for bad in [[], 'x', [{'id': str(inactive.pk)}], [{'id': 'nope'}], [{'id': str(field.pk)}, {'id': str(field.pk)}], [{'id': str(field.pk), 'interest_notes': 'x' * 1001}]]:
            self.assertEqual(self.call(c, 'put', SEL + 'preferences/', {'stage': 'stage_one', 'preferences': bad}).status_code, 400, bad)
        self.assertEqual(self.call(c, 'put', SEL + 'preferences/', {'stage': 'bogus', 'preferences': []}).status_code, 400)
        self.assertEqual(self.prefer(c, n=5).json()['saved'], 3)  # only the 3 active seeded fields are offered

    def test_no_open_cycle(self):
        PlacementCycle.objects.update(status='closed')
        self.assertEqual(self.login('selam.b').get(SEL).json(), {'cycle': None})
        self.assertEqual(self.evaluate(self.login('selam.b')).status_code, 400)

    # --- personnel ---
    def test_cycle_rules(self):
        pl = self.login('rahel.m')
        data = {'cycle_name': 'Next', 'academic_year': '2027/28', 'status': 'draft'}
        cid = self.call(pl, 'post', PL + 'cycles/', data).json()['placement_cycle_id']
        self.assertEqual(self.call(pl, 'post', PL + 'cycles/', data).status_code, 400)  # duplicate
        self.assertEqual(self.call(pl, 'patch', f'{PL}cycles/{cid}/', {'status': 'open'}).status_code, 400)  # one is open
        self.assertEqual(self.call(pl, 'post', PL + 'cycles/', {**data, 'cycle_name': 'D', 'stage_one_start': '2027-02-01', 'stage_one_end': '2027-01-01'}).status_code, 400)
        self.assertEqual(self.call(pl, 'delete', f'{PL}cycles/{self.cycle.pk}/').status_code, 400)  # has fields
        self.assertEqual(self.call(pl, 'patch', f'{PL}cycles/{self.cycle.pk}/', {'status': 'closed'}).status_code, 200)
        self.assertEqual(self.call(pl, 'patch', f'{PL}cycles/{self.cycle.pk}/', {'status': 'open'}).status_code, 400)  # no reopening
        self.assertTrue(AuditLog.objects.filter(action='placement_cycle_created').exists())

    def test_catalogue_rules(self):
        pl = self.login('rahel.m')
        data = {'placement_cycle': str(self.cycle.pk), 'field_code': 'NEW', 'field_name': 'New field', 'is_active': True, 'is_pre_engineering': False}
        self.assertEqual(self.call(pl, 'post', PL + 'fields/', data).status_code, 201)
        self.assertEqual(self.call(pl, 'post', PL + 'fields/', data).status_code, 400)
        self.assertEqual(self.call(pl, 'post', PL + 'engineering-options/', {'placement_cycle': str(self.cycle.pk), 'programme_code': 'E1', 'programme_name': 'E'}).status_code, 201)
        other = PlacementCycle.objects.create(cycle_name='O', academic_year='2030/31', status='draft')
        f = AcademicField.objects.get(field_code='NEW')
        self.assertEqual(self.call(pl, 'patch', f'{PL}fields/{f.pk}/', {'placement_cycle': str(other.pk)}).status_code, 400)

    def test_policy_versions_need_a_source_to_be_verified_and_lock_after_use(self):
        pl = self.login('rahel.m')
        pol = self.call(pl, 'post', PL + 'policies/', {'policy_name': 'P', 'stage': 'stage_one'}).json()['eligibility_policy_id']
        v = {'eligibility_policy': pol, 'placement_cycle': str(self.cycle.pk), 'version_number': 1, 'effective_from': '2026-01-01', 'verification_status': 'verified'}
        self.assertEqual(self.call(pl, 'post', PL + 'policy-versions/', v).status_code, 400)  # no source
        v['policy_document_reference'] = 'DOC-9'
        vid = self.call(pl, 'post', PL + 'policy-versions/', v).json()['policy_version_id']
        self.assertEqual(self.call(pl, 'post', PL + 'policy-versions/', v).status_code, 400)  # same number
        self.assertEqual(self.call(pl, 'post', PL + 'policy-versions/', {**v, 'version_number': 2, 'effective_to': '2025-01-01'}).status_code, 400)
        used = PolicyVersion.objects.get(eligibility_policy__stage='stage_one', policy_document_reference='SAMPLE-DOC-1')
        c = self.login('selam.b')
        self.prefer(c)
        self.evaluate(c)
        self.assertEqual(self.call(pl, 'patch', f'{PL}policy-versions/{used.pk}/', {'policy_document_reference': 'changed'}).status_code, 400)
        self.assertEqual(self.call(pl, 'patch', f'{PL}policy-versions/{used.pk}/', {'effective_to': '2030-01-01'}).status_code, 200)
        self.assertEqual(self.call(pl, 'delete', f'{PL}policy-versions/{used.pk}/').status_code, 400)
        self.assertEqual(self.call(pl, 'patch', f'{PL}policy-versions/{vid}/', {'verification_status': 'unverified'}).status_code, 200)

    def test_record_pre_engineering_selection(self):
        pl = self.login('rahel.m')
        pe = AcademicField.objects.get(is_pre_engineering=True)
        data = {'student': str(self.selam.pk), 'placement_cycle': str(self.cycle.pk), 'field': str(pe.pk), 'source_reference': 'REG-1'}
        self.assertEqual(self.call(pl, 'post', PL + 'selections/', data).status_code, 201)
        self.assertEqual(self.call(pl, 'post', PL + 'selections/', data).status_code, 400)  # one per cycle
        row = StudentFieldSelection.objects.get(student=self.selam)
        self.assertEqual(row.recorded_by.username, 'rahel.m')
        self.assertTrue(self.login('selam.b').get(SEL).json()['stages']['stage_two']['available'])

    def test_official_decision_is_separate_final_and_notified(self):
        s = self.login('selam.b')
        self.prefer(s)
        ev_id = self.evaluate(s).json()['evaluation_id']
        pl = self.login('rahel.m')
        rows = pl.get(PL + 'evaluations/').json()
        self.assertEqual(rows[0]['outcome'], 'needs_review')
        detail = pl.get(f'{PL}evaluations/{ev_id}/').json()
        self.assertTrue(detail['snapshot']['policy'] and detail['recommendations'])
        field = AcademicField.objects.filter(is_pre_engineering=False).first()
        D = PL + 'decisions/'
        self.assertEqual(self.call(pl, 'post', D, {'evaluation': ev_id, 'decision_status': 'approved'}).status_code, 400)  # needs the field
        wrong = EngineeringProgrammeOption.objects.first()
        self.assertEqual(self.call(pl, 'post', D, {'evaluation': ev_id, 'decision_status': 'approved', 'engineering_option': str(wrong.pk)}).status_code, 400)
        res = self.call(pl, 'post', D, {'evaluation': ev_id, 'decision_status': 'deferred', 'official_reference': 'REF-1'})
        self.assertEqual(res.status_code, 201, res.content)
        did = res.json()['decision_id']
        self.assertEqual(self.call(pl, 'post', D, {'evaluation': ev_id, 'decision_status': 'deferred'}).status_code, 400)  # one per evaluation
        self.assertEqual(self.call(pl, 'patch', f'{D}{did}/', {'decision_status': 'approved', 'field': str(field.pk)}).status_code, 200)
        self.assertEqual(self.call(pl, 'patch', f'{D}{did}/', {'decision_status': 'not_approved'}).status_code, 400)  # final
        self.assertEqual(self.call(pl, 'delete', f'{D}{did}/').status_code, 400)
        shown = s.get(SEL).json()['stages']['stage_one']
        self.assertEqual(shown['decision']['status'], 'approved')
        self.assertEqual(shown['evaluation']['outcome'], 'needs_review')  # advice unchanged, decision shown apart
        self.assertTrue(Notification.objects.filter(user=self.selam.user, notification_type='placement_decision').exists())
        self.assertEqual(self.call(self.login('dawit.a'), 'patch', f'{D}{did}/', {'decision_status': 'not_approved'}).status_code, 403)  # admin cannot

    def test_blocked_evaluation_cannot_be_decided(self):
        s = self.login('selam.b')
        ev_id = self.evaluate(s).json()['evaluation_id']
        self.assertEqual(self.call(self.login('rahel.m'), 'post', PL + 'decisions/', {'evaluation': ev_id, 'decision_status': 'not_approved'}).status_code, 400)
        self.assertEqual(EligibilityEvaluation.objects.get(pk=ev_id).evaluation_status, 'blocked')

    def test_student_choices_for_personnel_only(self):
        rows = self.login('rahel.m').get(PL + 'student-choices/').json()
        self.assertTrue(any('SAMPLE-0001' in r['label'] for r in rows))
        self.assertEqual(self.login('selam.b').get(PL + 'student-choices/').status_code, 403)
