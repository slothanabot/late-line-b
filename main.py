"""Late Line, Big Laugh -- make.fun one-liner entry (account B: keen-panda-72).

The entry is one line excusing a late arrival at work, written to
entry.txt. The bus was on time; the narrator simply stood and watched
it leave, "out of respect for its schedule". No traffic jam, no broken
alarm, no dog ate anything: the lateness is entirely, politely, the
narrator's own fault, and the twist is that the excuse is courteous
rather than desperate. It reads like something a person could say to a
boss with a straight face, and the joke is all in the line itself.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

ENTRY = "The bus was on time. I just watched it leave out of respect for its schedule."
LIMIT = 140


def check(line: str) -> str:
    """Return the entry line after enforcing the sealed gate."""
    text = line.strip()
    if not text:
        raise ValueError("entry is empty")
    if any(ch in text for ch in "\r\n"):
        raise ValueError("entry must be a single line")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, over the {LIMIT} limit")
    return text


def write_entry(line: str) -> Path:
    """Write the line to entry.txt in the make.fun output directory."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line, encoding="utf-8")
    return target


def main() -> int:
    line = check(ENTRY)
    target = write_entry(line)
    print(f"wrote {target} ({len(line)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
