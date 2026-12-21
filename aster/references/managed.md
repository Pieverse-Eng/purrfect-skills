# Connected Aster account

Use this path only for the current instance's connected Aster account, with
the authorized Skill and CLI available in this Run. Never use the external
Pro wallet commands to retry or complete a managed action. An existing
Terminal card must be confirmed in its own workflow.

```sh
purr aster managed readiness
purr aster managed spot account --connection-version <version>
purr aster managed perp account --connection-version <version>
purr aster managed perp position-mode --connection-version <version>
purr aster managed perp positions --connection-version <version>
```

Read only the requested product. Keep the current connection version from
readiness for all reads and drafts. Check integration, account, funding, fee
and mode separately. Unknown or changed authorization blocks a write. In
close-only mode, restrict activity to supported cancellations and actual
perpetual reductions. A Spot sell is a trade. Missing access is not zero.
Compare the exact market, native filters, fees and spendable funds before
any order. Never silently change an account setting to make an order fit.

## Preview

```sh
purr aster managed spot order --connection-version <version> --idempotency-key <key> --client-order-id <clientId> --symbol <pair> --side BUY --type MARKET --quote-quantity <spend>
purr aster managed perp order --connection-version <version> --idempotency-key <key> --client-order-id <clientId> --symbol <pair> --side SELL --position-side BOTH --reduce-only true --type LIMIT --quantity <base> --price <limit> --time-in-force GTC
purr aster managed spot orders --connection-version <version> --symbol <pair>
purr aster managed spot cancel --connection-version <version> --idempotency-key <key> --symbol <pair> --order-id <openId>
```

Use `spot` or `perp` for the selected product's orders, cancellation, status
and fills. These examples are independent actions. Use a separate stable
key per intent and a unique order client ID. Only cancel a verified owned
open order. For a price change, obtain separate consent before cancelling
and again before a new order. Recheck fills and remaining quantity first.

Spot uses base quantity or an explicit quote budget for a market buy. For
perpetuals, verify current side and size. Use `BOTH` for one-way mode and
`--reduce-only true` for a reduction. In hedge mode use `LONG` or `SHORT`
with the opposite side to reduce and omit reduce-only. A conditional order
requires `--stop-price` and for perpetuals the user's trigger source via
`--working-type MARK_PRICE` or `CONTRACT_PRICE`. STOP and TAKE_PROFIT also
require a limit. Never imply standalone triggers are linked or atomic.

## Confirm and recover

Obtain the [owner's confirmation](../SKILL.md#review-and-confirmation) of
the exact current preview. Only then add `--execute true` once to the same
order or cancellation. Never change the connection version to force an
old request through. After submission, refusal or uncertainty recover the
original request and compare exchange observations.

```sh
purr aster managed request --idempotency-key <originalKey>
purr aster managed spot status --connection-version <version> --symbol <pair> --client-order-id <clientId>
purr aster managed spot fills --connection-version <version> --symbol <pair>
```

Use `--order-id` instead of client ID for a cancellation target. Check
the returned operation, product, order and fill quantities. A submitted
request can remain open or partially filled. An unknown result requires
reconciliation on the original account. Never resubmit with a new key.
