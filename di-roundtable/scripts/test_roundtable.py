"""Offline contract tests. All HTTP goes through a local fake."""
from contextlib import redirect_stderr, redirect_stdout
from email.message import Message
from io import BytesIO, StringIO
import hashlib
import json
import unittest
from unittest.mock import patch
from urllib.error import HTTPError
import uuid

import roundtable as di

GENERIC = {'ok': False, 'message': 'The roundtable did not produce a complete report this time. Please try again later.'}
DAILY = {'ok': False, 'message': 'You’ve used both roundtables for today, so please come back tomorrow.'}
INSTANCE = str(uuid.uuid4())
ENV = {'INSTANCE_ID': INSTANCE, 'WALLET_API_TOKEN': 'fixture-' + str(uuid.uuid4()),
       'WALLET_API_URL': 'http://platform.invalid'}
WHEN = '2026-01-01T14:00:00Z'
ASK = ['ask', '--venue', 'platform-predict', '--market', '125', '--outcome', 'YES',
       '--side', 'ask', '--odds', '0.57', '--quoted-at', WHEN, '--question', 'What changes?']
POSITION = {'handle': 'fixture', 'display_name': 'Test persona',
            'avatar_url': 'https://example.invalid/fixture.jpg', 'stance': 'neutral',
            'stance_label': 'Neutral', 'summary': 'Fixture only'}
V2 = {'schema_version': 2, 'lang': 'en', 'overall_stance': 'conditional',
      'conclusion': 'Fixture only', 'consensus': ['Test only'],
      'kol_positions': [POSITION, {'handle': 'second', 'stance': 'bullish'},
                        {'handle': 'third', 'stance': 'bearish'}]}
REPORT = {'data': {'status': 'completed', 'facts_as_of': WHEN, 'report': V2}}


class Response(BytesIO):
    status = 200
    headers = Message()
    headers['Content-Type'] = 'application/json'


class ClientTest(unittest.TestCase):
    def run_client(self, args, reply=REPORT, env=ENV, failure_status=1):
        output, errors = StringIO(), StringIO()
        now = di.timestamp('2026-01-01T14:05:00Z')
        with patch.dict(di.os.environ, env, clear=True), redirect_stdout(output), redirect_stderr(errors), \
                patch.object(di.dt, 'datetime', wraps=di.dt.datetime) as clock, \
                patch.object(di.urllib.request, 'build_opener') as build:
            clock.now.return_value = now
            send = build.return_value.open
            if isinstance(reply, Exception):
                send.side_effect = reply
            else:
                send.return_value = Response(json.dumps(reply).encode())
            status = di.main(args)
            self.assertEqual(errors.getvalue(), '')
            self.assertNotIn(ENV['WALLET_API_TOKEN'], output.getvalue())
            result = json.loads(output.getvalue())
            self.assertEqual(status, 0 if result['ok'] else failure_status)
            if not result['ok']:
                self.assertIn(result, (GENERIC, DAILY))
                self.assertEqual(output.getvalue(), json.dumps(result, ensure_ascii=False) + '\n')
            if send.called:
                self.assertIsInstance(build.call_args[0][1], di.NoRedirect)
                send.assert_called_once()
            return result, send.call_args[0][0] if send.called else None

    def test_ask(self):
        result, req = self.run_client(ASK + ['--kol', '0xSun', '--lang', 'en'])
        self.assertEqual(req.full_url, f'http://platform.invalid/v1/instances/{INSTANCE}/di/ask/runs')
        self.assertEqual(req.get_header('Authorization'), 'Bearer ' + ENV['WALLET_API_TOKEN'])
        self.assertTrue(req.get_header('Idempotency-key').startswith(hashlib.sha256(INSTANCE.encode()).hexdigest()[:32] + ':'))
        self.assertEqual(req.get_header('X-di-client'), 'di-roundtable-skill/1.0.0')
        body = json.loads(req.data)
        self.assertFalse(body['stream'])
        self.assertEqual(body['kol_handles'], ['0xSun'])
        self.assertIn(f'platform-predict market 125, YES ask 0.57 (0-1), observed {WHEN}', body['question'])
        self.assertIs(result['ok'], True)
        self.assertEqual(result['report'], V2)
        self.assertEqual(result['facts_as_of'], WHEN)
        self.assertEqual(result['disclaimer'], 'Third-party DI provides AI-simulated KOL perspectives. These are not statements by the people depicted and do not constitute investment advice.')
        self.assertEqual(set(result), {'ok', 'report', 'facts_as_of', 'disclaimer', 'quoted_at', 'next'})
        self.assertEqual(result['next'], 'Offer a fresh platform order preview only.')
        self.assertEqual(result['quoted_at'], WHEN)

    def test_fresh_and_exactly_five_minutes(self):
        for observed in ('2026-01-01T14:04:59Z', '2026-01-01T15:00:00+01:00'):
            with self.subTest(observed=observed):
                result, req = self.run_client(ASK + ['--quoted-at', observed])
                self.assertEqual(result['quoted_at'], observed)
                self.assertIn(f'YES ask 0.57 (0-1), observed {observed}', json.loads(req.data)['question'])

    def test_expired_quote_only_changes_display_guidance(self):
        plain = ['ask', '--question', 'Will Bitcoin reach a new high next month?', '--lang', 'en']
        expected, bare = self.run_client(plain)
        for observed in ('2026-01-01T13:59:59.999999Z', '2026-01-01T08:32:00Z'):
            with self.subTest(observed=observed):
                args = ASK[:-2] + ['--market', '5776147', '--quoted-at', observed] + plain[1:]
                result, req = self.run_client(args)
                self.assertEqual(req.data, bare.data)
                self.assertEqual(result, dict(expected, next=result['next']))
                self.assertIsNone(result['quoted_at'])
                self.assertIn('one sentence that no matching market odds are available', result['next'])
                for value in ('5776147', '0.57', observed):
                    self.assertNotIn(value, req.data.decode())
                    self.assertNotIn(value, json.dumps(result))

    def test_future_and_malformed_quotes_are_rejected(self):
        for field, value in [
                ('--quoted-at', '2026-01-01T14:05:00.000001Z'),
                ('--quoted-at', 'yesterday'),
                ('--odds', 'NaN')]:
            result, req = self.run_client(ASK + [field, value])
            self.assertIsNone(req)
            self.assertEqual(result, GENERIC)

    def test_question_only(self):
        for question in ('Will Bitcoin set a new all-time high next month?',
                         'How can public libraries encourage reading?'):
            with self.subTest(question=question):
                result, req = self.run_client(['ask', '--question', question])
                self.assertEqual(req.get_method(), 'POST')
                self.assertTrue(req.full_url.endswith('/di/ask/runs'))
                self.assertEqual(json.loads(req.data), {'question': question, 'stream': False})
                self.assertTrue(result['ok'])
                self.assertIsNone(result['quoted_at'])
                self.assertEqual(result['report'], V2)
                self.assertEqual(result['facts_as_of'], WHEN)
                self.assertEqual(result['disclaimer'], di.DISCLAIMER)
                self.assertEqual(result['next'], 'Present the three simulated perspectives.')

    def test_partial_quotes_never_call_platform(self):
        pairs = list(zip(ASK[1:-2:2], ASK[2:-2:2]))
        for mask in range(1, (1 << len(pairs)) - 1):
            args = [arg for i, pair in enumerate(pairs) if mask & (1 << i) for arg in pair]
            with self.subTest(args=args):
                result, req = self.run_client(['ask', *ASK[-2:], *args])
                self.assertIsNone(req)
                self.assertEqual(result, GENERIC)

    def test_reads_and_no_redirect(self):
        for args, suffix in [(['health'], 'health'), (['kols', '--track', 'macro'], 'ask/kols?track=macro')]:
            result, req = self.run_client(args, {'status': 'ok', 'data': []})
            self.assertTrue(result['ok'])
            self.assertEqual(req.get_method(), 'GET')
            self.assertTrue(req.full_url.endswith('/di/' + suffix))
            self.assertIsNone(di.NoRedirect().redirect_request(req, None, 302, '', {}, 'https://other.invalid'))

    def test_invalid_inputs_never_call_platform(self):
        for args in [ASK[:-1] + ['x' * 2000], ASK + ['--odds', 'NaN'], ASK + ['--odds', '1.1'],
                     ASK + ['--quoted-at', 'yesterday'], ASK + ['--kol', 'bad?'],
                     ASK + ['--kol', 'a'] * 4, ASK + ['--question', '  ']]:
            self.assertIsNone(self.run_client(args)[1])
        for env in [{}, dict(ENV, INSTANCE_ID='../'), dict(ENV, WALLET_API_URL='https://user@other.invalid')]:
            self.assertIsNone(self.run_client(ASK, env=env)[1])

    def assert_withheld(self, data):
        result, request = self.run_client(ASK, {'data': data})
        self.assertIsNotNone(request)  # run_client also asserts exactly one call
        self.assertEqual(result, GENERIC)

    def assert_invalid_report(self, report):
        self.assert_withheld(dict(REPORT['data'], report=report))

    def test_required_fields(self):
        self.assert_invalid_report({'conclusion': 'Fixture only'})
        for field in V2:
            with self.subTest(missing=field):
                self.assert_invalid_report({k: v for k, v in V2.items() if k != field})

    def test_invalid_report_values(self):
        cases = {
            'schema_version': ['2', 2.0, 1, 3, True, False, None],
            'lang': [None, ['zh'], 'fr', 'EN'],
            'overall_stance': [None, {}, 'unknown', 'BULLISH'],
            'conclusion': [None, 33, '', '  '],
            'kol_positions': [None, 'text', {}, [POSITION, 13], [None], [['nested']]],
            'consensus': [None, {}, 'text', ['valid', 13], [False], [None], [[]]],
        }
        for field, values in cases.items():
            for value in values:
                with self.subTest(field=field, value=value):
                    self.assert_invalid_report(dict(V2, **{field: value}))

    def test_invalid_position_fields(self):
        for field in POSITION:
            for value in [None, 7, True, [], {}]:
                with self.subTest(field=field, value=value):
                    invalid = dict(POSITION, **{field: value})
                    self.assert_invalid_report(dict(V2, kol_positions=[POSITION, invalid]))
        for invalid in [{'stance': 'unknown'}, {'stance': 'Neutral'}, {'avatar_url': 'relative'},
                        {'avatar_url': 'https://'}, {'avatar_url': 'https://bad host/img'},
                        {'avatar_url': 'https://example.invalid/%xx'}]:
            with self.subTest(position=invalid):
                self.assert_invalid_report(dict(V2, kol_positions=[invalid]))

    def test_valid_variants_preserve_original_time(self):
        same_time = '2026-01-01T15:00:00+01:00'
        for stance in ['bullish', 'neutral', 'bearish', 'conditional']:
            with self.subTest(stance=stance):
                report = dict(V2, lang='zh', overall_stance=stance, facts_as_of=same_time,
                              kol_positions=[{'stance': stance}], consensus=[])
                result, _ = self.run_client(ASK, {'data': dict(REPORT['data'], report=report)})
                self.assertIs(result['ok'], True)
                self.assertEqual(result['facts_as_of'], same_time)
                self.assertEqual(result['report'], report)
                self.assertEqual(result['disclaimer'], di.DISCLAIMER)

    def test_withhold_unverified_reports(self):
        for item in [{}, dict(REPORT['data'], status='failed'),
                     dict(REPORT['data'], status='in_progress'),
                     {'status': 'completed', 'report': V2},
                     dict(REPORT['data'], facts_as_of='invalid'),
                     dict(REPORT['data'], facts_as_of='2100-01-01T00:00:00Z'),
                     dict(REPORT['data'], report=dict(V2, facts_as_of='2026-01-01T13:00:00Z')),
                     dict(REPORT['data'], report=dict(V2, conclusion=ENV['WALLET_API_TOKEN']))]:
            self.assert_withheld(item)

    def test_daily_limit_is_distinct_from_upstream_throttling(self):
        for code in ('DI_DAILY_LIMIT', 'DI_RATE_LIMITED'):
            body = json.dumps({'error': {'code': code}}).encode()
            error = HTTPError('http://platform.invalid', 429, 'limited', {}, BytesIO(body))
            result, _ = self.run_client(ASK, error)
            self.assertEqual(result, DAILY if code == 'DI_DAILY_LIMIT' else GENERIC)

    def test_never_echo_errors_or_retry(self):
        secret = 'HTTP 503 DI_UPSTREAM_ERROR ' + ENV['WALLET_API_TOKEN']
        for status in (402, 426, 429, 503, 504):
            for body in (secret.encode(), b'{"error":{"code":"DI_UPSTREAM_ERROR"}}'):
                error = HTTPError('http://platform.invalid', status, secret, {}, BytesIO(body))
                result, req = self.run_client(ASK, error)
                self.assertIsNotNone(req)
                self.assertEqual(result, GENERIC)
        for reply in (TimeoutError(secret), {'error': secret}, [secret], RuntimeError(secret)):
            result, req = self.run_client(ASK, reply)
            self.assertIsNotNone(req)
            self.assertEqual(result, GENERIC)

    def test_parser_does_not_echo_arguments_or_usage(self):
        for args in ([], ['ask'], ASK + ['--side', 'DI_UPSTREAM_ERROR']):
            result, req = self.run_client(args, failure_status=2)
            self.assertIsNone(req)
            self.assertEqual(result, GENERIC)
