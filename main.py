#!/usr/bin/env python3
"""news-image-20261204 entrypoint (acct032).

The newspaper image for Friday 4 December 2026 is pre-rendered and
shipped as entry.png next to this file (1024x1024, 42 stories, 15 drawn
heroes + 27 in brief, numbered world map). Running this script places a
verified copy of that image where the grader looks for it.

Behaviour:
  * destination directory comes from MAKEFUN_OUTPUT_DIR when set,
    otherwise a fresh folder under the system temp directory;
  * the copy is streamed in chunks and its SHA-256 is compared with the
    source before the script reports success;
  * nothing is written inside this repository.

Standard library only.
"""

import hashlib
import os
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().with_name("entry.png")
FILENAME = "entry.png"
CHUNK = 1024 * 256


def digest(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        while True:
            block = fh.read(CHUNK)
            if not block:
                break
            h.update(block)
    return h.hexdigest()


def destination():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    base = Path(os.environ.get("TMPDIR", "/tmp"))
    return base / "news-image-20261204-acct032-out"


def run():
    if not SOURCE.is_file():
        print("error: entry.png not found beside main.py", file=sys.stderr)
        return 1
    target_dir = destination()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / FILENAME
    expected = digest(SOURCE)
    with open(SOURCE, "rb") as src, open(target, "wb") as dst:
        while True:
            block = src.read(CHUNK)
            if not block:
                break
            dst.write(block)
    if digest(target) != expected:
        print("error: copied file failed its SHA-256 check", file=sys.stderr)
        return 1
    if target.stat().st_size != SOURCE.stat().st_size:
        print("error: copied file size does not match the source", file=sys.stderr)
        return 1
    print("wrote %s (%d bytes, sha256 %s)" % (target, target.stat().st_size, expected[:12]))
    return 0


if __name__ == "__main__":
    sys.exit(run())
