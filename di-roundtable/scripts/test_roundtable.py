"""Offline contract tests. All HTTP goes through a local fake."""
from contextlib import redirect_stdout
from email.message import Message
from io import BytesIO, StringIO
import hashlib
import json
import unittest
from unittest.mock import patch
from urllib.error import HTTPError
import uuid

import roundtable as di

INSTANCE = str(uuid.uuid4())
ENV = {'INSTANCE_ID': INSTANCE, 'WALLET_API_TOKEN': 'fixture-' + str(uuid.uuid4()),
       'WALLET_API_URL': 'http://platform.invalid'}
WHEN = '2026-01-01T14:00:00Z'
ASK = ['ask', '--venue', 'platform-predict', '--market', '125', '--outcome', 'YES',
       '--side', 'ask', '--odds', '0.57', '--quoted-at', WHEN, '--question', 'What changes?']
REPORT = {'data': {'status': 'completed', 'facts_as_of': WHEN,
                   'report': {'conclusion': 'Fixture only'}}}


class Response(BytesIO):
    status = 200
    headers = Message()
    headers['Content-Type'] = 'application/json'


class ClientTest(unittest.TestCase):
    def run_client(self, args, reply=REPORT, env=ENV):
        output = StringIO()
        with patch.dict(di.os.environ, env, clear=True), redirect_stdout(output), \
                patch.object(di.urllib.request, 'build_opener') as build:
            send = build.return_value.open
            if isinstance(reply, Exception):
                send.side_effect = reply
            else:
                send.return_value = Response(json.dumps(reply).encode())
            status = di.main(args)
            self.assertNotIn(ENV['WALLET_API_TOKEN'], output.getvalue())
            result = json.loads(output.getvalue())
            self.assertEqual(status, 0 if result['ok'] else 1)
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
        self.assertEqual(result['facts_as_of'], WHEN)
        self.assertEqual(result['disclaimer'], '第三方 DI 提供的 AI 模拟 KOL 视角、非本人真实发言、不构成投资建议')
        self.assertIn('preview', result['next'])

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

    def test_withhold_unverified_reports(self):
        for item in [{}, {'status': 'failed'}, {'status': 'completed', 'report': {'conclusion': 'x'}},
                     dict(REPORT['data'], facts_as_of='invalid'),
                     dict(REPORT['data'], facts_as_of='2100-01-01T00:00:00Z'),
                     dict(REPORT['data'], report={'conclusion': ENV['WALLET_API_TOKEN']})]:
            result, _ = self.run_client(ASK, {'data': item})
            self.assertNotIn('report', result)
            self.assertEqual(result['fallback'], ['search_web', 'surf'])

    def test_never_echo_errors_or_retry(self):
        for status in (402, 426, 429, 503, 504):
            secret = ENV['WALLET_API_TOKEN']
            error = HTTPError('http://platform.invalid', status, secret, {}, BytesIO(secret.encode()))
            result, _ = self.run_client(ASK, error)
            self.assertEqual(result['fallback'], ['search_web', 'surf'])
        self.assertEqual(self.run_client(ASK, TimeoutError())[0]['error'], 'DI_TIMEOUT')
