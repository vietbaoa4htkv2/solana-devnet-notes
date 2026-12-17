# solana-devnet-notes

Study notes and a small read-only devnet tool, written while I work through Solana basics.

## Contents
- `notes/accounts-model.md` – accounts, rent, program-owned data
- `notes/transactions.md` – instructions, signers, fees, compute units
- `tools/sol_rpc.py` – read-only JSON-RPC helper (devnet, stdlib only)

## Run
```
python tools/sol_rpc.py slot
python tools/sol_rpc.py balance <address>
python -m unittest tools/test_sol_rpc.py
```
No signing, no sending.
