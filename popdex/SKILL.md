---
name: popdex
description: Use for PopDEX (PopDEX 永续、盘口、仓位、模拟盘或实盘) USDT perpetual markets, order books, position analysis, user-directed orders, amendments, cancellations and receipts via Terminal or purr popdex.
version: 1.1.1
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
| Current mark price | In Terminal use `pawpilot_position_research` with market facts for this perpetual. A depth quote cannot establish the mark. Report unavailable data explicitly. |
| “PopDEX 上有 ETH 永续吗？” or “Show the kPEPE book” | [Contract and depth](references/markets.md) |
| “Analyze my PopDEX exposure after the news” | Use the current Run's authorized position or holdings research and `pawpilot-financial-analysis`. Keep private facts out of public searches. |
| User asks for a Paper order or a Live preview | [Account and order boundaries](references/terminal.md) |
| “改一下未成交限价单” or “Cancel just this order” | [Amend or cancel](references/terminal.md#amend-or-cancel) |
| “Did the replacement complete?” | [Track the receipt](references/terminal.md#track-the-receipt) |
| Missing tools, stale prices, an account error or uncertain submission | [Recovery](references/recovery.md) |

Standalone PopDEX uses the installed `purr`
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
