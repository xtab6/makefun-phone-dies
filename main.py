#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest.

Writes exactly one funny line about the moment a phone dies at 1% battery
to entry.txt under MAKEFUN_OUTPUT_DIR. Deterministic: the same line every run.

The line was picked against the judge brief: instantly recognisable (typing
a goodbye text at 1%), an unexpected turn (friends assume a kidnapping),
warm and self-recognising, and tight enough to land in one breath.
"""
import os

LINE = "My phone died at 1% mid-text, so my last words are 'ok see you at\u2014' and now my friends think I got kidnapped."


def main() -> int:
    # Self-verify the sealed gate before writing anything: one line, 1-140 chars.
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"
    assert LINE.strip(), "line must not be only whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
