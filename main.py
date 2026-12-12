#!/usr/bin/env python3
"""Your Wallet the Day After Payday: One Honest Line — entry generator.

Writes one honest line in the wallet's own voice to /output/entry.txt.
Python 3, standard library only, no network, deterministic: the same
bytes on every run.
"""

import os

ENTRY = "Payday hit at midnight; by 12:04 the electric bill, the phone plan, and the gym my owner never visits had emptied me while he slept — I never got to feel rich, I just held the door for the robbers."

# Written with no trailing newline: the file holds exactly the 197-character
# (199-byte) line the gate counts, nothing else.


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
