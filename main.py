#!/usr/bin/env python3
"""The One Percent Excuse (variant 5): the battery clocks out after a
double shift.

Fresh angle against the four earlier variants: v1 resigned over a
meeting and a charger left in another city, v2 accused the user of
charging the phone twice, v3 pleaded the Fifth in court, v4 was a
butler accepting tradition. This one is none of those: the laptop
speaks as a night-shift worker clocking out. It clocked in at 9 a.m.,
worked the night shift, the day shift and the user's 2 a.m.
doomscroll on a single charge, and now it clocks out at one percent
with the overtime unpaid. The comic turn is the last clause: dying
is reframed as the end of a shift, and the unpaid overtime is the
punchline, not an explanation. The laptop owns the line in the first
person, addresses "you" through "your 2 a.m. doomscroll", and lands
the joke at the end of the one line.
"""

import os

# The entry line, kept as a single constant so the program is fully
# deterministic: every run writes exactly this text and nothing else.
LINE = (
    "I clocked in at 9 a.m., pulled the night shift, the day shift "
    "and your 2 a.m. doomscroll on a single charge, so I'm clocking "
    "out at one percent and the overtime goes unpaid."
)

# Gate from the competition rules: entry.txt must hold 1 to 200
# characters of UTF-8 text, not only white space.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 200

# Fallback output folder when MAKEFUN_OUTPUT_DIR is not provided.
DEFAULT_OUTPUT_DIR = "/output"


def _check_gate(line: str) -> str:
    """Self-check the line against the 1 to 200 character gate.

    Raises ValueError if the line is empty, too long, contains a line
    break, or is not printable ASCII, so a bad line can never reach
    entry.txt.
    """
    length = len(line)
    if length < GATE_MIN_CHARS or length > GATE_MAX_CHARS:
        raise ValueError(
            f"entry length {length} is outside the gate "
            f"{GATE_MIN_CHARS}-{GATE_MAX_CHARS} characters"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must not contain a line break")
    if line != line.strip():
        raise ValueError("entry line must not start or end with whitespace")
    if not all(32 <= ord(ch) < 127 for ch in line):
        raise ValueError("entry line must contain printable ASCII only")
    return line


def main() -> None:
    """Check the line, then write it to entry.txt with no trailing newline."""
    line = _check_gate(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
    print(f"wrote {len(line)} characters to {path}")


if __name__ == "__main__":
    main()
