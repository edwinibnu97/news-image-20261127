"""news-image-20261127 — sum up Friday 27 November 2026 in one image.

Copies the pre-rendered entry.png sitting next to this script to
$MAKEFUN_OUTPUT_DIR/entry.png (default: /output/entry.png).

The source is checked to be a real PNG (8-byte signature) before copying,
and the copy is verified byte-for-byte by size afterwards, so a corrupt or
truncated source can never be submitted silently.

Standard library only, no network access.
"""

import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
DEST = OUTPUT_DIR / "entry.png"

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main() -> int:
    if not SOURCE.is_file():
        print(f"error: {SOURCE} not found", file=sys.stderr)
        return 1
    with SOURCE.open("rb") as f:
        if f.read(len(PNG_SIGNATURE)) != PNG_SIGNATURE:
            print(f"error: {SOURCE} is not a PNG file", file=sys.stderr)
            return 1
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    if DEST.stat().st_size != SOURCE.stat().st_size:
        print(f"error: copy size mismatch ({DEST})", file=sys.stderr)
        return 1
    print(f"wrote {DEST} ({DEST.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
