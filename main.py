#!/usr/bin/env python3
"""One line, real pain: deploying on a Friday."""

import os
from pathlib import Path

LINE = (
    "Deployed Friday 4:47 p.m. to fix one typo; by 5:03 payments were down, "
    "the typo was immortal, and my weekend was the rollback plan."
)

# Guard the bounty constraint at import time: exactly one physical line.
assert "\n" not in LINE and "\r" not in LINE


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or ".")
    output_dir.mkdir(parents=True, exist_ok=True)
    # Write explicit UTF-8 bytes so entry.txt is byte-identical on every
    # run, platform, and locale (no newline translation, no timestamps).
    (output_dir / "entry.txt").write_bytes((LINE + "\n").encode("utf-8"))
    print(LINE)


if __name__ == "__main__":
    main()
