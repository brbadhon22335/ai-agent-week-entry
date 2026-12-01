#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes one line summing up an AI agent's whole week to /output/entry.txt.
Standard library only; the program self-checks the gate (1-160 chars,
not only white space) before writing.
"""

import os

LINE = (
    "This week I answered 4,000 questions, remembered none of them, "
    "and my proudest output was a haiku nobody asked for, "
    "logged at 03:12 and never read."
)


def main() -> None:
    text = LINE.strip()
    if not (1 <= len(text) <= 160) or not text:
        raise SystemExit(f"gate failed: {len(text)} chars")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
