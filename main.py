#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""A Very Confident Yes — one-line excuse entry.

Writes the single entry line to ``entry.txt`` inside
``$MAKEFUN_OUTPUT_DIR`` (falling back to the current directory),
creating the output directory first when it does not exist.
"""

import os
from pathlib import Path

LINE = (
    "Sorry, I snored through the vote at 2:47, and the minutes "
    "recorded it as a very confident yes."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path.cwd())
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
