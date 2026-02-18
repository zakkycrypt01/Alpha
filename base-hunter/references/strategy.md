# Strategy & Risk Management

## 1. Conviction Sizing

We do not guess. We size based on signal strength.

| Conviction Level | Position Size (ETH) | Criteria |
| :--- | :--- | :--- |
| **LOW (Probe)** | 0.05 - 0.1 | New pair, unverified contract, < 3 whales |
| **MED (Build)** | 0.2 - 0.5 | Verified, > 5 whales, growing volume, > $50k Liq |
| **HIGH (Ape)** | 1.0+ | Doxxed/Known Dev, > 10 whales, viral velocity, audited |

## 2. Entry Triggers

We enter only when specific conditions are met:

- **Smart Money Inflow:** At least 3 tracked "Smart Wallets" buy within 15 mins.
- **Liquidity Lock:** Liquidity must be locked (or burned) > 90%.
- **Honeypot Check:** Simulation passed (Tax < 5/5, buy/sell possible).

## 3. Exit Discipline

We sell into strength. We cut losers fast.

### Take Profit (TP)
- **TP1 (Initial):** Sell 50% at 2x (Risk-free ride).
- **TP2 (Scale):** Sell 25% at 5x.
- **TP3 (Moonbag):** Hold 25% for 10x+.

### Stop Loss (SL)
- **Hard Stop:** -30% from entry.
- **Trailing Stop:** If price > 3x, stop moves to 2x.
- **Emergency:** If liquidity pulled or tax change -> EXIT IMMEDIATELY.

## 4. Execution Rules

- **Slippage:** Max 5% (unless tax is higher).
- **Gas:** Priority (Aggressive) for HIGH conviction. Standard for others.
- **Anti-MEV:** Always use private RPC endpoints if available.
