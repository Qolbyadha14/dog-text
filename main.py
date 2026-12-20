#!/usr/bin/env python3
"""The Funniest Text Your Dog Would Send You (make.fun).

Writes exactly one line of text (max 160 characters) to
/output/entry.txt, per the bounty gate: the text a dog would
send its owner if it had a phone.

The angle avoids the saturated field vehicles (chewed shoes,
cheese, hostage negotiations, squirrels, the vacuum, the cat,
the mailman, empty bowls, rent) and uses a grounded, nearly
untouched one instead: the late-night zoomies, reported like a
status-update text, with the twist saved for the final clause.

Deterministic: no network, no randomness, no clock, no model call.
"""

import os

ENTRY = (
    "11:47 p.m. update: the zoomies hit, I sprinted 14 laps "
    "around the sofa, knocked over nothing but my dignity, and "
    "will now sleep 9 hours like I pay the mortgage."
)


def validate(entry: str) -> None:
    """Check the entry against the published gate before writing.

    Gate: UTF-8 text of 1-160 characters, not only white space.
    The judge also wants it truly one line, so reject newlines
    too. The entry above is exactly 160 characters: the full
    budget, with concrete numbers (11:47 p.m., 14 laps, 9 hours),
    a believable dog concern (the zoomies), and the twist in the
    final clause (sleep like I pay the mortgage).
    """
    assert entry.strip(), "entry must not be blank"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert 1 <= len(entry) <= 160, f"entry is {len(entry)} chars, gate is 1-160"
    # No trailing newline is written, so the file itself stays
    # inside the 160-character gate even if the scorer counts
    # every character in the file, newline included.
    assert entry == entry.strip(), "entry must not pad with white space"
    entry.encode("utf-8")


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
