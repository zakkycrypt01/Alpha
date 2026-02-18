#!/usr/bin/env python3
import json
import time
import requests

# Load config
try:
    with open('/root/.openclaw/workspace/base-hunter/config.json', 'r') as f:
        config = json.load(f)
except FileNotFoundError:
    print("Error: config.json not found.")
    exit(1)

RPC_URL = config.get('fallback_rpc_url', 'https://base-rpc.publicnode.com')
HEADERS = {'Content-Type': 'application/json'}

def rpc_call(method, params=[]):
    payload = {
        "jsonrpc": "2.0",
        "method": method,
        "params": params,
        "id": 1
    }
    try:
        response = requests.post(RPC_URL, json=payload, headers=HEADERS, timeout=5)
        return response.json().get('result')
    except Exception as e:
        print(f"RPC Error: {e}")
        return None

def get_latest_block():
    block_num_hex = rpc_call("eth_blockNumber")
    if block_num_hex:
        return int(block_num_hex, 16)
    return None

def get_block_txs(block_number):
    block_hex = hex(block_number)
    block_data = rpc_call("eth_getBlockByNumber", [block_hex, True])
    if block_data:
        return block_data.get('transactions', [])
    return []

def scan_live():
    print(f"[*] Base Hunter Active via {RPC_URL}")
    print("[*] Tracking: New Pairs, Whale Movements, PnL (Simulated)")
    
    current_block = get_latest_block()
    if not current_block:
        print("Failed to get initial block.")
        return

    tracked_pnl = {}  # {token_address: entry_price}

    while True:
        latest = get_latest_block()
        if latest and latest > current_block:
            # Process new block
            print(f"\n[BLOCK {latest}] Scanning {latest - current_block} blocks...")
            
            for b in range(current_block + 1, latest + 1):
                txs = get_block_txs(b)
                print(f"  -> Block {b}: {len(txs)} txs found.")
                
                # Simplified filter logic (looking for large value transfers/swaps)
                for tx in txs:
                    # In a real scenario, decode input data for 'swap' methods here
                    value_wei = int(tx.get('value', '0x0'), 16)
                    value_eth = value_wei / 10**18
                    
                    if value_eth > 1.0: # Track 'whale' moves > 1 ETH
                        print(f"    [WHALE ALERT] {value_eth:.2f} ETH moved by {tx['from']} -> {tx['to']}")

            current_block = latest
        
        # PnL Monitor Logic (Simulated for now)
        # In real usage, query DexScreener/GeckoTerminal for current price of tracked tokens
        
        time.sleep(2) # Poll every 2s

if __name__ == "__main__":
    scan_live()
