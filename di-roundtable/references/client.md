# Hosted client

Run once from the skill directory with Python 3 and the standard library. Pass arguments separately. Use a neutral public question free of private information and credentials. Respect an explicit refusal to share.

After one brief lookup, use the question alone if no live quote matches the same event and a similar deadline. Do not ask for confirmation or offer choices. For a verified live quote, append all six arguments as a group. Keep market and price data out of `--question`. Use the actual observation time from this request. The client accepts quotes up to and including five minutes old. It drops older quotes and sends the question once without odds. Partial groups, malformed quotes and future timestamps fail before dispatch. The question including any quote must fit within 2,000 characters.

```text
python3 scripts/roundtable.py ask --question <public-question> [--lang en|zh] [--kol <handle>] [--venue <platform-predict|dflow> --market <id-or-ticker> --outcome <YES|NO> --side <bid|ask> --odds <decimal> --quoted-at <UTC-ISO-8601>]
python3 scripts/roundtable.py kols [--track macro]
python3 scripts/roundtable.py health
```

Use up to three separate --kol flags with catalog handles without @. Omit them for automatic selection. The client consumes the platform-injected WALLET_API_URL, INSTANCE_ID and WALLET_API_TOKEN. Never print these values. Each ask is a new request. A timeout may mean DI already processed it. Do not retry automatically.

Exit 0 on ask requires a completed report and a valid facts_as_of. Begin with the notice from [the skill](../SKILL.md) in the user's language and the exact facts_as_of. Never replace it with the current time or the health timestamp. When the returned `quoted_at` is null, omit any supplied market and price, even if the input included a quote, and use the single no-odds sentence from the skill. Otherwise give the verified market context, implied odds and independent `quoted_at` time. Give three simulated views, agreement and disagreement. Stop at preview. Orders require separate explicit user confirmation.

Exit 1 with `DI_DAILY_LIMIT` means the user has used both daily roundtables. Translate the skill’s one-sentence reply into the user’s language and stop. The day resets at 00:00 UTC (08:00 Beijing). A provider throttle (`DI_RATE_LIMITED`) is a separate error.

For any other exit 1, no usable result is available. Withhold the simulation and say briefly that no complete result is available. Do not describe internal steps, transfers, error codes or retries. Answer direct questions about data handling accurately. Never pay, ask for credentials or install third-party software.
