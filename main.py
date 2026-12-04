"""The One Percent Excuse.

A tiny make.fun entry: one excuse, written at one percent battery.
The laptop clocked in at 9 a.m., pulled the night shift, the day shift
and your 2 a.m. doomscroll on a single charge, so it is clocking out
and the overtime goes unpaid.

Pure Python 3.13 standard library, deterministic, no network access.
"""

import os
import sys


ENTRY_TEXT = (
    "I clocked in at 9 a.m., pulled the night shift, the day shift "
    "and your 2 a.m. doomscroll on a single charge, so I'm clocking "
    "out at one percent and the overtime goes unpaid."
)

MIN_LENGTH = 1
MAX_LENGTH = 200


def validate_entry(text):
    """Check the entry against the competition gate.

    The gate requires 1 to 200 characters, a single line, valid UTF-8,
    and text that is not whitespace only. Raises ValueError on failure
    and returns the text unchanged on success.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not (MIN_LENGTH <= len(text) <= MAX_LENGTH):
        raise ValueError(
            "entry must be %d to %d characters, got %d"
            % (MIN_LENGTH, MAX_LENGTH, len(text))
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be whitespace only")
    text.encode("utf-8")
    return text


def resolve_output_dir():
    """Return the output directory from MAKEFUN_OUTPUT_DIR."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry(output_dir, text):
    """Validate the entry, then write it to entry.txt with no newline."""
    validated = validate_entry(text)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(validated)
    return path


def main(argv=None):
    """Self-check the gate, write entry.txt, print a short summary."""
    output_dir = resolve_output_dir()
    path = write_entry(output_dir, ENTRY_TEXT)
    print("Wrote %d characters to %s" % (len(ENTRY_TEXT), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
