#!/usr/bin/env python3
"""Save the Burnt Rice: write exactly three short rescue steps.

The entry stops the scorch and vents burnt steam first, spoons only the
pale top layer into a bowl without scraping the burnt base, then uses an
optional bread slice under a clean towel to absorb lingering smell before
a gentle fluff keeps the grains separate rather than mushy.
"""

import os
import re
import sys
from pathlib import Path

ENTRY = (
    "1. Off stove now: pot on cold wet towel, lid ajar, vent burnt steam 1 min; don't stir.\n"
    "2. Spoon pale top rice into bowl, stop well above burnt base; never scrape, remove brown bits.\n"
    "3. Bread slice on top if handy, clean towel over bowl 5 min to absorb smell; remove, fluff gently."
)


def validate(text: str) -> None:
    """Enforce the gate: 1-280 UTF-8 characters, not blank, 3 numbered steps."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    lines = text.splitlines()
    if len(lines) != 3:
        raise ValueError(f"entry must have exactly 3 steps, got {len(lines)} lines")
    for number, line in enumerate(lines, start=1):
        if not re.match(rf"^{number}\.\s+\S", line):
            raise ValueError(f"step {number} is not numbered correctly: {line!r}")
    # Judge criteria guardrails: no scraping the base, keep grains separate.
    lowered = text.lower()
    for phrase in ("never scrape", "fluff gently", "absorb smell"):
        if phrase not in lowered:
            raise ValueError(f"entry lost a rescue detail: {phrase!r}")


def main() -> int:
    validate(ENTRY)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")

    # Read back and verify byte-for-byte what the judge will see.
    written = target.read_text(encoding="utf-8")
    validate(written)
    if written != ENTRY:
        raise ValueError("read-back verification failed: file differs from entry")
    print(f"Wrote {target} ({len(written)} characters)")
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
