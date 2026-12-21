#!/usr/bin/env python3
"""Santa's Late Delivery Excuse.

Writes one line to <output>/entry.txt: Santa at the door, frazzled
and deadpan, explaining that the chimney was already occupied by a
raccoon in a tiny Santa hat and he had to respect the chain of
command. Inside the gate's 140 characters.

Deterministic, standard library only, no network. Outside the
grader, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late — your chimney was occupied by a raccoon in a "
    "tiny Santa hat, and I had to respect the chain of command."
)


MAX_CHARS = 140  # the gate's limit for this bounty


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    os.umask(0o022)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    # /output is the grader's mount (root-owned, mode 0777): write
    # inside it, never chmod it - that raises EPERM as user 65534.
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_file = out_dir / "entry.txt"
    entry_file.write_text(ENTRY, encoding="utf-8")
    entry_file.chmod(0o644)


if __name__ == "__main__":
    main()
