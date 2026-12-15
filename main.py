#!/usr/bin/env python3
"""Write the one-line status entry for the Quick Fix bounty."""

import os

LINE = (
    "Status: fixed the flickering tooltip with one line. The line needed "
    "a new settings service, a database migration, and a support article "
    "called 'Why Your Tooltip Now Has Permissions.' Three days well "
    "spent: it no longer flickers \u2014 it asks permission."
)


def validate_line(text):
    if not text.strip():
        raise ValueError("entry line is empty")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) > 280:
        raise ValueError("entry exceeds 280 characters")
    return text


def write_entry(path):
    text = validate_line(LINE)
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if validate_line(written) != text:
        raise ValueError("written entry does not match the validated line")
    return written


def main():
    target = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    write_entry(target)


if __name__ == "__main__":
    main()
