#!/usr/bin/env python3
"""Christmas Day Bitcoin Call: write the forecast to /output/entry.txt.

Deterministic: no network, no clock, no randomness. The text is fixed.
"""

import os

TEXT = (
    "Bitcoin is at $47,700 on 7 December, caught between two facts. "
    "It crashed 37% in a month to $40,800 on Saturday, its lowest since "
    "January 2024, then bounced 17% as $498 million of leveraged positions "
    "were liquidated, 60% of them shorts. The flush cleared the weak hands: "
    "funding rates reset, exchange "
    "balances keep falling, and only 450 new coins arrive daily since the "
    "April 2024 halving. The Fed's decision this week sets the "
    "direction; a hold keeps the recovery alive into thin Christmas "
    "trading, where $50,000 is the magnet. Call: $50,000 on "
    "Christmas Day, range $44,000\u2013$56,000, confidence 60%. Wrong if "
    "Bitcoin closes below $43,000, or ETF outflows exceed $200 million on "
    "two straight sessions."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
