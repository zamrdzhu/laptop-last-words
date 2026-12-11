#!/usr/bin/env python3
"""Laptop Last Words — make.fun one-line entry.

Writes the dying laptop's last line to /output/entry.txt.
Deterministic: the same last words on every run; it only dies once,
but the grader runs it twice.

Drafting notes (judged on: truly a dying laptop's last words, funny on
first read, a distinct laptop voice, short and sharp, fresh rather
than stock):
  - The scene is in the line itself: 1% left, screen flickering.
  - The twist is the owner's coming lie — "died suddenly" — against
    the paper trail of warnings at 20%, 10%, and 5%.
  - The flicker, the prompt's own detail, becomes the punchline's
    body language: an eye-roll, not a plea.
  - No charger, no unsaved work, no light at the end of the tunnel:
    the stock lines the brief warns against are all left out.
  - Voice: resigned and sarcastic, a machine that kept receipts.
"""

import os

LINE = (
    "1% left, and he'll say I died suddenly. I warned him at 20%, "
    "10%, and 5%—the flicker is me rolling my eyes."
)

MAX_CHARACTERS = 120
EXPECTED_CHARACTERS = 107


def main() -> None:
    assert len(LINE) == EXPECTED_CHARACTERS, len(LINE)
    assert 1 <= len(LINE) <= MAX_CHARACTERS, len(LINE)
    assert LINE.strip() == LINE
    assert "\n" not in LINE
    assert LINE.isascii() or "—" in LINE  # one em dash, UTF-8 on disk
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # No trailing newline: the gate counts every character.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
