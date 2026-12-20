#!/usr/bin/env python3
"""Write the one-sentence instant-noodle upgrade entry."""

import os
from pathlib import Path


SENTENCE = (
    "Stir a heaped spoonful of crunchy chili crisp into the steaming broth "
    "and every glossy noodle turns garlicky, smoky-hot, and crackling with "
    "fried shallot in each slurp."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
