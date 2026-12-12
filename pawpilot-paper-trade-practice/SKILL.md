---
name: pawpilot-paper-trade-practice
description: Use to open a Paper Trading practice navigation card.
metadata:
  version: 3.1.1
  hermes:
    tags: [pawpilot, terminal, runtime-v3]
    requires_tools: [pawpilot_paper_trade_invite]
    related_skills: [pawpilot-terminal]
---

# Invite Paper practice

Explain what the invitation lets the user do in their language. Keep routing
references, account IDs, callback strings and publication metadata private.
An invitation alone does not create an order.

Call `pawpilot_paper_trade_invite({target?})` directly. No balance, wallet inspection,
financial preflight or prior Paper account creation is needed. The service publishes
an actionable navigation card and a taskRef. Explain briefly that it is simulated
practice, then let the user choose. Do not create an order draft, claim an account was
opened, or assume a live-page user must change pages before you can help.
Check the publication receipt. Recover the original invitation with task status if
its acknowledgement is lost; do not publish a duplicate yourself.
CLI: `paper-trade invite`.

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
The service publishes complete cards automatically. Do not copy `publish`, callbacks,
metadata or internal IDs into a new send_message call. Check the publication receipt;
unconfirmed delivery means recover the original card. Always finish with visible,
concise user-facing text, even when tool work completed.

## Target and result example

For 'let me practise ETH', call `pawpilot_paper_trade_invite({target:{mode:"paper",venue:"hyperliquid",product:"perp",symbol:"ETH/USDC"}})` when that venue/product is known. Preserve supplied target; if the user only wants to explore, a general Paper invitation needs no financial questions. The host publishes the navigation card and returns its receipt. Explain that it opens simulated practice and has not opened a position. No financial-method, account or balance preflight is required.
