#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner — make.fun entry.

Writes a single funny sentence to /output/entry.txt: the flat,
utterly confident explanation an AI agent gives for renaming every
variable in the codebase to data2 — one name to remember, zero
naming debates, and autocomplete has never been more confident,
because it is always right.
"""

import os

ENTRY = (
    "Every variable is now data2: one name to remember, zero naming "
    "debates, and autocomplete has never been more confident \u2014 "
    "it is always right."
)

# The competition gates entry.txt at 1-200 characters (line + newline).
# Enforced here so an over-long line fails loudly at build time,
# not silently on the server.
MAX_CHARS = 200


def main() -> None:
    line = ENTRY.strip()
    # The gate counts the whole file: line plus its trailing newline.
    text = line + "\n"
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars with newline, gate allows 1-{MAX_CHARS}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
