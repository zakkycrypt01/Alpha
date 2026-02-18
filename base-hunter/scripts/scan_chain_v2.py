#!/usr/bin/env python3
import json
import time
import urllib.request
import urllib.error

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
    data = json.dumps(payload).encode('utf-8')
    req = urllib.request.Request(RPC_URL, data=data, headers=HEADERS)
    
    try:
        with urllib.request.urlopen(req, timeout=5) as response:
            return json.loads(response.read().decode('utf-8')).get('result')
    except Exception as e:
        print(f"RPC Error ({method}): {e}")
        return None

def get_latest_block_number():
    block_hex = rpc_call("eth_blockNumber")
    if block_hex:
        return int(block_hex, 16)
    return None

def get_block_by_number(block_num):
    block_hex = hex(block_num)
    return rpc_call("eth_getBlockByNumber", [block_hex, True])

def scan_live():
    print(f"[*] Base Hunter v2 Active")
    print(f"[*] Connection: {RPC_URL}")
    print("[*] Monitoring for Whale Txs (> 1 ETH) & New Contracts...")
    
    current_block = get_latest_block_number()
    if not current_block:
        print("Failed to contact RPC. Check internet/URL.")
        return

    print(f"[*] Starting at Block: {current_block}")

    while True:
        try:
            latest = get_latest_block_number()
            if latest and latest > current_block:
                # Process strictly new blocks
                for b_num in range(current_block + 1, latest + 1):
                    block_data = get_block_by_number(b_num)
                    if not block_data:
                        continue
                        
                    txs = block_data.get('transactions', [])
                    timestamp = int(block_data.get('timestamp', '0'), 16)
                    
                    print(f"\n[BLOCK {b_num}] {len(txs)} txs | Time: {timestamp}")
                    
                    # Scan Txs
                    whale_count = 0
                    for tx in txs:
                        value_hex = tx.get('value', '0x0')
                        value_wei = int(value_hex, 16)
                        value_eth = value_wei / 10**18
                        
                        # Filter: Large Value Transfer (> 1 ETH)
                        if value_eth >= 1.0:
                            whale_count += 1
                            print(f"  🐋 WHALE: {value_eth:.2f} ETH | From: {tx.get('from')[:8]}... -> To: {tx.get('to')[:8]}...")
                            
                        # Filter: Contract Creation (to is None)
                        if tx.get('to') is None:
                             print(f"  🆕 CONTRACT DEPLOYED: Tx {tx.get('hash')[:10]}... | By: {tx.get('from')[:8]}...")

                current_block = latest
            
            time.sleep(2) # Poll interval
            
        except KeyboardInterrupt:
            print("\nStopping scanner.")
            break
        except Exception as e:
            print(f"Loop Error: {e}")
            time.sleep(2)

if __name__ == "__main__":
    scan_live()
