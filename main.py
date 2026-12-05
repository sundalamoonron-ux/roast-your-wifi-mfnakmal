#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single brutal line roasting the entrant's own Wi-Fi to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line: five bars, zero internet. The router is a bouncer that lets
the signal in and keeps the internet out.
"""

import os

LINE = (
    "My router is a bouncer: it lets five bars in and keeps the "
    "internet out \u2014 full signal, zero service, all attitude."
)


def main():
    assert 1 <= len(LINE) <= 180, f"line must be 1-180 chars, got {len(LINE)}"
    assert LINE.strip(), "line must not be blank"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
