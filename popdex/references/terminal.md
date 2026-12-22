# Account and order boundaries

In Terminal, use only the authenticated host tools scoped to this
user, instance and account. Reuse the position or holdings research workflow.
Do not infer a balance or a zero position from missing access.

For a new order follow `pawpilot-terminal` and its order preparation Skill.
Use the explicit user mode, then the trusted Terminal mode at send time when
the host supports that default. Retain an existing task's selected mode.
For missing or conflicting mode or a switch from Paper to Live, obtain the
native mode choice. Preserve target.modeSource and the selected mode.
Use `pawpilot_paper_lookup` before a Paper amendment or cancellation.
Use `pawpilot_rule_prepare` for mark alerts and Paper conditions. Never
substitute an immediate order.
Reuse all stated parameters and ask for remaining material inputs together.
Do not guess the meaning of an amount.

- Paper requires a simulated account and the Paper catalog for this product.
  Use the host's registered Paper card and its receipt.
- Live requires an authorized account and an explicitly supported operation.
  Use the host's review flow. Only the human can authorize the reviewed order.
  Exit-only access cannot increase exposure.
- If preparation is unavailable, keep available analysis and explain the
  limitation. Never convert a Paper practice card into a Live order.

## Standalone Live commands

Use this path only in a private session with the authorized instance, outside
the Terminal card workflow. Confirm support with `purr popdex --help`. Use
`purr popdex status` to check access, then fetch only necessary facts with
`purr popdex account`, `positions`, `orders`, `position-mode` or
`leverage --symbol <native>`. A missing command or denied request ends this path.
Paper orders always use the Paper tools.

For an explicit Live request, require `prepare` and honor `exitOnly`. Reuse the
same UUID v4 for one task, including retries. Resolve the native market with
[discovery](markets.md). Use the current account settings. The limit price comes
from the user. For market orders use the fresh ask for buys or bid for sells
as a reference. Preserve native quantity and the user's position intent.

```sh
purr popdex order --request-id <uuid> --instrument-id <instrumentId> --market-id <marketId> \
  --type <market-or-limit> --side <buy-or-sell> --quantity <native> --price <price> \
  --leverage <current> --position-side <both-long-or-short> --margin <cross-or-isolated>
```

Use `--reduce-only` for a reduction of a confirmed existing position with
the opposite side and quantity no greater than actual exposure. A plain market
order is IOC with a 50 bps slippage setting. Its price is a reference. A plain
limit is GTC. The native Terminal can separately review a one-time mark
trigger when enabled. The standalone CLI does not create triggers.
Never drop a requested condition or protection leg to fit the command. Send the
returned private review link to the owner only. Keep relative links on
the current trusted Terminal origin. Never prepend a guessed domain or
move a preview review into production. State that the Live order awaits
their confirmation in Terminal. Never click it, approve, sign or submit on behalf
of the owner. A link lasts five minutes. Terminal checks the current market
and account again before confirmation.

## Amend or cancel

Inspect `purr popdex orders --symbol <native>`. Orders and positions are snapshots with no pagination. Missing rows cannot prove that an order was cancelled or filled. Amend only a plain GTC limit with no attached protection. Match the account, exact market, side and
owned open order. Keep the full integer order ID as text. Recheck the
unfilled quantity after partial fills. Never use a prior entry as a position
ID or cancel a protection, conditional or unrelated order.

```sh
purr popdex cancel --request-id <uuid> --instrument-id <instrumentId> --market-id <marketId> --order-id <openOrderId>
purr popdex amend --request-id <uuid> --instrument-id <instrumentId> --market-id <marketId> \
  --order-id <openOrderId> --remaining-qty <observedRemaining> --type limit \
  --quantity <newQuantity> --price <newLimit> --side <unchangedSide> \
  --leverage <current> --position-side <currentSide> --margin <currentMode>
```

Both commands produce a private owner review only. Amendment replaces one
ordinary opening limit with another. Preserve all unchanged terms, including
side, mode and remaining size. A changed remainder requires a fresh review.
Explain that cancellation can succeed while replacement fails. Never split
this into independent commands. Exit-only permits a supported cancellation,
never an opening replacement.

## Track the receipt

Use `purr popdex request --request-id <uuid>` with the original review ID.
In Terminal recover the original task and its current owner-scoped receipt.
A pending or missing receipt gives no permission to create another task.
For replacements, `cancelling` and `submitting` are in progress. A
`cancel_failed` result leaves the original order to recheck. At `cancelled`
the original was cancelled and replacement stopped. At `failed` the new
order failed after cancellation. Even `completed` proves only that the
operation completed. Verify open orders, actual fills where available and
remaining exposure separately. See [recovery](recovery.md).
