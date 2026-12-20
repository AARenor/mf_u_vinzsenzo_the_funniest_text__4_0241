"""Drop one dog-to-owner note into the output folder as entry.txt."""

import os
import sys
from pathlib import Path

TEXT = "The goldfish and I had a staring contest. He blinked. I have never respected anyone less."


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR", "/output")


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    destination = Path(output_dir())
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
