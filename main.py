#!/usr/bin/env python3
"""Lawbreaker - The Hundred-Play Pitch Jam entry.

Writes the four-line game pitch to /output/entry.txt (or the directory
named by MAKEFUN_OUTPUT_DIR).
"""

import os

PITCH = """Name: Lawbreaker
Hook: Every run, the universe deals you three new laws of physics, and the level only works if you learn to break them.
Core loop: In the first 30 seconds you read your three laws, test one on the first gap, and fling your clockwork courier across a broken bridge.
Why replay: The deck holds 40 laws \u2014 sideways gravity, solid shadows, bouncy stone \u2014 and each run's trio rewrites every jump, so no two levels ever play alike.
"""


def main():
    os.umask(0o022)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH)
    os.chmod(path, 0o644)
    # Runtime validation: re-read what was written and check the gate.
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    lines = text.splitlines()
    words = text.split()
    errors = []
    if len(lines) != 4:
        errors.append(f"expected exactly 4 lines, got {len(lines)}")
    if not (1 <= len(text) <= 800):
        errors.append(f"expected 1-800 chars, got {len(text)}")
    if len(words) > 120:
        errors.append(f"expected at most 120 words, got {len(words)}")
    if not text.strip():
        errors.append("entry is blank")
    if errors:
        raise SystemExit("entry.txt validation failed: " + "; ".join(errors))
    print(f"wrote {path} ({len(text)} chars, {len(lines)} lines, "
          f"{len(words)} words)")


if __name__ == "__main__":
    main()
