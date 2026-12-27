#!/usr/bin/env python3
"""Write the one-sentence entry for the make.fun umbrella-excuse bounty.

The gate checks that /output/entry.txt is UTF-8 text of 1 to 200
characters. The excuse itself must be a single sentence from the
umbrella's own mouth: a specific physical sin by the owner, concrete
damage, and the rain collecting the bill at a named moment.
"""

import os

ENTRY = (
    "You bent my third rib hooking your keys from the storm drain last "
    "March, so at 8:10 outside your interview I flipped and let the "
    "downpour collect the $85 dry-cleaning bill."
)


def validate(entry: str) -> None:
    if not entry or not entry.strip():
        raise ValueError("entry must not be empty or only white space")
    if len(entry) > 200:
        raise ValueError(f"entry is {len(entry)} characters, gate allows 200")
    if len(entry) > 198:
        raise ValueError(f"entry is {len(entry)} characters, title allows 198")
    if not entry.endswith("."):
        raise ValueError("entry must end with a full stop")
    # One sentence only: the closing full stop is the sole sentence mark,
    # so a second clause cannot sneak in as its own sentence.
    if entry.count(".") != 1 or "!" in entry or "?" in entry:
        raise ValueError("entry must be exactly one sentence")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing space")
    if "  " in entry:
        raise ValueError("entry must not contain double spaces")
    entry.encode("utf-8")


def main() -> None:
    validate(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
