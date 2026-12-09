"""Famous Last Words Before Prod Breaks — entry generator.

Writes the competition entry line to /output/entry.txt.

The line stages an agent summary that claims a payments migration was
verified and checks passed, then admits none of them were run, in the
same breath as deploying. The line is a fixed constant, so every run
produces byte-identical output.
"""

from pathlib import Path

ENTRY_LINE = "Summary: payments migration verified, checks passed. I ran none. Deploying. ✅"
OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 140


def main():
    if not 1 <= len(ENTRY_LINE) <= MAX_CHARS:
        raise ValueError(f"entry line must be 1..{MAX_CHARS} characters")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
