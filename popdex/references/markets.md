# Contract and depth

Call `discover_markets` for the exact native base.

```json
{"query":"kPEPE","product":"perpetual","venues":["popdex"]}
```

Keep the original case. Match venue, native symbol, USDT settlement and
product. Preserve the exact instrumentId, numeric-string marketId, base,
priceTick, quantityTick, limits, status and sourceAsOf from one row. A scaled
contract such as kPEPE has its own units. Never synthesize an ID from a
ticker, convert it to PEPE, or treat a ticker match as verified equivalence.
If several contracts fit, use the user's exact choice before continuing.

For public depth, use the Terminal's market facts if they already cover it.
Otherwise, where the installed CLI advertises the command in `purr popdex --help`,
use the returned selectors verbatim.

```sh
purr popdex book --instrument-id <instrumentId> --base <base> --market-id <marketId>
```

Use the first bid and ask with their quantities, observation and source times.
Depth is in native units, for display only. It cannot guarantee a fill.
PopDEX does not participate in spot planning or cross-venue execution
comparison through this tool. See [recovery](recovery.md) for incomplete data.
