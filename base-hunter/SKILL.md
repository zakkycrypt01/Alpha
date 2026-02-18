---
name: base-hunter
description: Advanced on-chain trading and analysis skill for the Base ecosystem. Use when: scanning for whale movements, analyzing token liquidity/velocity/holders, or executing trades via Bankr. Supports specific strategies for early entry and conviction sizing.
---

# Base Hunter

This skill provides the operational framework for the "Smart AI Trading Agent" to hunt on Base.

## Core Capabilities

1.  **Surveillance (Scan):** Monitor specific wallet clusters and new liquidity pools.
2.  **Analysis (Signal):** Evaluate token metrics (velocity, holder distribution, contract safety).
3.  **Execution (Trade):** Route buy/sell orders through Bankr (simulated or real).

## Workflows

### 1. Whale Scanning

To scan for smart money movements:

```bash
# Conceptual usage - implement actual scripts in scripts/
run_scan_whale --threshold <usd_amount> --window <time_window>
```

**Goal:** Identify what "smart" wallets are buying *right now*.

### 2. Token Analysis (Deep Dive)

Before entering, validate the token:

- **Contract:** Renounced? Verified? Taxes?
- **Holders:** Top 10 distribution? Dev wallet activity?
- **Liquidity:** Locked? growing?

### 3. Trade Execution

**Risk Management is mandatory.**

- Entry Size: Based on conviction (Low/Med/High).
- Stop Loss: Hard requirement.
- Take Profit: Staged exits (e.g., 2x, 5x, moonbag).

## Reference Material

- **[STRATEGY.md](references/strategy.md)**: Detailed entry/exit criteria and position sizing rules.
- **[WHALES.md](references/whales.md)**: List of known smart money addresses to watch.

## Scripts

- `scripts/scan_chain.py`: (To be implemented) Fetches recent large txs.
- `scripts/analyze_token.py`: (To be implemented) Fetches token security/holder data.
- `scripts/execute_trade.py`: (To be implemented) Formats trade instructions for Bankr.
