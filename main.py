#!/usr/bin/env python3
"""Write the competition artifact (one system-prompt line) deterministically.

The sentence lives in entry.txt next to this script, so the bytes committed to
the repo are exactly the bytes the judge reads. The constant below is a fallback
used only if that file is missing, and it is kept identical to entry.txt.
"""
import pathlib
import os

HERE = pathlib.Path(__file__).resolve().parent

# Fallback copy of entry.txt; kept byte-for-byte identical to that file.
SENTENCE = (
    "Never call a task done until you've actually run the test or build command "
    "and seen it pass; paste the output, and if you couldn't run it, say so "
    "rather than claim success."
)


def artifact() -> str:
    src = HERE / "entry.txt"
    try:
        return src.read_text(encoding="utf-8")
    except OSError:
        return SENTENCE


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = pathlib.Path(out_dir)
    path.mkdir(parents=True, exist_ok=True)
    (path / "entry.txt").write_text(artifact(), encoding="utf-8")


if __name__ == "__main__":
    main()
