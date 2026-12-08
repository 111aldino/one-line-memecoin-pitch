#!/usr/bin/env python3
"""One-Line Memecoin Pitch: ReplyAll ($RPLY).

Writes a single invented memecoin name + one-sentence straight-faced pitch
to /output/entry.txt (1-160 UTF-8 characters, not whitespace-only).
"""

import os

MIN_LEN = 1
MAX_LEN = 160

ENTRY = (
    "ReplyAll ($RPLY): the coin you buy by accident when you meant to mute "
    "the group chat, now up 400% on pure regret."
)


def validate(text: str) -> str:
    """Return the entry text after enforcing the competition's gates.

    The pitch must be a single line of 1-160 UTF-8 characters; any embedded
    newline would break the one-line format, so it is rejected here.
    """
    cleaned = text.strip()
    size = len(cleaned.encode("utf-8"))
    assert MIN_LEN <= size <= MAX_LEN, "entry must be 1-160 UTF-8 chars"
    assert cleaned, "entry must not be whitespace-only"
    assert "\n" not in cleaned and "\r" not in cleaned, "entry must be one line"
    return cleaned


def main() -> None:
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
