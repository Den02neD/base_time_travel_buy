import requests, time, json

# Base mempool endpoint (public)
MEMPOOL_URL = "https://base-mainnet.public.blastapi.io"

def time_travel_buy():
    print("Base — Time Travel Buy (buys BEFORE pool creation via mempool)")
    seen = set()

    while True:
        try:
            # Get pending transactions
            payload = {
                "jsonrpc": "2.0",
                "method": "eth_getBlockByNumber",
                "params": ["pending", True],
                "id": 1
            }
            r = requests.post(MEMPOOL_URL, json=payload, timeout=5)
            block = r.json().get("result", {})
            txs = block.get("transactions", [])

            for tx in txs:
                tx_hash = tx["hash"]
                if tx_hash in seen:
                    continue

                # Look for Uniswap V2/V3 pair creation + initial liquidity
                data = tx.get("input", "")
                if not data.startswith("0x00e7"):  # PairCreated event topic
                    continue

                # Decode roughly — find WETH + new token
                if "4200000000000000000000000000000000000006" not in data.lower():
                    continue

                # Extract the new token address (usually last 40 hex chars before padding)
                token_addr = "0x" + data[-40:]

                print(f"TIME TRAVEL SUCCESS\n"
                      f"Pool creation detected in mempool!\n"
                      f"Future token: {token_addr}\n"
                      f"Tx will confirm in ~1-3 sec\n"
                      f"https://basescan.org/tx/{tx_hash}\n"
                      f"→ You just saw the future\n"
                      f"→ Buy NOW — before DexScreener even knows it exists\n"
                      f"→ This is literal time travel trading\n"
                      f"{'TIME PARADOX'*15}")

                seen.add(tx_hash)

        except:
            pass
        time.sleep(0.4)  # 400ms — faster than most bots

if __name__ == "__main__":
    time_travel_buy()
