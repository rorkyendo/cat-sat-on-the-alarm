#!/usr/bin/env python3
"""Two hours late, one perfect excuse (max 25 words, 180 chars).

Candidates considered:
1. The alarm filed for divorce and snooze took custody.
2. Phone updated overnight, alarm moved to 'someday', cat sat on
   the evidence.
3. Dreamt the whole workday, woke up expecting a performance review.
Option 2 wins: believable ingredients (overnight update, cat) with
one ridiculous twist, and it confesses oversleeping up front.
"""
import os
import sys

LINE = (
    "Boss, I overslept: my phone updated overnight, moved my alarm to "
    "'someday,' and my cat sat on the evidence."
)
MAX_CHARS = 180
MAX_WORDS = 25


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert len(LINE.split()) <= MAX_WORDS, len(LINE.split())
    assert "\n" not in LINE
    assert LINE == LINE.strip() and "  " not in LINE
    out = sys.argv[1] if len(sys.argv) > 1 else (
        "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    )
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
