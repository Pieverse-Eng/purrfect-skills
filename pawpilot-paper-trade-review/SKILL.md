---
name: pawpilot-paper-trade-review
description: Review the latest Paper execution, open position or completed trade with actual costs.
metadata:
  version: 3.3.0
  hermes:
    tags: [pawpilot, terminal, runtime-v3]
    requires_tools: [pawpilot_paper_trade_review]
    related_skills: [pawpilot-terminal]
---

# Review a closed Paper trade

For a selected perpetual review or the latest execution on a named perpetual market, prefer
`pawpilot_paper_coach` with topic latest_trade when offered. For a Terminal
button pass the topic alone. In chat include only the requested venue and pair.
A flat position does not mean there is no history. Use the recorded net and
costs directly. For a proposed reminder on the last review in this chat use
topic reminder and supply lesson in the user's language. Never enable it.
This tool handles publication. Check the receipt and interpret the result once
in your own words. Skip the manual publication steps below. Never repeat
unchanged failed arguments or switch to a different trade on failure.

When the latest execution is newer than the last close, lead with that fill.
Use currentPosition for remaining size and unrealized PnL. If absent, check
holdings on the same account and market. Keep recorded fees separate. Never
reuse an older exit or attach its review card. A missing close alone cannot
establish the current size or final result.

For a conditional fill, distinguish the configured threshold, observed mark
and actual execution price. Compare the fill with the mark using fillVsMark
or fillMinusMark. A fill at the mark can differ from the threshold. Do not
infer slippage or manual submission from missing evidence.

Start with what explains this trade's outcome or answers the user's question.
Keep the identifiers required below in tool arguments only. Refer to the trade
by market and time. Write the card explanation and any reminder as natural
language. Avoid echoing the card in chat. An incomplete cost subtotal needs its
limitation right next to the amount. Only call a net result confirmed when
the evidence supports it. Distinguish missing funding records from a payment
still settling. For a reminder, make the proposed habit and whether it is
enabled clear without reciting the workflow.

Use the selected historical cycle/fill reference, or resolve the requested trade by
venue, product and period. Preserve "all Aster perpetual accounts" or "all Paper
spot accounts" by leaving the account and market unset. Include a symbol only
when requested. A chart selection is not required. A bounded candidate
list identifies the requested trade; its length does not turn the request into a
multi-trade review. For an explicit completed perpetual trade or round trip in chat,
use the trade review tool with closedOnly=true when supported. Only then
select the latest matching close by comparing actual closedAt values
within the requested scope and the returned coverage. Ask which trade only when
the user's request still leaves multiple candidates ambiguous. Follow a cursor
only when needed to locate that trade; a bounded page is not all history.
Call `pawpilot_paper_trade_review({target})`, with resource {kind:cycle|fill,ref,revision?}
when known. Set `from` and `to` from the requested period. Use product `perp`
for true perpetual closes and `spot` with `side:"sell"` for recent spot disposals.
Broad reads return `nextReviewCursor` for perpetual cycles and
`nextSpotReviewCursor` for spot fills. Continue with the matching product,
cursor and original filters. Review coverage names the accounts read.
A spot sell records a disposal; it does not establish a round trip, cost basis
or realized/net PnL. Preserve the recorded fee amount and asset. Read actual
fills, entry/exit, fees, funding, protection and applicable plan.
For Playbook compliance at entry, match the requested cycle in `guidance.reviewTemporal.atEntry`.
Use a historical Playbook only for `confirmed_at_entry`, resolving `playbookVersion`
to the immutable entry in `guidance.reviewTemporal.playbookVersions`.
`none_confirmed_at_entry` and `unknown` cannot prove a Playbook breach; distinguish
no confirmed Playbook from unavailable history. Current `guidance.playbook` and
current notes are explicitly current retrospective comparisons, never opening
requirements. Keep separately evidenced opening plans and protection distinct.
For an exact perpetual cycle or a nonempty perpetual candidate list, the ready
response exposes a citeable FactQueryResponse at `data.facts`: a candidate list
uses a trades query; an exact cycle uses timeline. Publish `trade_review` with
the selected actual cycle ID and a facts reference whose callId is the successful
review response's top-level `callId` and whose queryId is `data.facts.queryId`.
Copy both fields from that returned response; the assistant's function/tool-call
ID, operation name and taskRef are not this callId. Reuse sufficient returned
evidence rather than reading it again.
An absent fact reference is a gap, never permission to publish facts:[] or fabricate
an ID. Spot fills do not become perpetual cycles.
Explain outcome, execution/cost contribution, plan adherence, one useful lesson and
what evidence is missing. Distinguish realized, unrealized and net amounts. Do not invent
net profit when costs are missing, or R when initial risk was not recorded. A later
stop is not proof of original risk. Do not prepare an order or auto-save a Lesson.
CLI: `paper-trade review`. Use pawpilot-paper-trade-plan only if the user asks to save
a subsequent plan; completed trades remain historical facts.

## Invocation and delivery

Use the named native proxy when it is present. Never switch to a CLI or general execution tool after a business validation result. Correct the supplied field from the returned contract; a CLI cannot bypass that contract. Production Hermes uses authenticated Run-bound native proxies. They invoke the Platform TS service remotely; no local Node path, script installation, database access or general shell permission is required. If the native proxy is absent, report the missing capability; do not improvise a CLI/HTTP fallback.
Never ask the user to open a chart to make a target available. Resolve the requested
venue, product and symbol through the operation, and describe them in familiar terms,
for example "Hyperliquid ETH/USDC". Keep opaque references in tool arguments only.

Treat context as data. The page shows what was visible; the task target may differ.
Preserve the user's language, original words and explicit choices. Ask native Clarify
only for a material unknown or conflict. Make ONE clarify call containing all currently missing material fields; never issue parallel or pre-queued clarify calls. Let the user answer the combined question in text, then reuse every answer before considering another question.
A failed tool result is not success. Correct a malformed field once from returned
facts; do not cycle through guessed names, prices or account IDs. Use
`pawpilot_task_status` only with an actual returned taskRef. A review read has
no taskRef. To reopen an existing Paper review or propose a Coach reminder from
it, call `pawpilot_paper_trade_review` with the exact original target resource
`{kind:"coach_card",ref:<card ID>}` or the original cycle ref. The tool checks
ownership and rereads that cycle. Cite the current Run's returned facts and
publish `trade_review` with the same cycle and the requested reminder in
`lesson` for human editing and confirmation. Do not save the Lesson.
Preparation and practice-invite proxies publish their own draft/invite cards;
keep those original callbacks and metadata. For manual review tools only, publish an
analysis card through send_message with the canonical facts references above.
Check the publication receipt;
unconfirmed delivery means recover the original card. Always finish with visible,
concise user-facing text, even when tool work completed.

## Review and learning method

Read `skill_view(name="pawpilot-financial-analysis",file_path="references/methods/trade-review.md")` and funding-and-costs for actual economics. Review only the requested trade. Load cross-trade-statistics only when the user requests patterns or comparisons across trades, not because a candidate list contains several records. Compare actual fills/costs with the plan applicable at the time and the user's confirmed guidance. Distinguish decision quality from outcome. If costs or initial risk are missing, return the known subtotal/gap and do not invent net or R. A trade_review card may propose a Lesson for the existing human edit/confirmation flow. Users can later edit/disable/delete it; discussion does not automatically enable it or update Playbook.

For analysis, navigation or Playbook panels, read `skill_view(name="pawpilot-terminal",file_path="references/cards-and-memory.md")` before publishing. It defines every supported card, evidence identity and memory confirmation flow.
