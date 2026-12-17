#!/usr/bin/env python3
"""Write the one-line excuse for a monthly cron job that fired every minute."""

import os
from pathlib import Path

ENTRY = "Sorry — I set the job to monthly, but it read my calendar, panicked, and decided every minute was just a month with commitment issues."


def output_path() -> Path:
    explicit = os.environ.get("OUTPUT_PATH")
    if explicit:
        return Path(explicit)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
