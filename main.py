#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry.

Writes one original office-life joke (a single sentence) to
$MAKEFUN_OUTPUT_DIR/entry.txt, then reads it back and self-checks it
against the gate before exiting.
"""

import os
import sys

JOKE = (
    "My calendar is so full that my manager booked a meeting to discuss "
    "why I have no time, then marked me absent for missing it."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    data = JOKE.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)

    # Read-back self-check: the gate's rules, verified on the file itself,
    # byte by byte (not just on the in-memory string).
    with open(path, "rb") as fh:
        raw = fh.read()
    text = raw.decode("utf-8")  # raises if not valid UTF-8
    assert raw == data, "written bytes differ from the joke"
    assert all(b < 128 for b in raw), "joke must be pure ASCII"
    assert len(raw) == len(text), "byte count must equal char count (ASCII)"
    assert 1 <= len(text) <= 199, "joke must be 1-199 characters"
    assert text.strip(), "joke must not be only whitespace"
    assert text == text.strip(), "no leading or trailing whitespace allowed"
    assert "\n" not in text and "\r" not in text, "joke must be one line"
    assert not text.endswith("\n"), "no trailing newline allowed"
    # Exactly one sentence: one terminal period, at the very end.
    assert text.endswith("."), "joke must end with a period"
    assert text.count(".") == 1, "joke must be exactly one sentence"
    assert text == JOKE, "content mismatch"
    return 0


if __name__ == "__main__":
    sys.exit(main())
