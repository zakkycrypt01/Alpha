#!/usr/bin/env python3
import json
import sys
import time
import requests

# Load config
try:
    with open('config.json', 'r') as f:
        config = json.load(f)
except FileNotFoundError:
    print("Error: config.json not found. Copy config.json.template and fill it in.")
    sys.exit(1)

def scan_whales():
    """
    Scans tracked whale addresses for recent txs on Base.
    """
    print(f"[*] Scanning Base chain via {config.get('rpc_url', 'default RPC')}...")
    
    # Placeholder: In real usage, use web3.py or Basescan API here
    # 1. Load whales from references/whales.md
    # 2. Query last 10 txs for each
    # 3. Filter for 'Swap' or 'Transfer' of new tokens
    
    print("[*] Scan complete. No immediate whale movements detected (Simulation).")
    return []

if __name__ == "__main__":
    scan_whales()
