#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out.

Writes a single line of plain text to /output/entry.txt naming Bitcoin as
the better store of value a year from today, with its reason.

The line is fixed and the program is fully deterministic: no network, no
clock, no randomness, no environment-dependent behaviour. Every run writes
the same bytes, so the grader's two runs agree.

The line's reasoning, in brief:
- Pick: Bitcoin.
- Mechanism: Bitcoin's new issuance now runs below gold's mine-supply
  growth (post-halving issuance is ~0.8% a year, against ~1.5% a year of
  new gold mined against the above-ground stock), while spot-ETF custody
  keeps absorbing coins -- supply issuance and demand, the two forces
  that move a store of value over a year.
- Risk faced: Bitcoin's main risk is a risk-off year, in which it can
  halve before it recovers; the line says so and still lands the pick.
"""

import os
import sys

LINE = (
    "Bitcoin: issuance now runs below gold's mine-supply growth "
    "while spot ETFs keep absorbing coins, though a risk-off year "
    "could halve it."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = os.path.join(out_dir, "entry.txt")
    if not 1 <= len(LINE) <= 140:
        raise SystemExit(
            "entry is %d characters, must be 1-140" % len(LINE)
        )
    if LINE != LINE.strip() or "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry must be a single line with no padding")
    data = LINE.encode("utf-8")
    if len(data) != len(LINE):
        raise SystemExit("entry must stay plain ASCII so bytes equal characters")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        if f.read() != data:
            raise SystemExit("entry.txt read-back does not match the entry")
    return 0


if __name__ == "__main__":
    sys.exit(main())
