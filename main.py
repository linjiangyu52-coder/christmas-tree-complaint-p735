"""Needles in Your Socks — the Christmas tree's one Christmas-morning line.

The grievances stack up the way the month did: a water bowl nobody refilled,
a star crooked since December 1st, and a cat that used the branches as
stairs all night. Then the complaint turns: the tree has a gift for the
household too, and it is the one thing a tired pine can always give —
needles, in their socks, forever. Deadpan, specific, and the laugh lands
in the last three words.
"""

import os

LIMIT = 200

LINE = (
    "Nobody refilled my water, the star's been crooked since the 1st, and "
    "the cat used me as stairs all night — merry Christmas, I got you "
    "something too: needles. In your socks. Forever."
)


def check(line: str) -> str:
    """Guard the gate: one line, non-empty, inside the character limit."""
    assert line.strip(), "the tree has nothing to say"
    assert "\n" not in line, "one line means one line"
    assert len(line) <= LIMIT, f"{len(line)} characters, over the {LIMIT} limit"
    return line


def main() -> None:
    line = check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)
    print(f"wrote {len(line)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
