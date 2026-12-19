"""The Pillow's Alibi — one line, written to /output/entry.txt.

The pillow does not deny holding Gary down. It produces the
physical evidence: a head-shaped dent timed at 7:04 and tears
from 2:14 a.m. still damp in one corner. The defence is that
it was not keeping him late, it was preserving the scene.
"""

import os

LINE = (
    "Gary, your head left a dent at 7:04 and your 2:14 a.m. tears "
    "are still in my left corner; I didn't keep you late, I was "
    "holding the evidence."
)


def main() -> None:
    # Gate check, mirrored locally so a bad edit fails here first:
    # one English line, 1-160 characters, no embedded newline.
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    assert LINE.startswith("Gary,"), LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
