#!/usr/bin/env python3
"""One-Sentence Excuse for Breaking Production on Friday - make.fun entry.

Writes one line to /output/entry.txt: a single-sentence Slack message
explaining why production went down at 4:59 PM on a Friday, delivered
with complete, shameless confidence. Pure standard library, deterministic:
every run writes the exact same 124-character line.
"""
import os

ENTRY = "I deployed at 4:59 PM on a Friday because the changelog said 'minor fix', and I have never once been lied to by a changelog."


def main() -> None:
    # The sealed gate accepts 1-160 characters of UTF-8 text.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, must be 1-160"
    assert ENTRY.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read-back verification: the file on disk must hold exactly the entry.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match ENTRY after write"
    assert len(written.encode("utf-8")) == len(ENTRY), "byte length changed"


if __name__ == "__main__":
    main()
