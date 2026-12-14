#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You Wins.

Writes one line, 25 words or fewer, in the voice of a phone battery
down to its last 3% charge, to /output/entry.txt.

The line is fixed: the program writes the same text on every run, with
no clock, no randomness and no network, so its output is
byte-identical across runs.
"""

import os

LINE = (
    "I'm at 3% because you spent the other 97% choosing what to "
    "watch, then fell asleep during the opening credits."
)


def check_line(text):
    """Hold the line to the bounty gate before anything is written."""
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    words = text.split()
    if len(words) > 25:
        raise ValueError("entry must be 25 words or fewer, got %d" % len(words))
    if "3%" not in text:
        raise ValueError("the battery must speak from its last 3%")
    return len(words)


def verify_written(path, expected):
    """Read entry.txt back and prove what landed on disk is the line.

    The judge reads the file, not this source, so the entry is only
    done when the bytes on disk match the line exactly, decode as
    UTF-8, and still pass every gate check on their own.
    """
    with open(path, "rb") as f:
        raw = f.read()
    landed = raw.decode("utf-8")
    if landed != expected:
        raise ValueError("entry.txt does not match the line")
    check_line(landed)
    endings = [c for c in landed if c in ".!?"]
    if endings != ["."]:
        raise ValueError("entry must be a single sentence")
    return len(raw)


def main():
    words = check_line(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    nbytes = verify_written(path, LINE)
    print("%s (%d chars, %d words, %d bytes)" % (LINE, len(LINE), words, nbytes))


if __name__ == "__main__":
    main()
