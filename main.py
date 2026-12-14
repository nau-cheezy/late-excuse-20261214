#!/usr/bin/env python3
"""Check the late excuse, then hand it over unchanged.

The judged text lives in entry.txt next to this script. Before copying
it anywhere, this program makes sure the file still holds a single
non-empty line of at most 200 characters that reads as one sentence
ending in a full stop. A line that passes is written to entry.txt
inside $MAKEFUN_OUTPUT_DIR (or /output when that variable is unset)
with mode 0644, and echoed to stdout so a human can see exactly what
was emitted. Standard library only; nothing is fetched or randomised.
"""

import os
import sys
from pathlib import Path

MAX_LENGTH = 200
SENTENCE_ENDINGS = ".!?"


def load_entry() -> str:
    """Return the excuse text, rejecting anything off-shape."""
    source = Path(__file__).resolve().parent / "entry.txt"
    # Drop only the file's trailing newline; any other padding is an
    # error below rather than something to silently trim away.
    text = source.read_text(encoding="utf-8").rstrip("\r\n")

    if not text:
        sys.exit("entry.txt is empty; one line of excuse is required")
    if text != text.strip():
        sys.exit("entry.txt must not pad the line with spaces")
    if not text.isascii():
        sys.exit("entry.txt must be plain ASCII, no smart punctuation")
    if "\n" in text or "\r" in text:
        sys.exit("entry.txt must be a single line, not several")
    if len(text) > MAX_LENGTH:
        sys.exit(
            f"entry.txt runs to {len(text)} characters; "
            f"the ceiling is {MAX_LENGTH}"
        )

    endings = sum(text.count(mark) for mark in SENTENCE_ENDINGS)
    if endings != 1 or not text.endswith("."):
        sys.exit("entry.txt must be exactly one sentence ending in '.'")

    return text


def emit(line: str) -> Path:
    """Write the checked line to the output folder and return its path."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / "entry.txt"
    destination.write_bytes((line + "\n").encode("utf-8"))
    os.chmod(destination, 0o644)
    return destination


def main() -> None:
    excuse = load_entry()
    emit(excuse)
    print(excuse)


if __name__ == "__main__":
    main()
