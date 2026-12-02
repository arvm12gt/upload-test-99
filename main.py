#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes a single deadpan one-line excuse for being late to work to
/output/entry.txt. The line is fixed and deterministic: the same text on
every run, so the entry the judge sees is exactly the line below.
"""

import os

# The entry: one sentence, 98 characters, single line.
# Beat 1 (setup): stuck behind 47 sheep crossing Elm Street.
# Beat 2 (absurd specific cause): herded by a man in a tuxedo.
# Beat 3 (punch): he refused to hurry.
# Cold premise (no alarm, no traffic, no dog), deadpan, no apology register.
LINE = (
    "I got stuck behind 47 sheep crossing Elm Street, "
    "herded by a man in a tuxedo who refused to hurry."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    text = LINE.strip()
    if not (1 <= len(text) <= 159):
        raise SystemExit(f"entry length {len(text)} outside 1..159")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if text.strip() != text:
        raise SystemExit("entry must not start or end with whitespace")
    # Hard gates: a named place and a specific number must both be present.
    if "Elm Street" not in text or "47" not in text:
        raise SystemExit("entry lost its place or its number")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Round-trip check: what landed on disk must be byte-identical.
    with open(OUTPUT_PATH, "rb") as f:
        if f.read().decode("utf-8") != text:
            raise SystemExit("written entry does not match the line")


if __name__ == "__main__":
    main()
