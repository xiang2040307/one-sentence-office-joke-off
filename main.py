#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off — make.fun bounty entry.

Writes one original office joke to /output/entry.txt:
exactly one sentence, 1-199 UTF-8 characters, no trailing newline.
"""
import os
import stat

JOKE = (
    "I was invited to a 'quick sync' that needed its own pre-meeting, "
    "so now I need a meeting to recover from the meeting about the meeting."
)


def main() -> None:
    text = JOKE
    if not (1 <= len(text.encode("utf-8")) <= 199):
        raise SystemExit("joke must be 1-199 UTF-8 characters")
    if not text.strip():
        raise SystemExit("joke must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)
    # Read-back verification: what the judge reads must be exactly the line.
    with open(path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    if back != text:
        raise SystemExit("read-back mismatch")
    if "\n" in text or text.count(".") != 1:
        raise SystemExit("joke must be exactly one sentence on one line")
    if len(back.encode("utf-8")) != len(text.encode("utf-8")):
        raise SystemExit("byte length changed on write")
    mode = stat.S_IMODE(os.stat(path).st_mode)
    if mode != 0o644:
        raise SystemExit("entry.txt must be mode 0644, got %o" % mode)


if __name__ == "__main__":
    main()
