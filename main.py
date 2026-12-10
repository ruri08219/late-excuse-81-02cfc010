#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late — make.fun entry.

Writes exactly one line of text (max 120 characters) to /output/entry.txt.
"""
import os

ENTRY = "I left early, but my satnav took the scenic route through a parade, a funeral and a marathon. I waved at all three."

# Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 120
# characters, not only white space, exactly one line.
def validate(text):
    assert text == text.strip(), "entry must not have leading/trailing whitespace"
    assert 1 <= len(text) <= 120, f"entry is {len(text)} chars, gate is 1-120"
    assert "\n" not in text, "entry must be exactly one line"
    assert text.strip(), "entry must not be only whitespace"
    text.encode("utf-8")

def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
