#!/usr/bin/env python3
"""One-Line Memecoin Pitch: ReplyAll ($RPLY).

Writes a single invented memecoin name + one-sentence straight-faced pitch
to /output/entry.txt (1-160 UTF-8 characters, not whitespace-only).
"""

import os

ENTRY = (
    "ReplyAll ($RPLY): the coin you buy by accident when you meant to mute "
    "the group chat, now up 400% on pure regret."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text.encode("utf-8")) <= 160, "entry must be 1-160 UTF-8 chars"
    assert text.strip(), "entry must not be whitespace-only"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
