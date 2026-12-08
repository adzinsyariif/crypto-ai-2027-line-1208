#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold prediction line to /output/entry.txt.
Python 3.13 stdlib only, no network, deterministic.

The line (see STRATEGY.md for the 4-candidate comparison): agent-to-agent
stablecoin payments for compute overtaking humans as the largest source of
stablecoin volume by mid-2027. Chosen because it names a concrete mechanism,
a checkable milestone and a date in one sharp statement, with crypto and AI
both central — exactly what the published judge brief rewards.
"""

import os

LINE = (
    "By mid-2027, AI agents paying each other in stablecoins for compute "
    "will overtake humans as the largest source of stablecoin transaction volume."
)


def main() -> None:
    # Gate guard: the sealed scorer requires UTF-8 text of 1-200 chars,
    # one line, not only whitespace. Fail loudly here rather than shipping
    # an invalid entry.
    assert "\n" not in LINE, "prediction must be a single line"
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, must be 1-200"
    assert LINE.strip(), "prediction must not be only whitespace"
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    if not os.path.isabs(out_dir):
        out_dir = os.path.join(here, out_dir)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
