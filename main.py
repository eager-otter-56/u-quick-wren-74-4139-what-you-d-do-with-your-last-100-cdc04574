#!/usr/bin/env python3
"""What You'd Do With Your Last $100 - one-line entry writer.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
The line keeps the $40 / $25 / $35 split - the LEGO set the kid circled
in June, the pizza so nobody cooks, the cake that says "We're fine" -
and stops there: the cake carries the turn on its own, with no clause
after it explaining what it means.
"""

import os
from pathlib import Path

ENTRY = (
    "I'd buy my kid the $40 LEGO set he's circled since June, "
    "a $25 pizza so nobody cooks tonight, and spend the last $35 "
    "on a cake that says 'We're fine'."
)


def check_gate(text: str) -> None:
    """The kit's sealed gate: UTF-8 text of 1 to 280 characters, one
    line, not only whitespace. Anything outside that is never judged."""
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, gate is 1-280"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"


def main() -> None:
    check_gate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    os.chmod(target, 0o644)
    written = target.read_bytes().decode("utf-8")
    assert written == ENTRY, "read-back differs from the entry line"
    check_gate(written)


if __name__ == "__main__":
    main()
