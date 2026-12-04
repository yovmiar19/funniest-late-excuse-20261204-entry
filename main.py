#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes a single sentence - the funniest possible excuse for arriving
late to a meeting - to /output/entry.txt (1-199 characters, UTF-8).

The line: an ordinary drive is derailed by a wildly improbable detour
(a medieval reenactment), escalating to a joust against a named
stranger, with the twist landing at the very end.
"""

import os
import sys

LINE = (
    "Sorry I'm late \u2014 my satnav rerouted me through a medieval "
    "reenactment and I had to joust a man called Gary before they'd "
    "let me leave."
)


def main() -> int:
    if not (1 <= len(LINE) <= 199):
        print(f"entry is {len(LINE)} chars, must be 1-199", file=sys.stderr)
        return 1
    if LINE.count(".") != 1 or not LINE.endswith("."):
        print("entry must be exactly one sentence", file=sys.stderr)
        return 1
    # A single sentence means no line breaks and no leading/trailing
    # whitespace: the judge reads the file exactly as submitted.
    if "\n" in LINE or "\r" in LINE or LINE != LINE.strip():
        print("entry must be one clean line", file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
