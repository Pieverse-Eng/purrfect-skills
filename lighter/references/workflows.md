# Typical workflows

End-to-end recipes. Follow the Confirmation Contract in `SKILL.md` for every
account-changing step. Prepare silently; surface decisions, confirmations,
results, and blocking errors only.

## Shared gates

This turn's venue readiness already reports the integration (`enable`),
account (`open_account`), funding (`deposit`) and fee (`approve_fee`) steps.
When they are complete, skip the gate commands below in every workflow. Run
them only for a step that is not complete (or when this turn has no readiness
block), or to verify a change you just made:

```bash
purr lighter status
# if disabled: explain → confirm → enable
purr lighter account
```

If `account.status` is not `ready`, follow first-open or wait paths before
promising a trade. When the fee step is not complete, run
`purr lighter partner-fee-status` and complete 0.05% transaction fee consent
when required.

A market returned by the platform tools already carries its market id,
decimals and limits; skip `purr lighter market` in the recipes below for it.

## A. First open and fund

1. Integration + readiness:

```bash
purr lighter status
purr lighter account
purr lighter deposit-networks
purr wallet balance --chain-type ethereum --chain-id <source> --token USDC
purr wallet balance --chain-type ethereum --chain-id <source>   # native gas on source chain
```

2. If `account_opening_required`, confirm initial amount and chain (enough USDC
   **and** gas) → open:

```bash
purr lighter open-account --amount 25 --source-chain-id 8453
```

3. Poll until ready. **Do not** start a second open/deposit while opening.
   Re-run the same `open-account` **only** if the response has
   `nextAction: "resume_account_opening"`. On policy deferred, observe
   `deposits` only — never re-run to unstick.

```bash
purr lighter account
purr lighter deposits --limit 5
```

4. Summarize L1 address, account status, remaining source-chain USDC and gas.
   Follow [Result Reporting](../SKILL.md#result-reporting).

## B. Add funds after open

1. Confirm account is `ready`.
2. Check `deposit-networks` minimum, source-chain **USDC**, and **native gas**.
3. Confirm amount + chain → deposit:

```bash
purr lighter deposit --amount 50 --source-chain-id 42161
```

4. Track `deposit-status` / `deposits` until credited; then `balances`. Do not
   re-run deposit on policy deferred or unknown — observe the same request.
   Follow [Result Reporting](../SKILL.md#result-reporting).

## C. Crypto perp open (example: long SOL)

1. Gates from readiness; run `status`, `account` or `partner-fee-status` only
   for a step that is not complete.
2. Book and account (skip `market` for a tool-returned market):

```bash
purr lighter market --market SOL --market-type perp
purr lighter order-book-depth --market SOL --market-type perp --limit 100
purr lighter positions
purr lighter balances
```

3. If leverage must change, include it in the trade confirmation (or confirm
   separately), then:

```bash
purr lighter update-leverage --market SOL --market-type perp --leverage 5 --margin-mode cross
```

4. Confirm side, size, price (worst acceptable for market), TIF → order:

```bash
purr lighter order --market SOL --market-type perp --side buy --type market \
  --size 1 --price <worst-acceptable>
```

5. Verify:

```bash
purr lighter active-orders
purr lighter positions
purr lighter trades --market SOL --market-type perp --limit 5
```

Report results and links following [Result Reporting](../SKILL.md#result-reporting).

## D. Spot buy (example: LIT)

1. Gates + fee status.
2. Resolve **spot** explicitly (LIT also has a perp):

```bash
purr lighter market --market LIT --market-type spot
purr lighter order-book-depth --market LIT --market-type spot --limit 100
purr lighter balances
```

3. Confirm → order with `--market-type spot`.
4. Verify balances and trades.

## E. Close / reduce position

1. Read `positions` and `active-orders`. Require a ready account, exact perp
   market ID, current nonzero signed position, and outstanding protection.
   Spot balances are separate. Show the requested reduction and remainder.
2. Confirm the opposite side and reduce-only order. Cap size at current
   exposure and refresh on any change. Buy to reduce a short. Sell to reduce
   a long, as in this example.

```bash
purr lighter order --market SOL --market-type perp --side sell --type market \
  --size <confirmed-reduction> --price <worst-acceptable> --time-in-force ioc --reduce-only true
```

3. Check order status, fills and the remaining position
   before reporting a partial or full close. Recheck all protective triggers
   against the remaining size. Ask separately before modifying or cancelling
   any leftover order. Follow
   [Result Reporting](../SKILL.md#result-reporting).

## F. Cancel working orders

```bash
purr lighter active-orders
# confirm each cancel or cancel-all
purr lighter cancel --market SOL --market-type perp --order-index <id>
# or
purr lighter cancel-all
```

## G. Secure withdraw to Ethereum

1. `withdrawal-delay`, `balances`, destination is the TEE Ethereum address.
2. Preview:

```bash
purr lighter withdraw --amount 10
```

3. Confirm amount ≥ 1 USDC and delay expectations → execute:

```bash
purr lighter withdraw --amount 10 --yes
```

4. Track `request-status`; do not claim arrival from submit alone.

## H. Fast withdraw to Arbitrum

1. Preview fee and net:

```bash
purr lighter fast-withdraw --amount 10
```

2. Confirm amount (must leave ≥ 4 USDC after fee) and that destination is
   Arbitrum. Re-quote risk: execute re-fetches fee.

```bash
purr lighter fast-withdraw --amount 10 --yes
```

3. Reconcile via `requests` / balances.

## I. Market ambiguity

If resolve fails with `LIGHTER_MARKET_AMBIGUOUS`:

1. List candidates (symbol, type, market id).
2. Ask which market the user means.
3. Continue with that type/id; do not guess.

## J. Unknown write outcome

After timeout or `LIGHTER_SUBMIT_UNKNOWN`:

```bash
purr lighter requests --limit 10
purr lighter request-status --request-id <id>
purr lighter active-orders
purr lighter positions
purr lighter deposits --limit 5
```

Report what is known. Only re-issue a write after the user confirms a new
action and reconciliation shows the prior one did not apply.
