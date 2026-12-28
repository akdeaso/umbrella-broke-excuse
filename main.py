#!/usr/bin/env python3
"""make.fun entry: Your Umbrella Broke in the Rain: One Sentence, Its Funniest Excuse.

Writes the umbrella's one-sentence excuse to /output/entry.txt.
Standard library only, no network, deterministic.
"""

import os
import sys

ENTRY = (
    "You bent my third rib hooking your keys from the storm drain last March, "
    "so at 8:10 outside your interview I flipped and let the downpour collect "
    "the $85 dry-cleaning bill."
)

DEFAULT_PATH = os.path.join("/output", "entry.txt")
LOCAL_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")


MAX_CHARS = 200


def validate(text):
    """Mirror the sealed gate: 1..200 chars, not only whitespace, one line."""
    if not text.strip():
        raise ValueError("entry is empty or whitespace only")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, limit is %d" % (len(text), MAX_CHARS))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return text


def write_entry(path):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(validate(ENTRY) + "\n")
    return path


def main():
    override = os.environ.get("ENTRY_OUTPUT")
    if override:
        path = write_entry(override)
    else:
        try:
            path = write_entry(DEFAULT_PATH)
        except OSError as exc:
            print("cannot write %s (%s); falling back to %s"
                  % (DEFAULT_PATH, exc, LOCAL_PATH), file=sys.stderr)
            path = write_entry(LOCAL_PATH)
    print("wrote %d chars to %s" % (len(ENTRY), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
