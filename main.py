"""Late Again: The One-Line Excuse-Off — make.fun entry.

Writes a single-line late-arrival excuse to /output/entry.txt.
Python 3 stdlib only. No network, no eval/exec/spawn/subprocess.
"""

import hashlib
import os
import sys

PREMISE = "My GPS took the postcard's address instead of the office,"
WRONG_TURN = "so I spent 20 minutes"
PLACE = "in a Dayton cul-de-sac"
CLOSING_IMAGE = "apologizing to a mailbox."

OUTPUT_PATH = "/output/entry.txt"


def parts():
    """The excuse, broken into its named beats in order."""
    return [PREMISE, WRONG_TURN, PLACE, CLOSING_IMAGE]


def compose_line():
    """Join the named parts into the single excuse line."""
    return " ".join(parts())


def validate(line):
    """Gate: UTF-8, 1-140 chars, single line, not whitespace-only."""
    assert isinstance(line, str), "line must be str"
    assert line.strip(), "line must not be whitespace-only"
    assert "\n" not in line and "\r" not in line, "line must be single-line"
    assert 1 <= len(line) <= 140, "line must be 1-140 chars, got %d" % len(line)
    for part in parts():
        assert part.strip(), "every named part must be non-empty"
    assert line == " ".join(parts()), "line must equal the composed parts"
    line.encode("utf-8")
    return True


def main():
    line = compose_line()
    validate(line)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    digest = hashlib.sha256(line.encode("utf-8")).hexdigest()
    print("wrote %s (%d chars, sha256=%s)" % (OUTPUT_PATH, len(line), digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
