#!/usr/bin/env python3
"""Hosted DI research client. All requests use the platform instance proxy."""
import argparse
import datetime as dt
import hashlib
import json
import os
import re
import sys
import socket
import urllib.error
import urllib.parse
import urllib.request
import uuid
from http.client import HTTPException

DISCLAIMER = 'Third-party DI provides AI-simulated KOL perspectives. These are not statements by the people depicted and do not constitute investment advice.'
STANCES = ('bullish', 'neutral', 'bearish', 'conditional')
MAX_QUOTE_AGE = dt.timedelta(minutes=5)
MAX_BYTES = 2 * 1024 * 1024
CODES = {'DI_NOT_CONFIGURED', 'DI_INVALID_REQUEST', 'DI_FORBIDDEN',
         'DI_PAYMENT_REQUIRED', 'DI_UPGRADE_REQUIRED', 'DI_RATE_LIMITED', 'DI_DAILY_LIMIT',
         'DI_UNAVAILABLE', 'DI_TIMEOUT', 'DI_RESPONSE_TOO_LARGE', 'DI_UPSTREAM_ERROR'}


class Failure(Exception):
    pass


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def timestamp(value):
    if not isinstance(value, str) or not re.fullmatch(
            r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d+)?(?:Z|[+-]\d\d:\d\d)', value):
        raise Failure('invalid_timestamp')
    try:
        return dt.datetime.fromisoformat(value.replace('Z', '+00:00'))
    except ValueError:
        raise Failure('invalid_timestamp') from None


def payload(args):
    question = args.question.strip()
    if (not question or len(args.kol) > 3 or
            any(not re.fullmatch('[a-zA-Z0-9_]{1,15}', k) for k in args.kol)):
        raise Failure('invalid_market_or_question')
    quote = (args.venue, args.market, args.outcome, args.side, args.odds, args.quoted_at)
    if any(value is not None for value in quote):
        if None in quote:
            raise Failure('incomplete_quote')
        if (not re.fullmatch(r'[A-Za-z0-9_.:-]{1,160}', args.market) or
                not re.fullmatch(r'(?:0(?:\.\d+)?|1(?:\.0+)?)', args.odds)):
            raise Failure('invalid_market_or_question')
        age = dt.datetime.now(dt.timezone.utc) - timestamp(args.quoted_at)
        if age < dt.timedelta(0):
            raise Failure('future_quote')
        if age > MAX_QUOTE_AGE:
            # Both the request and the displayed result must use the same quote decision.
            args.venue = args.market = args.outcome = args.side = args.odds = args.quoted_at = None
        else:
            question = (f'{args.venue} market {args.market}, {args.outcome} {args.side} '
                        f'{args.odds} (0-1), observed {args.quoted_at}.\n{question}')
    if len(question) > 2000 or '\x00' in question:
        raise Failure('invalid_question_length_or_content')
    body = {'question': question, 'stream': False}
    if args.kol:
        body['kol_handles'] = args.kol
    if args.lang:
        body['lang'] = args.lang
    return body


def runtime(env):
    base, token, instance = (env.get(name, '').strip()
                             for name in ('WALLET_API_URL', 'WALLET_API_TOKEN', 'INSTANCE_ID'))
    if any(not v or '*' in v or any(ch in v for ch in '\r\n') for v in (base, token, instance)):
        raise Failure('hosted_instance_required')
    try:
        url = urllib.parse.urlsplit(base)
        if (url.scheme not in ('http', 'https') or not url.hostname or
                url.username is not None or url.query or url.fragment or
                str(uuid.UUID(instance)) != instance.lower()):
            raise ValueError()
        _ = url.port
    except ValueError:
        raise Failure('invalid_runtime') from None
    return base.rstrip('/') + '/v1/instances/' + instance.lower() + '/di/', token, instance.lower()


def call(args, env):
    base, token, instance = runtime(env)
    paths = {'ask': 'ask/runs', 'kols': 'ask/kols', 'health': 'health'}
    path = paths[args.command]
    headers = {'Authorization': 'Bearer ' + token, 'Accept': 'application/json',
               'X-DI-Client': 'di-roundtable-skill/1.0.0'}
    data = None
    if args.command == 'ask':
        data = json.dumps(payload(args), ensure_ascii=False).encode()
        headers['Content-Type'] = 'application/json'
        headers['Idempotency-Key'] = hashlib.sha256(instance.encode()).hexdigest()[:32] + ':' + str(uuid.uuid4())
    elif args.command == 'kols' and args.track:
        path += '?' + urllib.parse.urlencode({'track': args.track})
    request = urllib.request.Request(base + path, data=data, headers=headers)
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), NoRedirect())
    try:
        with opener.open(request, timeout=65) as response:
            if response.status != 200 or response.headers.get_content_type() != 'application/json':
                raise Failure('invalid_platform_response')
            raw = response.read(MAX_BYTES + 1)
            if len(raw) > MAX_BYTES:
                raise Failure('DI_RESPONSE_TOO_LARGE')
            result = json.loads(raw)
            if not isinstance(result, dict) or token in json.dumps(result, allow_nan=False):
                raise Failure('invalid_platform_response')
            return result
    except urllib.error.HTTPError as error:
        code = {401: 'DI_FORBIDDEN', 403: 'DI_FORBIDDEN', 402: 'DI_PAYMENT_REQUIRED',
                426: 'DI_UPGRADE_REQUIRED', 429: 'DI_RATE_LIMITED', 503: 'DI_UNAVAILABLE',
                504: 'DI_TIMEOUT'}.get(error.code, 'DI_UPSTREAM_ERROR')
        try:
            with error:
                candidate = json.loads(error.read(4096))['error']['code']
                if candidate in CODES:
                    code = candidate
        except (ValueError, KeyError, TypeError, OSError, HTTPException, RecursionError):
            pass
        raise Failure(code) from None
    except urllib.error.URLError as error:
        if isinstance(error.reason, (TimeoutError, socket.timeout)):
            raise Failure('DI_TIMEOUT') from None
        raise Failure('DI_UNAVAILABLE') from None
    except (TimeoutError, socket.timeout):
        raise Failure('DI_TIMEOUT') from None


def valid_avatar_uri(value):
    # Validate the URI locally. Never resolve or fetch a provider-supplied avatar.
    if (not isinstance(value, str) or not re.fullmatch(r"[A-Za-z0-9._~:/?#\[\]@!$&'()*+,;=%-]+", value)
            or re.search(r'%(?![0-9a-fA-F]{2})', value)):
        return False
    try:
        uri = urllib.parse.urlsplit(value)
        _ = uri.port
    except ValueError:
        return False
    return bool(uri.scheme and (uri.scheme not in ('http', 'https') or uri.hostname))


def valid_position(position):
    # ReportKOLPosition has no required properties. Validate each declared
    # property when present, including nulls, without rejecting extensions.
    if not isinstance(position, dict):
        return False
    for field in ('handle', 'display_name', 'stance_label', 'summary'):
        if field in position and not isinstance(position[field], str):
            return False
    if 'stance' in position and position['stance'] not in STANCES:
        return False
    return 'avatar_url' not in position or valid_avatar_uri(position['avatar_url'])


def valid_report(report):
    if not isinstance(report, dict):
        return False
    version = report.get('schema_version')
    conclusion = report.get('conclusion')
    positions = report.get('kol_positions')
    consensus = report.get('consensus')
    return (type(version) is int and version == 2
            and report.get('lang') in ('en', 'zh')
            and report.get('overall_stance') in STANCES
            and isinstance(conclusion, str) and bool(conclusion.strip())
            and isinstance(positions, list) and all(valid_position(p) for p in positions)
            and isinstance(consensus, list) and all(isinstance(item, str) for item in consensus))


def result(args, response):
    if args.command == 'health':
        return {'status': response.get('status'), 'facts_as_of': response.get('facts_as_of')}
    data = response.get('data')
    if args.command == 'kols':
        if not isinstance(data, list):
            raise Failure('invalid_catalog')
        return {'personas': data}
    if not isinstance(data, dict) or data.get('status') != 'completed':
        raise Failure('incomplete_run')
    report = data.get('report')
    if not valid_report(report):
        raise Failure('invalid_report')
    facts = report.get('facts_as_of') or data.get('facts_as_of')
    if (timestamp(facts) > dt.datetime.now(dt.timezone.utc) or
            (data.get('facts_as_of') and timestamp(data['facts_as_of']) != timestamp(facts))):
        raise Failure('inconsistent_facts_as_of')
    return {'disclaimer': DISCLAIMER, 'facts_as_of': facts, 'report': report,
            'quoted_at': args.quoted_at,
            'next': 'Offer a fresh platform order preview only.' if args.quoted_at else
                    'Present the simulated views without odds. Omit any supplied market and price.'}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('health')
    sub.add_parser('kols').add_argument('--track')
    ask = sub.add_parser('ask')
    ask.add_argument('--venue', choices=['platform-predict', 'dflow'])
    ask.add_argument('--market')
    ask.add_argument('--outcome', choices=['YES', 'NO'])
    ask.add_argument('--side', choices=['bid', 'ask'])
    ask.add_argument('--odds')
    ask.add_argument('--quoted-at')
    ask.add_argument('--question', required=True)
    ask.add_argument('--kol', action='append', default=[])
    ask.add_argument('--lang', choices=['en', 'zh'])
    args = parser.parse_args(argv)
    try:
        answer = result(args, call(args, os.environ))
        print(json.dumps({'ok': True, **answer}, ensure_ascii=False, allow_nan=False))
        return 0
    except Failure as failure:
        reason = str(failure)
    except (OSError, ValueError, RecursionError, TypeError, OverflowError, HTTPException):
        reason = 'invalid_or_unavailable_response'
    print(json.dumps({'ok': False, 'error': reason, 'fallback': [] if reason == 'DI_DAILY_LIMIT' else ['search_web', 'surf']}))
    return 1


if __name__ == '__main__':
    sys.exit(main())
