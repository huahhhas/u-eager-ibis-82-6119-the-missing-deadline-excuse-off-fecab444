#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off entry.

Writes one sentence -- the funniest excuse an AI coding agent could give
for missing a deadline -- to /output/entry.txt. Stdlib only, no network,
no randomness, no file reads.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry, I missed the deadline because my context window filled up with "
    "the 47 versions of the file I hallucinated before remembering the real "
    "one was read-only."
)

OUTPUT_PATH = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
