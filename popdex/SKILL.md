---
name: popdex
description: Use for PopDEX (PopDEX 永续、盘口、仓位、模拟盘或实盘) USDT perpetual markets, order books, position analysis and user-directed orders via Terminal or purr popdex.
version: 1.0.0
metadata:
  hermes:
    tags: [pawpilot, popdex, perpetuals]
    related_skills: [pawpilot-terminal, pawpilot-financial-analysis, pawpilot-paper-trade-prepare]
---

# PopDEX

Use this Skill for PopDEX USDT perpetuals. Ordinary chat and public market
research need no exchange account. Do not onboard, fund or check balances as a
side effect of answering a market question.

| Request | Workflow |
| --- | --- |
| “PopDEX 上有 ETH 永续吗？” or “Show the kPEPE book” | [Contract and depth](references/markets.md) |
| “Analyze my PopDEX exposure after the news” | Use the current Run's authorized position or holdings research and `pawpilot-financial-analysis`. Keep private facts out of public searches. |
| User asks for a Paper order or a Live preview | [Account and order boundaries](references/terminal.md) |
| Missing tools, stale prices, an account error or uncertain submission | [Recovery](references/recovery.md) |

Like Hyperliquid and Lighter, standalone PopDEX uses the installed `purr`
CLI and the instance's Platform connection. See [Live commands](references/terminal.md)
for account reads, user-directed order review and receipt recovery. In a Terminal
Run, prefer the native tools and card for that mode. Never fall back to a second
path after a refusal, missing permission, timeout or uncertain submission.

Use only capabilities advertised for this Run, account and product. A listing
or a displayed book never grants account access. Preserve the original order
or position scope for follow-ups. Do not substitute another venue, product or
mode. Never ask for a private key or use a direct venue API.

Explain directional evidence and uncertainty when asked. Leave order entry
out of an analysis-only answer. Do not choose an entry, side, size, leverage
or protection level for the user.
