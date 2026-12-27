---
name: onchain
description: Address/balance lookup,.pie,transfers,Telegram,chain reads,swaps on Robinhood/Arc/Soneium/Sui
---

# Onchain

## Overview

This Skill covers wallet addresses, balances, Pie identity lookup, direct
transfers, read-only chain checks, and Robinhood Chain, Arc, or Soneium swaps for stock/ETF
tokens, memecoins, and other ERC-20 tokens. Sui (mainnet) address, balances,
transfers, and Cetus swaps are covered in the same references.

This Skill is not for OWS wallet issues or workflows.

Pick the relevant command group from the table, then read that reference before
running commands or explaining the workflow.

Select the chain explicitly using the flags documented in the relevant command
reference. Common chain IDs:

| Chain | Chain ID | Native Token |
| --- | ---: | --- |
| BNB Smart Chain | 56 | BNB |
| Monad | 143 | MON |
| Monad Testnet | 10143 | MON |
| Ethereum | 1 | ETH |
| Base | 8453 | ETH |
| Arc Mainnet | 5042 | USDC (native, 18 decimals) |
| Robinhood Chain | 4663 | ETH |
| Ink | 57073 | ETH |
| Soneium | 1868 | ETH |
| Arbitrum One | 42161 | ETH |
| Polygon | 137 | MATIC |
| OP Mainnet (Optimism) | 10 | ETH |
| Unichain | 130 | ETH |
| X Layer | 196 | OKB |
| Solana | use `--chain-type solana` | SOL |
| Sui (mainnet) | use `--chain-type sui` | SUI |

### Common Token Addresses (BSC)

| Token | Address |
| --- | --- |
| USDT | `0x55d398326f99059fF775485246999027B3197955` |
| USDC | `0x8AC76a51cc950d9822D68b83fE1Ad97B32Cd580d` |
| WBNB | `0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c` |
| CAKE | `0x0E09FaBB73Bd3Ade0a17ECC321fD13a19e81cE82` |

### Common Token Addresses (Monad, chain ID 143)

| Token | Address | Decimals |
| --- | --- | ---: |
| MON | native | 18 |
| USDC | `0x754704Bc059F8C67012fEd69BC8A327a5aafb603` | 6 |

### Common Token Addresses (X Layer, chain ID 196)

| Token | Symbol on-chain | Address | Decimals | Explorer |
| --- | --- | --- | ---: | --- |
| USDT0 | `USD₮0` | `0x779ded0c9e1022225f8e0630b35a9b54be713736` | 6 | [OKLink](https://www.oklink.com/x-layer/token/0x779ded0c9e1022225f8e0630b35a9b54be713736) |
| USDC | `USDC` | `0x74b7f16337b8972027f6196a17a631ac6de26d22` | 6 | [OKLink](https://www.oklink.com/x-layer/token/0x74b7f16337b8972027f6196a17a631ac6de26d22) |
| USDG | `USDG` | `0x4ae46a509f6b1d9056937ba4500cb143933d2dc8` | 6 | [OKLink](https://www.oklink.com/x-layer/token/0x4ae46a509f6b1d9056937ba4500cb143933d2dc8) |

### Common Token Addresses (Robinhood Chain, chain ID 4663)

| Token | Symbol on-chain | Address | Decimals | Explorer |
| --- | --- | --- | ---: | --- |
| WETH | `WETH` | `0x0Bd7D308f8E1639FAb988df18A8011f41EAcAD73` | 18 | [Blockscout](https://robinhoodchain.blockscout.com/token/0x0Bd7D308f8E1639FAb988df18A8011f41EAcAD73) |
| USDG | `USDG` | `0x5fc5360D0400a0Fd4f2af552ADD042D716F1d168` | 6 | [Blockscout](https://robinhoodchain.blockscout.com/token/0x5fc5360D0400a0Fd4f2af552ADD042D716F1d168) |

### Common Token Addresses (Arc Mainnet, chain ID 5042)

| Token | Address | Decimals |
| --- | --- | ---: |
| USDC (native / gas) | native | 18 |
| USDC (ERC-20 interface) | `0x3600000000000000000000000000000000000000` | 6 |

Both rows represent the same balance, which also pays gas; do not add them
together.

### Ink (chain ID 57073)

For an Ink deposit, use the hosted EVM `0x` address returned by
`purr wallet address --chain-type ethereum --chain-id 57073`.
Tell the sender to select Ink. The address is shared across EVM networks,
but balances are separate and deposits do not bridge automatically.
Check native ETH with `purr wallet balance --chain-type ethereum --chain-id 57073`.
Omit `--token` for ETH. The wallet needs its own native ETH on Ink for gas,
including stablecoin transfers. Gas is not sponsored.

| Asset | Ink contract | Decimals |
| --- | --- | ---: |
| ETH (gas) | native | 18 |
| WETH | `0x4200000000000000000000000000000000000006` | 18 |
| USDT0 | `0x0200c29006150606b650577bbe7b6248f58470c1` | 6 |
| USDC | `0x2d270e6886d130d724215a266106e6832161eaed` | 6 |
| USDC.e (bridged) | `0xf1815bd50389c46847f0bda824ec8da914045d14` | 6 |

Use the numeric chain ID and full token contracts with older CLI versions.
Confirm whether the user means USDC or USDC.e if unclear. WETH is a separate
token and cannot pay gas. A balance lookup does not authorize a withdrawal.
Check transactions on the [Ink explorer](https://explorer.inkonchain.com).

### Common Token Addresses (Soneium, chain ID 1868)

| Token | Address | Decimals |
| --- | --- | ---: |
| ETH (native / gas) | native | 18 |
| WETH | `0x4200000000000000000000000000000000000006` | 18 |
| USDC.e (bridged USDC) | `0xbA9986D2381edf1DA03B0B9c1f8b00dc4AacC369` | 6 |

Use `USDC.e` for this bridged token; do not assume `USDC` on another chain has
the same contract address.

### Common Coins (Sui mainnet)

| Coin | Identifier | Decimals |
| --- | --- | ---: |
| SUI (native / gas) | `SUI` | 9 |
| USDC (Circle, native) | `USDC` = `0xdba34672e30cb065b1f93e3ab55318768fd6fef66c15942c9f7cb846e2f900e7::usdc::USDC` | 6 |
| Other coins | Full coin type `0x<package>::<module>::<NAME>` (case-sensitive names) | Chain metadata |

The Sui wallet is separate from the EVM and Solana wallets; its address is `0x`
followed by 64 hex characters.

## Command Groups

| Group | What It Does | Reference |
| --- | --- | --- |
| Wallet Address | Returns the user's EVM or Solana wallet address. | [wallet-address.md](references/wallet-address.md) |
| Balances | Checks native token, ERC-20, or SPL token balances. | [balances.md](references/balances.md) |
| Pie Identity / PNS Lookups | Resolves `.pie` handles, paired Telegram accounts, account lists, and profiles. | [pie-identity.md](references/pie-identity.md) |
| Direct `.pie` Transfers | Sends funds to a `.pie` handle or paired Telegram account. | [pie-transfers.md](references/pie-transfers.md) |
| Raw Address Transfers | Sends funds directly to a raw EVM, Solana, or Sui wallet address, including Sui retry and approval rules. | [raw-address-transfers.md](references/raw-address-transfers.md) |
| Onchain Swaps | Quotes and executes Robinhood/Arc/Soneium swaps using tickers or contract addresses, and Sui swaps through Cetus. | [onchain-swaps.md](references/onchain-swaps.md) |
| Robinhood Stock/ETF Tokens | Looks up canonical Robinhood Chain stock token and tokenized ETF contract addresses. | [robinhood-stock-etf-tokens.md](references/robinhood-stock-etf-tokens.md) |
| Read-Only Chain Checks | Looks up transactions, receipts, logs, senders, token state, or balances through RPC/explorer workflows. | [read-only-chain-checks.md](references/read-only-chain-checks.md) |
