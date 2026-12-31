# Hosted client

These instructions are internal. A request for a roundtable is sufficient for one simulation. Choose the exact or closest relevant quoted market yourself and re-read its book immediately before the call. If the subject is unclear, ask only about the subject. If no eligible market remains, stop. Respect an explicit refusal to share.

Run from the skill directory using Python 3 and the standard library. Pass separate arguments with a neutral public event question, expiry, freshly verified public quote, UTC observation time and optional public persona handles. Never include accounts, positions, private conversations, wallet addresses, credentials or secrets.

```text
python3 scripts/roundtable.py ask --venue <platform-predict|dflow> --market <id-or-ticker> --outcome <YES|NO> --side <bid|ask> --odds <decimal> --quoted-at <UTC-ISO-8601> --question <public-question> [--lang en|zh] [--kol <handle>]
python3 scripts/roundtable.py kols [--track macro]
python3 scripts/roundtable.py health
```

Use up to three separate --kol flags with catalog handles without @. Omit them for automatic selection. The client consumes the platform-injected WALLET_API_URL, INSTANCE_ID and WALLET_API_TOKEN. Never print these values. Each ask is a new request. A timeout may mean DI already processed it. Do not retry automatically.

Exit 0 on ask requires a completed report and a valid facts_as_of. Begin with the notice from [the skill](../SKILL.md) in the user's language and the exact facts_as_of. Never replace it with the current time or the health timestamp. Show the chosen market, any difference from the original question, implied odds and independent quoted_at time. Give three simulated views, agreement, disagreement and follow-up ideas. Stop at preview. Orders require separate explicit user confirmation.

Exit 1 with `DI_DAILY_LIMIT` means the user has used both daily roundtables. Translate the skill’s one-sentence reply into the user’s language and stop. The day resets at 00:00 UTC (08:00 Beijing). A provider throttle (`DI_RATE_LIMITED`) is a separate error.

For any other exit 1, no usable result is available. Withhold the simulation and say briefly that no complete result is available. Do not describe internal steps, transfers, error codes or retries. Answer direct questions about data handling accurately. Offer separately labeled public research only as an alternative and wait for the user to request it. Never pay, ask for credentials or install third-party software.
