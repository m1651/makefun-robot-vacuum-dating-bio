#!/usr/bin/env python3
"""Funniest Robot Vacuum Dating Bio — make.fun entry.

Writes one single-line dating-app bio, in the vacuum's own voice, to
/output/entry.txt. Stdlib only, fully deterministic: the same line on
every run. The gate for this bounty is 1-160 characters, one line.
"""

import os

# The bio is assembled from its beats so each joke lands in order:
# who I am, the confession, the redemption, the call to action.
OPENER = "Hopeless romantic, professional crumb-chaser."
CONFESSION = "I ate a sock on our first date, still came home to my dock"
CLOSER = "swipe right if you like a guy who always returns."

MAX_CHARS = 160


def build_bio() -> str:
    """Join the beats into the single bio line."""
    parts = [OPENER, CONFESSION, "— " + CLOSER]
    line = " ".join(parts)
    return line


def check_gate(line: str) -> None:
    """Assert the competition gate before anything is written."""
    assert isinstance(line, str), "bio must be a string"
    assert 1 <= len(line) <= MAX_CHARS, (
        f"bio is {len(line)} chars, gate needs 1-{MAX_CHARS}"
    )
    assert line.strip(), "bio must not be only whitespace"
    assert "\n" not in line and "\r" not in line, "bio must be a single line"


def main() -> None:
    line = build_bio()
    check_gate(line)

    # Determinism: building twice must give the identical line.
    assert build_bio() == line, "bio is not deterministic across builds"

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)

    # Read it back and verify byte-identical output.
    with open(out_path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    assert written == line, "round-trip mismatch: entry.txt differs from bio"
    assert len(written) == len(line), "round-trip length mismatch"
    assert not written.endswith("\n"), "entry must not end with a newline"
    assert len(written.splitlines()) == 1, "entry must be exactly one line"

    print(f"Wrote {len(line)} chars to {out_path}")
    print(line)


if __name__ == "__main__":
    main()
