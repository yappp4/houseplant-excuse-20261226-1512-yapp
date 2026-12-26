# SPDX-License-Identifier: MIT
"""Write one houseplant excuse sentence to the grader output file."""

import os
import stat
from pathlib import Path

EXCUSE = (
    "You gave me 200 millilitres for 14 days, so I died on day 3 and "
    "spent the other 11 practising the exact wilted face that would "
    "ruin your first morning home."
)


def output_path() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    directory = Path(configured) if configured else Path("/output")
    return directory / "entry.txt"


def main() -> None:
    # The sentence is the whole entry; keep it a single clean sentence.
    assert 1 <= len(EXCUSE) <= 200
    assert EXCUSE.endswith(".")
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXCUSE + "\n", encoding="utf-8")
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
