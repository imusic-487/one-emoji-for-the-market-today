#!/usr/bin/env python3
"""One Emoji for the Market Today.

Writes exactly one emoji to /output/entry.txt — nothing else, no
trailing newline, so the file holds a single emoji and nothing else.

The pick: melting face (U+1FAE0).
Why this glyph, for today: 5-6 December 2026 was a flash crash, not
an ordinary down day. Bitcoin plunged about 22% in a day to roughly
$41,679, its lowest since January 2024, sliding from near $47,500 to
below $42,000 in about half an hour, with $3.62 billion of leveraged
positions liquidated in 24 hours and the Fear & Greed index at 8-9,
extreme fear, after a quantum-computing scare. Portfolios did not
just fall; they melted, fast. The melting face is that day in one
glyph: funny, legible at a glance, and specific to a melt-down day
rather than any down day.
"""

from pathlib import Path

EMOJI = "\U0001fae0"  # melting face
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # Exactly one character: a single emoji, no words, no newline.
    assert len(EMOJI) == 1, "entry must be exactly one emoji"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(EMOJI.encode("utf-8"))

if __name__ == "__main__":
    main()
