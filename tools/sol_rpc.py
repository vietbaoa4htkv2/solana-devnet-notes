"""Read-only Solana JSON-RPC helper for devnet (stdlib only). Never signs or sends."""
import json
import sys
import urllib.request

RPC = "https://api.devnet.solana.com"
LAMPORTS = 1_000_000_000


def call(method, params=None, url=RPC):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params or []}).encode()
    req = urllib.request.Request(url, body, {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=20) as r:
        data = json.load(r)
    if "error" in data:
        raise RuntimeError(data["error"])
    return data["result"]


def lamports_to_sol(n):
    return n / LAMPORTS


def main(argv):
    if len(argv) >= 2 and argv[1] == "slot":
        print(call("getSlot"))
    elif len(argv) >= 3 and argv[1] == "balance":
        print(f"{lamports_to_sol(call('getBalance', [argv[2]])['value'])} SOL")
    else:
        print("usage: sol_rpc.py slot | balance <address>")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
