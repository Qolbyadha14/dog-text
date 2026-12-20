"""Dog Text v3: one 160-character text from a dog to its owner.

Angle-switch after v1 zoomies and v2 dishwasher rounds placed
weak: the ice cubes by the freezer, a vehicle no field title
uses, with concrete numbers and the twist in the final clause.
Deterministic: no network, no randomness, no clock, no model.
"""

import os

ENTRY = (
    "7:04 update: I crunched the 6 ice cubes by the freezer, "
    "got brain freeze twice, and my tongue now expects a "
    "written apology plus 12 more cubes on the rug."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    with open(path, encoding="utf-8") as fh:
        assert fh.read() == ENTRY + "\n"


if __name__ == "__main__":
    main()
