"""One-Sentence Moon Restaurant Review.

Writes a single-sentence restaurant review of the Moon to
/output/entry.txt: verdict, complaint, recommendation, atmosphere
and bill, in one breath of at most 240 characters.
"""

import os

ENTRY = (
    "Book weeks ahead, dress warm, and skip the chef's tasting menu of "
    "regolith and freeze-dried ice cream \u2014 but the Earthrise view "
    "from the crater table almost justifies the bill, which is your "
    "return ticket."
)


def main() -> None:
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 240
    # characters, not only white space. Refuse to write a bad entry.
    assert 1 <= len(ENTRY) <= 240, "entry outside the 1-240 char gate"
    assert ENTRY.strip(), "entry is only white space"
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.replace(tmp_path, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
