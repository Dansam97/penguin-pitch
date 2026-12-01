"""Sell Ice to a Penguin in One Line — make.fun entry.

Writes the tournament-winning one-line pitch to /output/entry.txt.
Stdlib only; fully deterministic: the same bytes on every run.
"""

import os

ENTRY = (
    "This slab comes waxed and downhill-ready: one ride turns your "
    "forty-waddle commute to the water into four seconds flat."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY
    # Gate self-check: 1-199 characters, one line, not only whitespace.
    assert 1 <= len(text) <= 199, f"entry length {len(text)} out of range"
    assert "\n" not in text and text.strip(), "entry must be one non-blank line"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
