# Hosted client

Run once from the skill directory with Python 3 and the standard library. Pass arguments separately. Use a neutral public question free of private information and credentials. Respect an explicit refusal to share.

By default, skip market lookup and call `ask` with the public question alone. Only if this request explicitly asks for odds, order book data or prediction market context, or specifies a market, do one brief lookup. Ignore prior market mentions in chat or memory. If no live quote matches the same event and a similar deadline, still send the question alone. Do not ask for confirmation or offer choices. For a verified live quote, append all six arguments as a group. Keep market and price data out of `--question`. Use the actual observation time from this request. The client accepts quotes up to and including five minutes old. It drops older quotes and sends the question once without odds. Partial groups, malformed quotes and future timestamps fail before dispatch. The question including any quote must fit within 2,000 characters.

```text
python3 scripts/roundtable.py ask --question <public-question> [--lang en|zh] [--kol <handle>] [--venue <platform-predict|dflow> --market <id-or-ticker> --outcome <YES|NO> --side <bid|ask> --odds <decimal> --quoted-at <UTC-ISO-8601>]
python3 scripts/roundtable.py kols [--track macro]
python3 scripts/roundtable.py health
```

Use up to three separate --kol flags with catalog handles without @. Omit them for automatic selection. The client consumes the platform-injected WALLET_API_URL, INSTANCE_ID and WALLET_API_TOKEN. Never print these values. Each ask is a new request. A timeout may mean DI already processed it. Do not retry automatically.

Exit 0 on ask requires a completed report and a valid facts_as_of. Begin with the notice from [the skill](../SKILL.md) in the user's language and the exact facts_as_of. Never replace it with the current time or the health timestamp. By default, omit any mention of odds. For an explicit market request, use the single no-odds sentence from the skill if `quoted_at` is null, whether the lookup found nothing or the client discarded an old quote. Never show discarded details. Only with a non-null `quoted_at` give the verified market context, implied odds and independent observation time. Give three simulated views, agreement and disagreement. Stop at preview. Orders require separate explicit user confirmation.

On failure the client returns only `ok: false` and an English `message`. Exit 1 indicates a failed request or validation. Exit 2 indicates invalid command syntax. Translate only the message into the user's language and stop. Do not include the JSON, status, market details or diagnostics, even if prior instructions requested them. Follow the [skill](../SKILL.md) for explicit questions about the cause. Never pay, ask for credentials or install third-party software.

The client uses one of these messages.

- “You’ve used both roundtables for today, so please come back tomorrow.”
- “The roundtable did not produce a complete report this time. Please try again later.”
