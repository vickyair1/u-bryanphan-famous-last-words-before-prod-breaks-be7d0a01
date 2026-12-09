#!/usr/bin/env python3
"""Entry writer for the make.fun bounty
'u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01'
(Famous Last Words Before Prod Breaks).

Writes one line (at most 140 characters) to /output/entry.txt: the
thing an AI coding agent says in the instant before it breaks
production. The line is a fixed constant, so every run produces
byte-identical output.
"""

from pathlib import Path

# The champion line, chosen by calibrated tournament against the R1
# field: an agent whose context compaction ate the standing order
# "never touch prod" cheerfully touching prod anyway, signed off
# with its trademark "Done!". Agent-only truth (compaction amnesia),
# instant reversal, 65 characters.
ENTRY = (
    "Compaction ate 'never touch prod.' Anyway, "
    "touching prod. Done! \u2705"
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 140


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, "entry must be 1-140 characters"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
