# Hosted client

Run from the skill directory using Python 3 and the standard library. Supply arguments as separate values, with the actual current market data from step 1. Use a public event question and include the relevant expiry. Do not paste credentials.

```text
python3 scripts/roundtable.py ask --venue <platform-predict|dflow> --market <id-or-ticker> --outcome <YES|NO> --side <bid|ask> --odds <decimal> --quoted-at <UTC-ISO-8601> --question <public-question> [--lang en|zh] [--kol <handle>]
python3 scripts/roundtable.py kols [--track macro]
python3 scripts/roundtable.py health
```

Use up to three separate --kol flags with catalog handles without @. Omit them for automatic selection. The client consumes the platform-injected WALLET_API_URL, INSTANCE_ID and WALLET_API_TOKEN. Never print these values. Each ask is a new request. A timeout may mean DI already processed it. Do not retry automatically.

Exit 0 on ask requires a completed report and a valid facts_as_of. Never replace it with the current time or the health timestamp. Present the mandatory notice and offer preview only. Exit 1 means no usable result. For 402, 426, 429, 503 or timeout, report the service limitation and offer search_web or surf instead. Never pay, ask for credentials or install third-party software.
