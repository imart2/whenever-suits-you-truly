"""Write the houseplant's note to /output/entry.txt.

Polite on the surface, cutting underneath: dry soil pulled away from
the pot on Tuesday, and a lowest leaf saying goodbye in brown.
"""

import os

LINE = (
    "Whenever suits you, truly. The soil pulled away from the pot on "
    "Tuesday, and my lowest leaf has already written its goodbyes in brown."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert "\n" not in LINE, "entry must be exactly one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
