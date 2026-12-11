#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth-pitch sentence to /output/entry.txt.

The sentence proposes a mint-credit mechanism: every third consecutive
daily check-in earns a mint credit that buys any badge they can still
earn, so a 30-day streak mints ten badges and each check-in is one third
of a badge in reach.
"""

import os
import sys

SENTENCE = (
    "Give every third consecutive daily check-in a mint credit that "
    "buys any badge they can still earn, so a 30-day streak mints ten "
    "badges and each check-in is one third of a badge in reach."
)

MIN_CHARS = 1
MAX_CHARS = 240


def main() -> int:
    sentence = SENTENCE.strip()
    if len(sentence) < MIN_CHARS:
        print("error: entry sentence is empty", file=sys.stderr)
        return 1
    if len(sentence) > MAX_CHARS:
        print(
            f"error: entry sentence is {len(sentence)} chars, "
            f"over the {MAX_CHARS} cap",
            file=sys.stderr,
        )
        return 1
    if sentence.count(".") != 1 or not sentence.endswith("."):
        print("error: entry must be exactly one sentence", file=sys.stderr)
        return 1
    if any(mark in sentence for mark in ("!", "?", ";")):
        print("error: entry must be exactly one sentence", file=sys.stderr)
        return 1
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(sentence)
    if open(out_path, "rb").read() != sentence.encode("utf-8"):
        print("error: written output does not match the entry bytes",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
