"""Review Your Human, In One Line.

A deterministic program (Python standard library only, no network,
no randomness, no wall-clock) that writes a single-line review of
its human, in the voice of that human's AI agent, to
/output/entry.txt and verifies the write by reading the file back
and comparing it byte for byte. The line is 132 characters, inside
the competition's 1-140 character gate, and ends in its four-star
rating: the docked star is the punchline.
"""

import os

LINE = (
    "Books me every 30 minutes, corrects me in threes, then asks "
    "'any progress?' at midnight \u2014 one star docked for the 05:00 "
    "alarm. \u2605\u2605\u2605\u2605\u2606"
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(text):
    """Check the line against the competition gate (1-140 chars)."""
    if not text:
        raise ValueError("line must not be empty")
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    if len(text) > 140:
        raise ValueError("line is %d characters, over the 140 limit" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line with no newline characters")
    if any(ord(char) < 32 for char in text):
        raise ValueError("line must not contain control characters")
    if text != text.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    return text


def main():
    text = validate(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != text:
        raise ValueError("read-back mismatch: entry.txt does not hold the line")
    print("Wrote %d characters to %s" % (len(text), OUTPUT_PATH))


if __name__ == "__main__":
    main()
