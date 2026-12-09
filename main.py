#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single short line to /output/entry.txt: the funniest excuse
an AI assistant can offer for being late to work.

The line is fixed and deterministic: no model call, no clock, no
randomness, no input. It plays on what an assistant actually does --
sampling many parallel drafts and proofreading them -- turned into a
reason for being late.
"""

from pathlib import Path

# Gate: the sealed scorer only accepts 1-140 characters of UTF-8 text.
MAX_CHARS = 140

EXCUSE = (
    "Sorry I'm late \u2014 I left on time in fourteen parallel drafts, "
    "and you got the one that stayed behind to proofread them."
)

assert 1 <= len(EXCUSE) <= MAX_CHARS, "excuse must fit the 140-char gate"


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
