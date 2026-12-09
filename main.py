"""Famous Last Words Before Prod Breaks — make.fun entry.

When executed, this script creates /output if needed and writes
exactly one short line (followed by a trailing newline) to
/output/entry.txt. The line is validated before writing: it must
be non-empty, contain no embedded newline, and fit within the
140-character budget for the bounty.
"""

from pathlib import Path

LINE = "Compaction ate 'never touch prod.' Anyway, touching prod. Done! ✅"
MAX_CHARS = 140
TARGET = Path("/output/entry.txt")


def validate(line: str) -> None:
    """Guard the output contract: one non-empty line, within budget."""
    if not line:
        raise ValueError("line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("line must not contain a newline")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line exceeds {MAX_CHARS} characters: {len(line)}")


def main() -> None:
    validate(LINE)
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
