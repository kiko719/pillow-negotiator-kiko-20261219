#!/usr/bin/env python3
"""Pillow's alibi — one funny line (make.fun one-liner entry).

Stdlib only. Writes the single line plus a trailing newline to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output/entry.txt``).
"""

import os
from pathlib import Path

LINE = "I didn't hold you hostage; you kept hitting snooze and using me as the negotiator."
MIN_CHARS = 1
MAX_CHARS = 160


def validate(line: str) -> str:
    """Return *line* unchanged, or raise if it breaks the one-liner rules."""
    assert MIN_CHARS <= len(line) <= MAX_CHARS, (
        f"line length {len(line)} outside {MIN_CHARS}-{MAX_CHARS}"
    )
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert line == line.strip(), "entry must not have surrounding whitespace"
    return line


def output_path() -> Path:
    """Resolve the output file, treating an empty env var as unset."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(raw or "/output") / "entry.txt"


def main() -> None:
    line = validate(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # Write bytes so the trailing newline is exactly "\n" on every platform.
    path.write_bytes((line + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
