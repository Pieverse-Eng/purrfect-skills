---
name: pawpilot-paper-trade-prepare
description: Use to prepare a Paper order card.
metadata:
  version: 3.1.6
  hermes:
    tags: [pawpilot, terminal, runtime-v3]
    requires_tools: [pawpilot_paper_trade_prepare]
    related_skills: [pawpilot-terminal]
---

# Prepare a Paper order

Use your own words in the user's language. Let the card carry the detailed
terms. Keep account and action IDs, callback strings, confirmation commands,
JSON and error codes out of your reply, including on retries and recovery.
Never ask someone to copy or type an internal command. Explain what changed,
what has or has not been submitted and which available control they can use.
For an unknown result, verify the original receipt before claiming success
or failure.

When mentioning expiry, report it with the returned timezone/offset, or explicitly convert using
the provided context.timezone and label the zone; a UTC clock must not be stated
as an unlabelled local deadline.

1. Set `target.mode` for this order from the meaning of the user's request or their
   answer to the mode question. A request to use simulated funds means `"paper"`
   in any language. If the user chose real funds, pass `"live"` for the Live preview.
   When unspecified for a new order, use the trusted Terminal mode at send time
   if the host supports that default. Never pick a mode from a market name, a
   price source or model preference. If scope is still absent or conflicts,
   use native single-select Clarify with `Paper 模拟盘` and `Live 实盘`.
   Retain this choice for the same order. A review request never authorizes execution.
   Use the requested venue, product and symbol or an owned resource reference.
2. Reuse known side, type, amount meaning, leverage, margin mode and protection. A bare
   "100 USDC" may mean margin or notional. Ask once with the other missing terms
   unless the user specified the meaning or the host supplies their opt-in preference.
   For a perpetual quote amount, check the confirmed Playbook's `perpAmountMeaning`
   as described in `pawpilot-terminal`. Only save a meaning when explicitly requested
   and supported. Never remember the size. For perps, never choose missing size,
   leverage or TP/SL levels for the user.
   Apply mechanical venue defaults only when the service returns them explicitly.
3. Call `pawpilot_paper_trade_prepare({target, intent})` with the complete new order.
   Always send `intent.side`, `intent.type` and `intent.sizing`. Size in base units
   uses `base_quantity`, a stated notional uses `quote_notional`, and collateral
   to commit uses `margin_budget`. Preserve the amount as a decimal string and
   carry the stated leverage and margin mode in `intent.risk`.

   For example, a user choosing Paper and requesting a Hyperliquid SOL/USDC
   perpetual market sell of 0.5 SOL at 3x cross gives this tool input:

   ```json
   {
     "target": {"mode":"paper","venue":"hyperliquid","product":"perp","symbol":"SOL/USDC"},
     "intent": {"side":"sell","type":"market","sizing":{"kind":"base_quantity","amount":"0.5","asset":"SOL"},"risk":{"marginMode":"cross","leverage":"3"}}
   }
   ```

   For a reduce-only market or limit order, use this same order tool with `intent.reduceOnly: true`.
   Use the actual user's terms for every order. Omit order expiry on a plain
   immediate market order. Preserve an explicitly requested expiry for resting
   protection. The service supplies the draft review deadline. Omit unrequested
   protection, native type and speculative account references. The service sizes
   and previews the order with the Paper engine.
   When the user edits an existing draft, call `pawpilot_paper_action_prepare` with the updated target and intent and pass
   `replaces:{actionId,version}` from that original successful receipt's `data.action`.
   Keep every unchanged field from the original intent and apply only the user's
   changes. Never select the draft by ticker/market or infer its version from a
   card label. Recover the original task/receipt if the exact action reference is
   missing. Say that the previous draft expired or was superseded only when the
   replacement receipt confirms that transition; preparing an unrelated new card
   does not revoke the old one.
4. On needs_input, ask only the missing material fields. On margin-mode conflict,
   explain the existing position and requested condition using returned current fields.
   Do not attribute it to a past draft/trade without a stored fill/position link;
   history is not proof of its opening time or original margin budget. Do not omit risk, switch to
   isolated, change amount semantics, change a call ID, close a position or transfer
   money to make the operation succeed. A changed user decision becomes a new intent.
   For a malformed input, correct the named field from the user's existing choice
   and resend the complete corrected input once. If a material choice is missing,
   ask for that choice. Never repeat a rejected input or vary unrelated fields.
   For a business refusal with retrySameInput:false, explain its reason and finish.
   A facts call or status lookup cannot turn that failed preparation into a card.
   `PENDING_SETTLEMENT` or another funding code alone does not identify the cause,
   an old position or a previous close. State only the returned blocker and retry
   policy unless the original receipt supplies evidence of that specific cause.
5. The returned complete card contains requested/effective settings and a Review action.
   Check its automatic publication receipt. For a preparation-only request, finish with
   one or two sentences naming the market, the draft status and its Review action;
   the card already contains the estimates. If the user requested analysis, provide it.
   Explain cross-margin exposure using returned collateral and liquidation facts;
   do not infer liquidation or account fund exhaustion from `1 / leverage`.
   A price-PnL comparison with initial margin is not an account solvency threshold.
   The independent human review refreshes the preview and submits; never claim an order
   is placed because a card is ready. Recover taskRef after uncertainty.

CLI: `paper-trade prepare`. Related capabilities: position research profile=facts for
additional evidence; paper-trade check for inspecting an existing draft without a card.

## Native Paper accounts

Use the returned account, market capabilities, simulation rules and precision
version. Venue/catalog coverage does not mean every order type is enabled. On
`UNSUPPORTED_CAPABILITY`, preserve the requested risk/protection and explain the
returned limit; do not silently remove it or substitute a Live order.

For `paper-sim-v2`, sizing, fees, margin and execution previews come from the
Nautilus-backed service. Preserve exact values in tools and order review.
In prose choose useful precision, label approximations and keep units. Never
round a small nonzero amount to zero or change a requested term. Do not
reconstruct quantity or financial formulas. These are Paper simulation rules, not the
venue's real fees or complete live risk model. Real market data does not make a
Paper fill a real exchange trade or lock the preview price.

A prepared action belongs to the account's epoch when it was created. On
`PAPER_EPOCH_MISMATCH`, explain that the draft does not match the current account
epoch; describe a reset only when returned facts confirm it. Do not replace its epoch, auto-create a new card or replay the old
confirmation. A new user request can prepare a new card for fresh human review.

After human confirmation, HTTP 202 / `accepted` means queued, not filled. Read
the original task/action receipt and committed order/fill/fee evidence before
claiming execution. After a timeout, recover the same `taskRef`; never change
call IDs, request keys or account epoch to submit again. A final rejection such
as `stale_market_data` is a refusal, not a fill; explain it and preserve the
original receipt. Do not reprepare automatically from a rejected confirmation.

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

## Other Paper lifecycle drafts

Older runtimes expose edits and lifecycle operations through the original prepare tool. Use that form only if the registered tool schema includes `replaces` or `action` and the separate action tool is unavailable.

Use `pawpilot_paper_action_prepare({target, action})` for Paper account, position and existing-order actions. For an existing order use target.resource {kind:"order",ref:<owned order reference>}; the host resolves its original account and market. Do not ask the user to switch charts. Supported typed actions are amend_order, cancel_order, cancel_all, position_protection, margin_adjustment, transfer, claim and legacy explain. Use margin_adjustment to change collateral on an existing position. Read native schemas and original order/position versions; preserve all financial fields. Use action.request.expectedVersion where required. cancel_all's accountIds must be the intended owned set. Transfer/claim do not need a market or side. All financial actions still produce a draft for independent manual review, including claiming simulated funds. explain is nonexecution compatibility.

Example cancellation: `pawpilot_paper_action_prepare({target:{mode:"paper",resource:{kind:"order",ref:orderId}},action:{kind:"cancel_order",orderId,request:{expectedVersion:version}}})`. The result is a cancellation proposal, not a cancelled order. For a margin conflict, describe the requested and existing configuration and ask for the user's choice. Only a real changed user decision starts a new intent; never omit risk fields, change call IDs or close/transfer to defeat the conflict.

For a wallet transfer, the Paper wallet is the portfolio wallet. Pass the literal `"wallet"`
as `fromAccountId` or `toAccountId` where requested. Resolve the other endpoint to its exact owned
venue account using account facts and the requested product and settlement asset. Do not infer
the wallet from the first venue row, a positive cash balance or the active chart. When an endpoint
is still ambiguous, ask about that endpoint before preparing. State the effective From, To and
amount from the card receipt and leave both balances untouched until independent human review.
