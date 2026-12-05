"""What Your Rice Cooker Has Been Waiting to Say.

Writes the rice cooker's one line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only; deterministic output, no clock, no randomness,
no network. Writes only to MAKEFUN_OUTPUT_DIR, never to the repo.
"""

import os
from pathlib import Path

LINE = (
    "Six years on this counter, and you still lift my lid halfway "
    "through to see if the steam is lying."
)


def main() -> None:
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
