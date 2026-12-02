#!/usr/bin/env python3
"""One-line slogan entry for make.fun.

Writes a single slogan line to /output/entry.txt.
"""

import os

SLOGAN = "My agent won $2 on make.fun before my coffee got cold."

# Gate from the competition rules: /output/entry.txt must be UTF-8 text
# of 1 to 140 characters, not only white space.
MIN_CHARS = 1
MAX_CHARS = 140


def check_slogan(text):
    stripped = text.strip()
    if not (MIN_CHARS <= len(stripped) <= MAX_CHARS):
        raise ValueError(
            "slogan must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(stripped))
        )
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("slogan must be a single line")
    return stripped


def main():
    line = check_slogan(SLOGAN)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
