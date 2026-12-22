"""One Line: The Christmas Tree's Complaint on Christmas Morning.

The joke is a list of small, specific grievances piling up until the
tree finally retaliates. Nobody refilled its water bowl, so it is
quietly drying out. The star on top has sat crooked since December
1st, meaning nobody has looked at it properly in weeks. All night
the cat treated its branches as a staircase, bending and shaking
it on the way up. So on Christmas morning, when everyone else is
exchanging presents, the tree announces its own gift in return:
shed needles, delivered into their socks, where they will keep
turning up forever.
"""

from pathlib import Path

LINE = "Nobody refilled my water, the star's been crooked since the 1st, and the cat used me as stairs all night — merry Christmas, I got you something too: needles. In your socks. Forever."

OUTPUT_PATH = Path("/output/entry.txt")


def check(line: str) -> None:
    """Assert the entry obeys the one-line rules before writing it."""
    assert line, "the line must not be empty"
    assert "\n" not in line, "the line must be a single line"
    assert len(line) <= 200, "the line must be at most 200 characters"


def main() -> None:
    """Validate the complaint, then write it to the output file."""
    check(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")
    print(f"Wrote {len(LINE)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
