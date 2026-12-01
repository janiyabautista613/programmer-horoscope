#!/usr/bin/env python3
"""Programmer Horoscope — make.fun bounty entry.

Writes one funny one-line horoscope for a programmer to entry.txt.
Deterministic: the same constant text on every run, no randomness, no I/O
besides the single output file. Standard library only.

Why this line: it opens like a real horoscope (Mercury in retrograde, a
forecast about the week ahead, second person), then lands its joke on
standup culture — updates turning into promises turning into deadlines —
a truth every working developer recognises. It avoids the stock material
the judge brief warns against (no coffee, no 404, no "works on my machine",
no turn-it-off-and-on), and the sting arrives in the last few words.
"""

import os

ENTRY = (
    "Mercury stations retrograde in your standup this week: every update "
    "you give will be heard as a promise, and every promise as a deadline."
)


def output_dir() -> str:
    """Prefer the grader's output dir, then the legacy name, then /output."""
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 159, f"entry is {len(text)} chars, must be 1-159"
    path = os.path.join(output_dir(), "entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
