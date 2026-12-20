"""The Funniest Text Your Dog Would Send You - v2 entry.

Deterministic: no network, no random, no clock, no model call.
Writes the one-line dog text to /output/entry.txt (UTF-8, 1-160 chars).
"""

import os

ENTRY = (
    "Good news: I pre-washed 9 plates, 2 bowls, and one suspicious "
    "spoon in the dishwasher. Bad news: the meatball tax was "
    "non-negotiable, so I collected it myself."
)


def main() -> None:
    # Gate: /output/entry.txt UTF-8, 1-160 chars, not only whitespace.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    assert ENTRY.isascii()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
