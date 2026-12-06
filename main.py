#!/usr/bin/env python3
"""Write the last slice's one line to output/entry.txt.

No network, no input, no randomness: the same line every run.
"""
import os

ENTRY = "I've sat here since 8 p.m. while five slices got picked, praised, devoured \u2014 and I got 'save it for later,' which is pizza for 'never'."

# The competition gate caps the line at 140 characters.
ENTRY_MAX_CHARS = 140


def main():
    # Self-check the competition gate before writing: UTF-8 text,
    # 1-140 characters, not only whitespace, a single line.
    assert 1 <= len(ENTRY) <= ENTRY_MAX_CHARS, "entry must be 1-140 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.endswith("."), "entry must end with a full stop"
    # The line must be spoken by the last slice nobody took.
    assert "five slices" in ENTRY, "entry must name the taken slices"
    assert "save it for later" in ENTRY, "entry must name the excuse"
    here = os.path.dirname(os.path.abspath(__file__))
    # The grader runs the program with the repository mounted read-only and
    # sets MAKEFUN_OUTPUT_DIR to its writable output folder; honour it so
    # the run works both there and locally.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(here, "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
