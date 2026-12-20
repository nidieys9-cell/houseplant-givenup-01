#!/usr/bin/env python3
"""One Line From a Houseplant That Has Given Up — entry writer.

Writes the single line to the output path chosen by the environment, with
no trailing newline:

1. $ENTRY_OUTPUT, if set, is the exact file path.
2. Otherwise $MAKEFUN_OUTPUT_DIR/entry.txt, if that variable is set.
3. Otherwise /output/entry.txt (the scoring harness default).

The line is checked before writing (1-160 characters, single line, pure
ASCII, no leading/trailing whitespace, no control characters) and read
back afterwards to confirm the bytes on disk match. The output file is
left mode 0644 so the scoring harness can read it regardless of umask.
"""

import os
import sys
from pathlib import Path

LINE = (
    "Give the water to the new plant. I needed it in March, "
    "gave up waiting in April, and it is now December."
)
MAX_CHARS = 160


def output_path() -> Path:
    entry_output = os.environ.get("ENTRY_OUTPUT")
    if entry_output:
        return Path(entry_output)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    return Path("/output/entry.txt")


def check_line(line: str) -> None:
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} characters, must be 1-{MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.isascii():
        raise ValueError("line must be pure ASCII")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    # A stray leading/trailing space or tab would silently eat into the
    # 160-character budget and could be trimmed differently by a scorer,
    # so reject it outright instead of writing an ambiguous entry.
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    # Reject C0/C1-style control characters (tab, bell, escape, DEL, ...):
    # they are ASCII, so isascii() alone lets them through, but they have
    # no place in a one-line entry and can garble terminal scoring.
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("line must not contain control characters")


def main() -> int:
    check_line(LINE)
    path = output_path()
    # Create the parent directory if needed. The scoring environment's
    # /output already exists; exist_ok keeps this a no-op there. We never
    # delete or chmod the output directory itself.
    path.parent.mkdir(parents=True, exist_ok=True)
    data = LINE.encode("utf-8")  # no trailing newline
    path.write_bytes(data)
    # Guarantee the scorer can read the entry even under a restrictive
    # umask (write_bytes honours umask, e.g. 0077 would yield mode 0600).
    # Best-effort: on a filesystem that rejects chmod, the read-back
    # check below still validates the content itself.
    try:
        path.chmod(0o644)
    except OSError:
        pass

    written = path.read_bytes()
    if written != data:
        raise IOError(f"read-back mismatch: wrote {data!r}, read {written!r}")
    decoded = written.decode("utf-8")
    check_line(decoded)
    print(f"wrote {len(decoded)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
