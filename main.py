"""ETH Tomorrow: Sharpest Price Call Wins.

Writes the single sharpest ETH call for the next trading day to
$MAKEFUN_OUTPUT_DIR/entry.txt: one direction, one checkable catalyst,
one exact invalidation price. Stdlib only.
"""

import os
import re

ENTRY = (
    "ETH falls tomorrow: the rebound off the $1,247 weekend low is "
    "retracing after topping at $1,518, and today's Fed rate decision "
    "gives buyers no reason to step in. "
    "Wrong if ETH trades above $1,467.20."
)


def check_gate(text):
    """Fail loudly instead of silently writing an invalid entry.

    The sealed gate requires UTF-8 text of 1-240 characters in 1-2
    sentences; a decimal point inside a price (e.g. $1,467.20) is not
    a sentence boundary.
    """
    if not 1 <= len(text) <= 240:
        raise ValueError("entry must be 1-240 characters, got %d" % len(text))
    sentences = [s for s in re.split(r"\.\s+|\.$", text.strip()) if s]
    if not 1 <= len(sentences) <= 2:
        raise ValueError("entry must be 1-2 sentences, got %d" % len(sentences))


def main():
    check_gate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
