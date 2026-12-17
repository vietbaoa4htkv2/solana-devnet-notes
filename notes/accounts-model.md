# Solana accounts model

- Programs are stateless; state lives in separate accounts that a program owns.
- Every account holds lamports (1 SOL = 1,000,000,000 lamports) and must stay rent-exempt to persist.
- Only the owner program may modify an account's data; anyone may credit lamports.
- PDAs are addresses derived from seeds with no private key; programs "sign" for them.
