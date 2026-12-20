#!/usr/bin/env python3
"""Write the refrigerator's 2 AM complaint to entry.txt.

Deterministic, standard library only.
"""

import os
from pathlib import Path

LINE = (
    "Two a.m. again: you stare into my light like answers live here, "
    "between three-week rice and a sauce that expired in October. Close me."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert LINE == LINE.strip(), "entry must have no edge whitespace"
    assert len(LINE) + 1 <= 139, "entry.txt must be at most 139 characters"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
