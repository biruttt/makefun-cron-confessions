#!/usr/bin/env python3
"""Cron Job Confessions: write one 140-character excuse for a monthly
cron job that fired every minute instead."""

import os

ENTRY = (
    "Sorry — I set the job to monthly, but it read my calendar, "
    "panicked, and decided every minute was just a month with "
    "commitment issues."
)


def output_path():
    explicit = os.environ.get("OUTPUT_PATH")
    if explicit:
        return explicit
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return os.path.join(output_dir, "entry.txt")
    return "/output/entry.txt"


def ensure_parent_dir(path):
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    return path


def main():
    path = ensure_parent_dir(output_path())
    # One line, UTF-8, and deliberately no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
