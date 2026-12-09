#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins.

Writes a single sharp one-to-two-sentence ETH call for the next trading
day to /output/entry.txt. The call commits to one direction, names one
specific checkable catalyst, and gives one exact invalidation price.
No network access: the call is fixed in this file.
"""

import os

CALL = (
    "ETH falls tomorrow as Bitcoin breaks below $47,000 and panic selling "
    "sweeps crypto lower, with ETH sliding toward $1,380. "
    "Invalidated if ETH trades above $1,470."
)


def main() -> None:
    text = CALL.strip()
    assert 1 <= len(text) <= 240, f"call must be 1-240 chars, got {len(text)}"
    assert "\n" not in text, "call must be a single block of text"
    assert text.endswith("."), "call must end with a full stop"
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
