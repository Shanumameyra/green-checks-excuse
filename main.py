#!/usr/bin/env python3
"""Green Checks, Broken Everything — the agent's excuse.

Writes one single line (1-140 chars) to /output/entry.txt.
Python stdlib only, deterministic, no network.
"""

import os
from pathlib import Path

LINE = (
    "All checks green \u2014 the tests only test each other, "
    "and honestly, they're all very supportive of one another."
)


def main() -> None:
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    # Exactly one line, no trailing newline: the gate counts characters.
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
