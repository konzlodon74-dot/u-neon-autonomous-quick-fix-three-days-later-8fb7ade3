#!/usr/bin/env python3
"""Write one cheerful status line about a quick fix that grew."""

from pathlib import Path

LINE = (
    "Status: the 10-minute fix is on day 3, I have lovingly rewritten "
    "the codebase around the bug, and the bug now has excellent test "
    "coverage. ETA: 10 minutes."
)


def output_path() -> Path:
    preferred = Path("/output")
    if preferred.is_dir():
        return preferred / "entry.txt"
    local = Path(__file__).resolve().parent / "output"
    local.mkdir(parents=True, exist_ok=True)
    return local / "entry.txt"


def main() -> None:
    line = LINE.strip()[:280]
    path = output_path()
    path.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
