"""The Christmas tree's complaint: one line, spoken by the tree itself."""

import os

LINE = (
    "24 nights holding Marge's crooked star, 41 ornaments, 300 lights "
    "and Biscuit, dry since Tuesday — tear away at 6 a.m.; the tinsel is my severance."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, limit is 200"
    assert LINE.strip(), "entry must not be only whitespace"
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
