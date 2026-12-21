# Account and order boundaries

In Terminal, use only the authenticated host tools scoped to this
user, instance and account. Reuse the position or holdings research workflow.
Do not infer a balance or a zero position from missing access.

For a new order follow `pawpilot-terminal` and its order preparation Skill.
Use the explicit user mode, then the trusted Terminal mode at send time when
the host supports that default. Retain an existing task's selected mode.
With missing or conflicting scope, resolve the conflict before preparing.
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

Use `--reduce-only` for a reduction. These commands support simple orders only.
Never drop a requested condition or protection leg to fit the command. Send the
returned private review link to the owner only. State that the Live order awaits
their confirmation in Terminal. Never click it, approve, sign or submit on behalf
of the owner. A link lasts five minutes. Terminal checks the current market
and account again before confirmation.

Use `purr popdex request --request-id <uuid>` for the original receipt. A
pending or missing receipt gives no permission to create another task. Check
actual fills separately. See [recovery](recovery.md).
