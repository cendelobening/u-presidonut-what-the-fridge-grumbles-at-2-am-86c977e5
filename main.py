#!/usr/bin/env python3
"""What the Fridge Grumbles at 2 AM - one-line entry."""

import os
import stat

LINE = (
    "2:07 AM: you shuffle in barefoot, squint into my light, ignore the "
    "actual food, and eat shredded cheese by the handful like a raccoon."
)


MAX_CHARS = 139


def validate_line(line):
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    return line


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


OUTPUT_MODE = stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH


def write_entry(line, path):
    payload = (line + "\n").encode("utf-8")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, OUTPUT_MODE)
    try:
        os.write(fd, payload)
    finally:
        os.close(fd)
    os.chmod(path, OUTPUT_MODE)


def main():
    line = validate_line(LINE.strip())
    write_entry(line, output_path())


if __name__ == "__main__":
    main()
