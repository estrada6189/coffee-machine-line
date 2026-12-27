#!/usr/bin/env python3
"""Write the coffee machine's Monday excuse to entry.txt."""

import os
from pathlib import Path

LINE = (
    "You left Friday's wet grounds in me 61 hours, hit BREW 3 times at 6:12, "
    "and I'm slow? I'm not dripping, I'm building pressure \u2014 and a case for HR."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 160, len(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
