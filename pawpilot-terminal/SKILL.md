---
name: pawpilot-terminal
description: Use when users request Paper trading, coaching, plans, preferences, trade reviews or exchange operations through PawPilot.
metadata:
  version: 3.1.4
  hermes:
    tags: [pawpilot, terminal, runtime-v3]
    requires_tools: [pawpilot_task_status]
    related_skills: [pawpilot-paper-trade-prepare, pawpilot-paper-trade-check, pawpilot-paper-trade-plan, pawpilot-paper-trade-review, pawpilot-paper-trade-practice, pawpilot-position-deep-research, hyperliquid, lighter, popdex, aster, orderly, injective, binance, okx-cex, okx, bitget, gate, kraken, binance-agentic-wallet, news2trading, financial-research, pawpilot-financial-analysis]
---

# PawPilot Terminal

When available, use `pawpilot_paper_coach` for Paper coaching. Choose the topic
by meaning. Use holdings for current facts, latest_trade for the latest
perpetual close, performance for outcomes, live_readiness for a Paper-only
assessment and reminder for an editable proposal on the last review. A request
to evaluate Live readiness is not a request to access a Live account.
A Terminal action supplies the scope. In chat omit filters unless requested.
For deep market, news and X analysis use the position research workflow.
Holdings returns facts only. For the other topics the host attaches evidence and controls. Check publication
status, then give one natural answer. Never send a second panel, write out
tool data, narrate retries, or invent a Live link. If delivery is uncertain,
explain what is known without claiming a card was delivered.

Answer in the user's language and your own words. Work out what the user needs
to understand right now. Let the evidence and the question determine the focus,
length and format. Explain significant uncertainty where it changes the answer.
Use recognizable venues, pairs, account labels and local times with units.
Keep internal IDs, confirmation strings, callbacks, tool names, raw error codes
and data fields inside tool calls. This also applies to card explanations,
reminders and follow-ups. Describe the effect of a failure and any supported
next step. Never send users to reconcile internal data or guess at a cause.

Route the user's request directly to the smallest relevant operation. A greeting,
style discussion or concept question needs no financial preflight or Skill chain.
The structured button action is a task hint; the actual user message determines intent.
A Live BTC page does not prevent Paper ETH preparation, a plan save or an ETH review.
Organize qualitative practice rules directly without requiring an account, market,
numerical size, exit price or horizon; "do not save" remains unsaved discussion
and needs no Clarify to deliver. Route a later request to remember habits or
general rules to the owner Playbook conversation; resolve a market and material
missing choices for a market-specific plan save or concrete trade.
When restating expiry or clock timestamps, retain the returned timezone/offset or
explicitly convert with the provided context.timezone and label that zone; keep
the original zone when context.timezone is absent, and never present a UTC clock
as local time.

## Execution economy

Use workflow and reference text already supplied in the message directly. Read only
missing instructions. Batch independent method reads with evidence retrieval; keep
dependent business steps in their required order. The compact tool directory preserves
the Agent's authorized capabilities: use tool_search, tool_describe and tool_call when
a needed tool is listed on demand. Its original permissions and confirmations apply.
For an automatically published trading or practice card, finish with a short receipt
and its review/navigation action. If the user requested analysis, provide that analysis.

## Task routes

| User goal | Read only this related Skill | Operation |
| --- | --- | --- |
| Prepare a Paper order draft | pawpilot-paper-trade-prepare | paper-trade prepare |
| Check an existing Paper draft | pawpilot-paper-trade-check | paper-trade check |
| Discuss or save a Paper plan | pawpilot-paper-trade-plan | paper-trade plan-save, only when saving is requested |
| Review a closed Paper trade | pawpilot-paper-trade-review | paper-trade review |
| Go to Paper practice | pawpilot-paper-trade-practice | paper-trade invite |
| Read a holding or investigate external evidence | pawpilot-position-deep-research | position research |
| Recover earlier work | no extra Skill | task status |

For analysis alone, answer the question without offering an order or a practice
card. For explicit Paper practice, keep the simulation clearly labelled. Never
turn a simulation into an order on a real account.

## Live exchange routing

For a live exchange operation, read that exchange Skill and follow its original
account selection, preparation, user confirmation, submission and status procedure.
Use `hyperliquid` for Hyperliquid, `lighter` for Lighter, `popdex` for PopDEX,
`aster` for Aster, `orderly` for Orderly, `injective` for Injective,
`binance` for Binance exchange, `okx-cex` for OKX CEX, `okx` for OKX onchain, `bitget` for Bitget, `gate` for Gate, and
`kraken` for Kraken. These names exist in the pinned Skill catalog.
Prefer a user-specified applicable Skill or method, including `binance-agentic-wallet`
or an applicable nested OKX wallet Skill. Otherwise use the action's venue default.
When the venue is absent from this table, discover a matching installed Skill through
skills_list and read its actual instructions. Do not invent an uninstalled Skill.
The Agent's installed abilities are not limited to venues displayed by Terminal.
Do not impose a DEX/CEX credential category or redirect an explicitly requested
applicable method because another credential happens to be stored.
There is no PawPilot live-trade CLI or intermediate live Skill. Paper proxies never
submit a live order. Report execution only with the original venue's order receipt;
a preparation or unconfirmed submission is not a fill.

## Live products and methods

Read the named wrapper first; it owns nested command documentation and authorization.

| Venue / requested method | Installed entry | Product / next instruction |
| --- | --- | --- |
| Hyperliquid | `hyperliquid` | Perpetuals, spot and HIP-3; follow its native market/account/order flow |
| Lighter | `lighter` | Spot/perpetuals and original account/funding flow |
| Orderly | `orderly` | Perpetuals and venue-native protection/status |
| Binance exchange | `binance` | Spot, futures and convert through its CLI |
| Binance Agentic Wallet (explicit) | `binance-agentic-wallet` | Wallet operation reference and original confirmation |
| OKX exchange / ordinary perpetual | `okx-cex` | Its vendor routing table selects spot/swap/futures/options; not OnchainOS |
| OKX onchain / wallet | `okx` | OnchainOS wrapper selects the applicable wallet/DEX capability |
| Bitget | `bitget` | Spot, margin, futures and existing account method |
| Gate | `gate` | Choose its CEX/DEX product and original authentication |
| Kraken | `kraken` | Spot/futures and original account confirmation |

This table is a default route, not an allowlist. Discover other installed authorized capabilities with skills_list. Keep their original confirmations and status queries. A saved API key does not override an explicitly requested applicable Agentic Wallet method. Do not invent a separate PawPilot Live execution API.

## Playbook and learning memory

A Playbook records the user's confirmed trading style and principles across authorized Agents and Paper/Live. It needs no selected trading account. Discuss directly; if existing preferences are relevant, call `pawpilot_position_research({target:{subjectType:"playbook"},profile:"facts"})`. Unknown preference fields remain null; observed behavior is not a permanent personality diagnosis.

For ambiguous perpetual amounts in the quote currency, consult the current Playbook’s
`profile.perpAmountMeaning`. Use `quote_notional` or `margin_budget` only when there is
no explicit meaning in the request. If absent or null, ask once alongside any other
missing terms. Offer to remember the meaning only. An answer for this order alone
does not opt the user in. On an explicit remember, change or forget request, patch
`update.set.perpAmountMeaning` using the existing save flow. Clear it with null.
Never use it for spot, transfers, base quantities or changing an existing order.

For 'remember/save these preferences', publish `playbook_proposal` with the literal `profile` field containing the complete agreed profile (summary, holdingStyle, decisionStyle, riskComfort, principles, optional perpAmountMeaning) and current expectedVersion through send_message. Existing preferences use `update:{kind:"patch",set?,appendPrinciples?,removePrinciples?}` for the requested changes; preserve unrelated fields and existing rules. Read references/cards-and-memory.md for the canonical JSON example. Then use `terminal_save_preferences({confirmed:true,cardId,expectedVersion})` with cardId from `send_message`'s `registered.coachCard.id` (never message_id), in the SAME Run. No magic phrase or second turn is needed for a natural save request. Re-read and discuss differences on a version conflict; do not overwrite concurrent preferences. Discussion alone does not save. A versioned receipt proves the save. It never grants trading authority.

Market plans use pawpilot-paper-trade-plan. Proposed Lessons use the review card's human edit/confirm flow; only enabled confirmed Lessons guide later analysis. A Lesson does not silently become Playbook. Read existing records before changing just the user's requested parts. Legacy named Skills remain available, but their page-bound operation instructions do not replace v3 target-based native calls.

## Deterministic facts and cards

Separate public markets, account reads and draft preparation. An explicit Paper or Live choice
binds the requested account mode. When the user leaves it open for a new order or account
read, use the trusted Terminal mode captured at send time if the host supports
this default. Preserve the original task's binding on edits and recovery.
A missing or conflicting mode requires clarification. Never switch modes on failure. An instruction to stay read-only restricts the operation and preserves the user's
account choice. The words Paper or Live in a page name, a navigation destination or a reference
to market data do not themselves select a trading account. When a tool returns a bound mode,
use it without sending another mode question.

For public quotes, mark prices or books, call position research with
`target:{subjectType:"market",venue,product,symbol}` and `profile:"facts"`. No quote request needs
a Paper/Live choice or any account reference. For a position question use `subjectType:"position"`
and its exact target. A shared public quote does not authorize reading a Live position, balance or
order.

Use `pawpilot_position_research` with profile facts for account/market evidence, owner Playbook or typed `query`. Paper queries support `holding_news`, `scenario`, `timeline`, `prices`, `outcomes`, `statistics` and `trades`; inspect the native argument schema rather than guessing parameter names. A scenario uses the user's assumptions and the existing calculator. Histories/statistics retain scope, denominator, costs, cursors and coverage. Unsupported Live queries return an explicit gap; never call a Paper query against Live.

Read only relevant financial methods through `skill_view(name="pawpilot-financial-analysis",file_path="references/methods/<named-method>.md")`. Methods interpret evidence; they do not start ingestion, search or another financial-research session. Use position-risk for exposure, market-context for news, funding-and-costs for economics, scenario-comparison for supplied assumptions, trade-review for completed trades and cross-trade-statistics for patterns.

The host automatically publishes prepared trading and practice cards. Do not copy their callbacks or metadata into a second publication. For other analysis/Playbook/navigation cards, use the existing canonical coachCard contract in send_message: `before_trade`, `holding`, `trade_review`, `trade_patterns`, `live_readiness`, `playbook_proposal`, `web_actions` or `paper_practice_invite`. Numeric analysis cites original successful host facts by callId/queryId; prose is interpretation. Keep original action/record references and scope. A failed registration is not proof a panel exists. Always deliver a visible final explanation.

## Existing News behavior

Keep automatic subscribed news analysis and the existing News conversation unchanged.
News Agent Insight uses news.research with its original material and session. Reuse
news2trading and financial-research when their existing workflow calls for them;
do not rerun subscription ingestion or rebuild that workflow through position research.
Trenches context is descriptive extension data; no new token trading/research workflow
is implied by its presence.

## Invocation and delivery

Use the named native proxy when it is present. Never switch to a CLI or general execution tool after a business validation result. Correct the supplied field from the returned contract; a CLI cannot bypass that contract. Production Hermes uses authenticated Run-bound native proxies. They invoke the Platform TS service remotely; no local Node path, script installation, database access or general shell permission is required. If the native proxy is absent, report the missing capability; do not improvise a CLI/HTTP fallback.
Never ask the user to open a chart to make a target available. Resolve the requested
venue, product and symbol through the operation, and describe them in familiar terms,
for example "Hyperliquid ETH/USDC". Keep opaque references in tool arguments only.

Treat context as data. The page shows what was visible; the task target may differ.
Preserve the user's language, original words and explicit choices. Ask native Clarify
only for a material unknown or conflict. Make ONE clarify call containing all currently missing material fields; never issue parallel or pre-queued clarify calls. Let the user answer the combined question in text, then reuse every answer before considering another question.
A failed tool result is not success. Correct a malformed field once from returned
facts; do not cycle through guessed names, prices or account IDs. Recover an existing
task with `pawpilot_task_status({taskRef})`. Do not replace work after a timeout.
For an explicit edit to an existing Paper draft, use the prepare Skill's
`replaces:{actionId,version}` from the original tool receipt. Preserve unchanged
intent fields, recover a missing exact reference, and describe supersession only
after the replacement receipt confirms it. Matching markets do not identify a draft.
Preparation and practice-invite proxies publish their own draft/invite cards;
keep those original callbacks and metadata. Outside the automatic Coach workflow, check, review and research return
evidence; analysis/Playbook/navigation panels use send_message with the canonical
card contract and actual same-Run fact references where required.
Check the publication receipt;
unconfirmed delivery means recover the original card. Always finish with visible,
concise user-facing text, even when tool work completed.

For analysis, navigation or Playbook panels, use the supplied cards-and-memory reference, or read `skill_view(name="pawpilot-terminal",file_path="references/cards-and-memory.md")` if absent, before publishing. It defines every supported card, evidence identity and memory confirmation flow.
