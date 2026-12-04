#!/usr/bin/env python3
"""Write the chosen late-for-work excuse to /output/entry.txt.

One line, 88 characters, inside the 1-120 gate. Deterministic: the same
text on every run, no network, no randomness, no clock.
"""
import os

LINE = "My keycard demoted me to visitor, so security made me sign in as a guest at my own desk."

def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 120 characters.
    assert 1 <= len(LINE) <= 120, "line outside the 1-120 character gate"
    assert LINE.strip(), "line must not be only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
