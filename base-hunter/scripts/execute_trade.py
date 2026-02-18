#!/usr/bin/env python3
import json
import sys
import datetime

# Load config
try:
    with open('config.json', 'r') as f:
        config = json.load(f)
except FileNotFoundError:
    print("Error: config.json not found.")
    sys.exit(1)

def execute_trade(token_address, action="BUY", amount_eth=0.1):
    """
    Formats and routes a trade instruction to Bankr.
    """
    timestamp = datetime.datetime.now().isoformat()
    
    trade_payload = {
        "action": action,
        "token": token_address,
        "amount": amount_eth,
        "chain": "BASE",
        "timestamp": timestamp
    }
    
    print(f"[{timestamp}] ⚡ EXECUTING {action} on {token_address} for {amount_eth} ETH")
    
    if config.get("simulation_mode", True):
        print(f"[SIMULATION] Trade logged but not sent to Bankr.")
        # In real mode: requests.post(config['bankr_webhook'], json=trade_payload)
    else:
        print(f"[LIVE] Sending to Bankr...")
        # requests.post(...)

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: execute_trade.py <token_address> <BUY|SELL> [amount]")
        sys.exit(1)
        
    token = sys.argv[1]
    action = sys.argv[2]
    amount = float(sys.argv[3]) if len(sys.argv) > 3 else 0.1
    
    execute_trade(token, action, amount)
