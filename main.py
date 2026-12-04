import os

# One line, under the 200-character gate.

HEADLINE = "Last Crypto Exchange Closes After Final Trader Tries to Withdraw $12, Discovers the Vault Was a Discord Server"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(HEADLINE)
