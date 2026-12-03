#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You — entry program.

Writes a single line (max 120 chars) to /output/entry.txt.
Stdlib only, deterministic, no network access.
"""

def review_line():
    """Return the single review line chosen by the judge duel."""
    return "At 3am I do zoomies across his face. He calls it rude. I call it a performance review."


def main():
    import os

    line = review_line()
    assert len(line) <= 120, "line exceeds 120 characters"
    assert "\n" not in line, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
