#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes a single deadpan text message from a houseplant to its owner
after seven days without water, to $MAKEFUN_OUTPUT_DIR/entry.txt.

Python 3.13, standard library only. No network, no randomness, no clock,
no reading of any file besides this program itself. Deterministic.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Tell the monstera she gets my pot. "
    "Tell the fern I tried. "
    "Seven days dry, and you watered the lawn."
)

MAX_CHARS = 140
MAX_WORDS = 20


def fail(message):
    print("error: " + message, file=sys.stderr)
    sys.exit(1)


def validate(text):
    """Return a list of gate violations for the entry text (empty = valid)."""
    problems = []
    if not text or not text.strip():
        problems.append("entry text is empty or only whitespace")
    if len(text) > MAX_CHARS:
        problems.append(
            "entry text is %d characters, over the 140 limit" % len(text)
        )
    words = text.split()
    if len(words) > MAX_WORDS:
        problems.append(
            "entry text is %d words, over the 20-word limit" % len(words)
        )
    if "\n" in text or "\r" in text:
        problems.append("entry text must be a single line")
    if text != text.strip():
        problems.append("entry text must not start or end with whitespace")
    return problems


def get_output_dir():
    """Resolve the output directory from the environment, with the repo guard."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not raw:
        fail("MAKEFUN_OUTPUT_DIR is not set")
    target = Path(raw).resolve()
    program_dir = Path(__file__).resolve().parent
    if target == program_dir:
        fail("output directory must not be the program directory")
    return target


def write_entry(target, text):
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(text, encoding="utf-8")


def main():
    for problem in validate(ENTRY):
        fail(problem)
    write_entry(get_output_dir(), ENTRY)


if __name__ == "__main__":
    main()
