---
name: aster
description: Use for Aster DEX Spot and perpetual futures market analysis, balances, positions, orders, protection, cancellation, receipts, transfers and deposits.
metadata:
  openclaw:
    primaryEnv: ASTER_USER_WALLET
---

# Aster DEX

Resolve the exact product, symbol, quote asset, precision and limits with the
current market tools. An Aster Spot balance and a perpetual position have
different risks and order fields. Public analysis requires no login, account
setup or permission change. Use the requested book or futures market data below.
Never send a simulation or an analysis-only request to a Live execution command.

## Select the requested account

- For an existing host-bound action keep its native human review and receipt.
  Never submit a second CLI order to complete a host task.
- For the instance's connected Aster account, follow [Managed Spot and
  perpetuals](references/managed.md). Inspect `purr aster managed --help`.
  Use its readiness, connection version and journal. No user address is needed.
- For a separate Aster login wallet explicitly authorized to use this Agent's
  API wallet, follow [Spot](references/spot.md) or the external futures
  workflow below. Verify that the selected product is authorized. A futures
  grant cannot establish Spot permission. Never ask for private keys.
- If the account is ambiguous, ask once. Never substitute a wallet, credential,
  direct HTTP request or other method after a denial, missing capability,
  policy hold, timeout or uncertain receipt. Missing access never means a
  zero balance. Do not configure an account merely for research.

## Review and confirmation

Before each write show the action, account, product, symbol, side, quantity
and unit, limit, trigger and price source, time in force, expected costs,
leverage, margin, reduction intent or target order where applicable. A market
order does not guarantee a price. Never drop an unsupported term to fit the CLI.
Require explicit owner confirmation of the unchanged review. Any change of
account, price, size, trigger, cancellation or other material term requires
a new review. Confirm funding, leverage and permission changes separately.
Observe fills and remaining orders independently after any submission.

## External futures account

Use `ASTER_USER_WALLET` or the confirmed Aster main login wallet as
`--user`. Ask for that public address only when missing. If the user
requests setup, show them how to authorize the address returned by
`purr wallet address --chain-type ethereum --chain-id 56` in Aster Pro API
with only the necessary rights. Never request the signer or private keys.

`purr aster api` signs with the managed wallet and sends to the futures
API. Omit `--signer` in ordinary use. Never use vendor signing scripts,
manual signing, or private-key options.

## Runtime Requirements

- `python3` is available in the instance runtime
- The vendor client is at `./skills/aster/vendor/aster_api.py` (market data only)
- `purr` CLI is at `/usr/local/bin/purr` (authenticated calls)

## Read Path — Market Data (No Auth)

Use the vendor client directly for public data:

```bash
cd ./skills/aster/vendor
python3 aster_api.py ticker --symbol BTCUSDT
python3 aster_api.py ticker-24hr --symbol BTCUSDT
python3 aster_api.py depth --symbol BTCUSDT --limit 5
python3 aster_api.py klines --symbol BTCUSDT --interval 1h --limit 10
python3 aster_api.py premium-index --symbol BTCUSDT
python3 aster_api.py funding-rate --symbol BTCUSDT
python3 aster_api.py funding-info --symbol BTCUSDT
python3 aster_api.py trades --symbol BTCUSDT --limit 20
python3 aster_api.py exchange-info
python3 aster_api.py server-time
python3 aster_api.py book-ticker --symbol BTCUSDT
```

See `vendor/futures-market-data/SKILL.md` for full endpoint reference.

## Write Path — Authenticated API Calls

For external futures `purr aster api` signs and sends immediately. POST and DELETE are writes even without an execute flag.

```bash
purr aster api --endpoint /fapi/v3/balance \
  --user <USER_WALLET>
```

For endpoints with extra params, add them as flags:

```bash
purr aster api --method POST --endpoint /fapi/v3/order \
  --user <USER_WALLET> \
  --symbol BTCUSDT --side BUY --type LIMIT --newClientOrderId <stable-id> \
  --quantity 0.001 --price 50000 --timeInForce GTC
```

Returns raw JSON from fapi.asterdex.com.

## Deposit Path — On-chain Deposits

Use `vendor/deposit-fund/reference.md` for the full deposit workflow. Deposits use `purr aster deposit`, not `purr aster api`. Run the command without `--execute` first to preview the generated steps.

Preview first:

```bash
purr aster deposit \
  --token <token_ticker_or_address> \
  --amount-wei <amount_wei> \
  --wallet <wallet_address> \
  --chain-id <1|56|42161>
```

Show the token, raw amount, funding wallet, source chain, broker ID, and any approval step. Ask for explicit confirmation before execution.

After confirmation, rerun the same command with `--execute`:

```bash
purr aster deposit \
  --token <token_ticker_or_address> \
  --amount-wei <amount_wei> \
  --wallet <wallet_address> \
  --chain-id <1|56|42161> \
  --execute
```

## Execution Flow — Check Account Balance

```bash
purr aster api --endpoint /fapi/v3/balance \
  --user <USER_WALLET>
```

## Execution Flow — Account Overview

```bash
purr aster api --endpoint /fapi/v3/account \
  --user <USER_WALLET>
```

## Execution Flow — Place Order

1. Get price: `cd ./skills/aster/vendor && python3 aster_api.py ticker --symbol BTCUSDT`
2. Show order details and ask for confirmation
3. Place order:
```bash
purr aster api --method POST --endpoint /fapi/v3/order \
  --user <USER_WALLET> \
  --symbol BTCUSDT --side BUY --type LIMIT --newClientOrderId <stable-id> \
  --quantity 0.001 --price 50000 --timeInForce GTC
```
4. Verify the returned client ID and status. Reconcile uncertain orders with
   `purr aster api --endpoint /fapi/v3/order --user <USER_WALLET> --symbol BTCUSDT --origClientOrderId <stable-id>`.
   Inspect `/fapi/v3/openOrders`, `/fapi/v3/userTrades` and `/fapi/v3/positionRisk`
   for the same market. A missing reply or reused client ID is no reason to replay.

For exits check `/fapi/v3/positionSide/dual` and the actual position first. In
one-way mode use the opposite side with `--reduceOnly true`. In hedge mode
use the matching `--positionSide LONG` or `SHORT` and the opposite side.
Do not send reduceOnly in hedge mode. Cap the reduction at current exposure.
For protection, preserve trigger, working type, quantity and any limit price.
Use independent consent for each unlinked order. Verify remaining coverage
after any fill, cancellation or close.

## Execution Flow — Set Leverage

```bash
purr aster api --method POST --endpoint /fapi/v3/leverage \
  --user <USER_WALLET> \
  --symbol BTCUSDT --leverage 10
```

## Execution Flow — Cancel Order

```bash
purr aster api --method DELETE --endpoint /fapi/v3/order \
  --user <USER_WALLET> \
  --symbol BTCUSDT --orderId 123456
```

## Execution Flow — Query Positions

```bash
purr aster api --endpoint /fapi/v3/positionRisk \
  --user <USER_WALLET> \
  --symbol BTCUSDT
```

## Execution Flow — Futures↔Spot Transfer

```bash
purr aster api --method POST --endpoint /fapi/v3/asset/wallet/transfer \
  --user <USER_WALLET> \
  --amount 10 --asset USDT --clientTranId <unique-id> --kindType FUTURE_SPOT
```

`kindType`: `FUTURE_SPOT` (futures→spot) or `SPOT_FUTURE` (spot→futures). `clientTranId` must be unique per transfer.

## Order Types

| Type | Required Params |
|------|----------------|
| LIMIT | timeInForce, quantity, price |
| MARKET | quantity |
| STOP | quantity, price, stopPrice |
| STOP_MARKET | stopPrice |
| TAKE_PROFIT | quantity, price, stopPrice |
| TAKE_PROFIT_MARKET | stopPrice |
| TRAILING_STOP_MARKET | callbackRate (0.1-5) |

## Parameter Rules

- All param values MUST be strings (e.g. `"10"` not `10`)
- Symbol: uppercase, no separator (e.g. `"BTCUSDT"`)
- Quantity/Price: string decimals (e.g. `"0.001"`, `"50000.00"`)

## Vendor Skills Reference

Use the vendored futures material only for parameter and response shapes.
The vendored Spot references target testnet. Use the [mainnet Spot commands](references/spot.md)
for an external Spot account and the [managed workflow](references/managed.md)
for the connected account. Do not use vendor signing scripts.

| Skill | Purpose |
|-------|---------|
| `vendor/futures-market-data/` | Public REST endpoints (no auth) — use `aster_api.py` directly |
| `vendor/futures-account/` | Balance, positions, leverage, margin endpoint reference |
| `vendor/futures-trading/` | Order placement, cancellation, query endpoint reference |
| `vendor/futures-errors/` | Error codes, rate limits, retry logic |
| `vendor/futures-auth/` | Signing protocol reference (DO NOT implement — `purr` handles this) |
| `vendor/futures-websocket/` | Futures websocket stream reference |
| `vendor/deposit-fund/` | Aster deposit workflow reference |

Check installed command support first. These references grant no permissions.

## Failure Handling

- `-5050 DEPOSIT_REQUIRED` means the linked account needs a deposit. Never transfer automatically.
- `-1000 No agent found`: The Pieverse managed wallet is not authorized for the `--user` Aster account, or the wrong main wallet address was used
- `-1021 INVALID_TIMESTAMP`: Server time drift — use `python3 aster_api.py server-time` to check
- `-1022 INVALID_SIGNATURE`: Signing, user, or authorization mismatch. Stop and verify the selected account. Do not manually sign; `purr` handles the signing payload. Verify the `--user` main login wallet and that the Pieverse managed wallet from `purr wallet address --chain-type ethereum --chain-id 56` is authorized in Aster Pro API.
- `-2019 MARGIN_NOT_SUFFICIENT`: Not enough margin
- `-4047/-4048 MARGIN_TYPE_ERROR`: Cannot change margin with open positions/orders
