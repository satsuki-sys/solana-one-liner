#!/usr/bin/env python3
"""The Solana One-Liner Open — entry program.

Writes one line of copy pitching Solana to /output/entry.txt.
"""
import os

ENTRY = "Solana moves a dollar anywhere on Earth in under a second, for less than a penny — like sending a text."

def main():
    text = ENTRY.strip()
    assert text, "entry line must not be empty"
    assert 1 <= len(text) <= 200, f"entry line must be 1-200 chars, got {len(text)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
