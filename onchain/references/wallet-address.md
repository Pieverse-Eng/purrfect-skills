# Wallet Address

Use this section when the user needs their wallet address. Choose EVM for
EVM-compatible chains such as BSC, Monad, Ethereum, Base, Arc Mainnet, Robinhood Chain,
Ink (57073), Injective EVM (1776), Soneium, Arbitrum, OP Mainnet, Unichain, and Polygon.
Choose Solana for Solana.
Choose Sui for Sui; it is a separate wallet whose address is `0x` + 64 hex.

For Ink deposits, reuse the hosted EVM `0x` address. Return the full address
from a successful lookup and specify **Ink (57073)** as the sending network.
The same address on another chain has a separate balance. There is no automatic
bridge. Never substitute a token contract for the deposit address.

Injective EVM (1776) also uses this hosted EVM wallet. Use the full `0x`
address for EVM commands. The `inj1` form encodes the same account.

## Workflow

1. Identify whether the user wants an EVM address or Solana address.
2. Run the matching command.
3. Return the address and, for EVM, mention that it works across EVM chains.

## Syntax

```bash
purr wallet address [--chain-type <ethereum|solana|sui>] [--chain-id <chain_id>]
```

## Parameters

| Parameter | Required? | Description |
| --- | --- | --- |
| `--chain-type <ethereum|solana|sui>` | Optional, recommended | Selects the wallet family. Use `ethereum` for the EVM address, `solana` for the Solana address, and `sui` for the Sui address. |
| `--chain-id <chain_id>` | Optional | Passes a numeric EVM chain ID to the wallet API when needed. For normal address checks, prefer `--chain-type`. |

## Commands

```bash
purr wallet address --chain-type ethereum # EVM wallet address
purr wallet address --chain-type ethereum --chain-id 57073  # Ink
purr wallet address --chain-type ethereum --chain-id 1776   # Injective EVM
purr wallet address --chain-type solana   # Solana wallet address
purr wallet address --chain-type sui      # Sui wallet address (0x + 64 hex)
```

## Response Shape

Success prints one JSON object to stdout:

```json
{
  "address": "0x... or base58...",
  "chainId": 56,
  "chainType": "ethereum",
  "createdNow": false
}
```

## Response Errors

| Error Message | Meaning |
| --- | --- |
| `Unsupported chain type. Supported: ...` | The requested `--chain-type` is not supported. |
| `Unsupported chain. Supported: ...` | The requested EVM `--chain-id` is not supported. |
| `User not found`, `Wallet provider state invalid`, `Wallet service error`, or `Internal server error` | Auth, instance, provider, or wallet service failure. |
