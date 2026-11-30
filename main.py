#!/usr/bin/env python3
"""The Solana One-Liner Open — entry program.

Writes one line of copy pitching Solana to /output/entry.txt.
"""
import os

ENTRY = "Solana sends money like a text message: a dollar anywhere in the world in under a second, for less than a penny."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
