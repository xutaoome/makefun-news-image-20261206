"""make.fun bounty entry: Sum up 6 December's world news in one image.

Deterministically copies the pre-built image ``entry.png`` (in this
repository's root) to ``/output/entry.png``.

No network, no randomness, no timestamps: every run writes the exact
same bytes.
"""

import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
DEST = Path("/output/entry.png")


def main() -> None:
    DEST.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, DEST)


if __name__ == "__main__":
    main()
