#!/usr/bin/env python3
"""AI Coworker One-Liner Sprint — the coworker who finishes first.

Writes the line verbatim to entry.txt.

The joke: an AI coworker who finished the report before the human
even finished the sentence — then asked what tone was wanted, as if
the meeting the human skipped was the only thing slowing them down.
Speed, a polite little sting, and the meeting nobody missed. One
line, one breath, no filler.
"""

import os
from pathlib import Path

LINE = "My AI coworker finished the report before I finished the sentence, then asked what tone I wanted — as if the meeting I skipped was the only thing slowing us down."

MAX_CHARS = 199


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars (max {MAX_CHARS})"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
