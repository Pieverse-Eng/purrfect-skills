# External Aster Pro Spot

Use `purr aster spot --help` to verify installed support. The CLI uses
[Aster Spot v3 mainnet](https://github.com/asterdex/api-docs/blob/master/V3%28Recommended%29/EN/aster-finance-spot-api-v3.md).
Ignore vendored Spot testnet examples. For the connected account use the
[managed workflow](managed.md) from the start.

```sh
purr aster spot book --symbol <pair>
purr aster spot account --user <mainWallet>
purr aster spot orders --user <mainWallet> --symbol <pair>
```

Use public market discovery and the Spot book alone for a market question.
Private operations require the selected Aster login wallet's authorization
of the Agent wallet for that product. Never request a secret. Check Spot
trading permission, tradeable status, price and quantity ticks, minimum
notional, fees and free balances. Locked funds cannot be spent. Do not use
perpetual margin, leverage, reduce-only, or internal TEST pairs.

## Draft one action locally

```sh
purr aster spot order --user <mainWallet> --symbol <pair> --side BUY --type MARKET --quote-quantity <spend> --client-order-id <clientId>
purr aster spot order --user <mainWallet> --symbol <pair> --side SELL --type LIMIT --quantity <base> --price <limit> --time-in-force GTC --client-order-id <clientId>
purr aster spot cancel --user <mainWallet> --symbol <pair> --order-id <openOrderId>
```

An explicit market buy budget uses quote quantity. A base-sized order
uses quantity. Never send both. Check allowed time in force on that pair.
Spot FOK is unavailable. For STOP or TAKE_PROFIT include `--stop-price`
and a limit price. For STOP_MARKET or TAKE_PROFIT_MARKET use the trigger
only, with base size. Never promise a guaranteed market execution price.
Identify the exact open order before cancellation. Confirm cancellation
and a later replacement independently.

Obtain [explicit owner confirmation](../SKILL.md#review-and-confirmation)
of the exact draft before adding `--execute true` once. Keep the same main
wallet and original client ID. A client ID helps lookup but does not guarantee
deduplication after a fill. Never blindly replay a timed-out request.

```sh
purr aster spot status --user <mainWallet> --symbol <pair> --client-order-id <clientId>
purr aster spot fills --user <mainWallet> --symbol <pair> --order-id <orderId>
```

Match the original order, filled and open quantities, fees and remaining
balances. Acknowledgement alone does not prove a fill. Preserve large
integer IDs as text. State missing history explicitly.
