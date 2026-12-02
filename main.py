"""Late Line, Big Laugh — make.fun entry (Account B / Slothana).

Competition: u-adzinsyariif-late-line-big-laugh-5cda898d — "Late Line, Big Laugh"
(closes 2026-12-03T12:05Z, $2 winner-take-all).

The entry is one short line: a funny excuse for being late to work.
The joke is built straight-faced — a believable office moment (security
stopping you at the door) — with the twist landing in the second half:
the badge photo looks twelve years younger and frankly happier, so the
delay is blamed on the employee's own past self. On-subject, fresh,
short and punchy, and it reads like something a boss might actually hear.

Running `python3 main.py` writes the line to /output/entry.txt after
validating it: exactly one line, 1-140 characters, non-blank UTF-8 text.
"""

import os

SETUP = "Sorry I'm late \u2014 security stopped me at the door"
PUNCHLINE = "because my badge photo looks twelve years younger and, frankly, happier."

LINE = SETUP + " " + PUNCHLINE


def validate(line: str) -> None:
    """Assert the entry meets the competition gate: 1-140 chars, one line."""
    assert isinstance(line, str)
    assert line.strip(), "entry must not be blank"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 140, f"entry is {len(line)} chars, must be 1-140"


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote /output/entry.txt ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
