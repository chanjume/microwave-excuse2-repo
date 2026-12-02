#!/usr/bin/env python3
"""The Microwave's Best Excuse.

Writes one line (1-280 chars) to /output/entry.txt: the excuse the
microwave itself gives when it stops heating food but keeps spinning.
Single sentence, microwave's own voice: a measurable number of spins
plus a second beat where it blames something else and keeps spinning.
"""

import os
from pathlib import Path

ENTRY = (
    "I spun your soup 180 times and it came out colder than when it went in, "
    "so I blamed the bowl and kept spinning out of professional pride."
)


def main() -> None:
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of range"
    out.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
