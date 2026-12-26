"""Typing Dots, Then Nothing: write the one-liner entry.

The grader runs this file in a sandbox with an empty writable /output
directory. Locally, where /output may not exist, the line is written to
./output/entry.txt instead so the entry can be tested by hand.
"""

import os

# The entry itself: one line, 127 characters, inside the 140 cap.
# A minute of typing dots that vanish, set against a small, specific
# detail from the writer's evening: both eggs in the instant noodles,
# eaten standing up. The twist lands on the last word.
LINE = (
    "Her typing dots lasted a full minute, then vanished \u2014 "
    "I ate both eggs from my instant noodles standing up; "
    "one of us committed."
)


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    os.makedirs("output", exist_ok=True)
    return os.path.join("output", "entry.txt")


def check_gate(line):
    """Mirror the bounty gate: UTF-8 text, 1 to 140 characters, one line."""
    if len(line) < 1:
        raise ValueError("entry line is empty")
    if len(line) > 140:
        raise ValueError("entry line is over the 140 character cap")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only white space")


def main():
    check_gate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
