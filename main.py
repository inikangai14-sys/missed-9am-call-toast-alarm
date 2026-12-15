#!/usr/bin/env python3
"""Write the one-line excuse entry for the make.fun bounty.

Final pick after cold pairwise judging: the toast smoke-alarm line.
A screaming alarm at 8:59 leaves no way to talk on the call, the
morning ritual is one anyone recognises, and the chopping board
lands as the last-word punchline.
"""

import os
from pathlib import Path

ENTRY = (
    "My toast set off the smoke alarm at 8:59, so I spent the 9 AM call "
    "fanning it with a chopping board."
)


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir():
        return Path("/output")
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, f"entry is {len(ENTRY)} characters"
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
