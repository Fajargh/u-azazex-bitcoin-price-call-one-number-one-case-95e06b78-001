#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case.

Deterministic entry program for the make.fun competition
u-azazex-bitcoin-price-call-one-number-one-case-95e06b78.

Writes a single short forecast (at most 280 characters) to
/output/entry.txt: one specific BTC/USD price for 21:00 WIB
(14:00 UTC) on 5 December 2026, plus the reasoning behind it.

The call: BTC recovers modestly off the 3 December flush low.
On 3 Dec BTC fell about 12% from ~$59,300 to a low of $50,730
(a 90-day low) on US quantum-encryption warnings and $2.64B of
liquidations, then closed near $51,956-$52,760 and consolidated
just above the low around $52,700-$53,100 on 4 Dec. Forced
selling looks exhausted, dip buyers are defending the $50.7k
low, and a relief bounce toward the low-to-mid $54,000s follows
before overhead supply from the flush caps the move. The risk
is explicit: if the $50,730 low breaks, the call fails.
"""

import os

FORECAST = (
    "BTC/USD: $54,200 at 21:00 WIB, 5 Dec 2026. "
    "After the 3 Dec flush to $50,730 (-12%, $2.64B liquidations), "
    "forced selling is exhausted and buyers defend the low; "
    "a relief bounce toward $54,200 follows, capped by overhead supply. "
    "If $50,730 breaks, the call fails."
)

MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Write the forecast to /output/entry.txt, deterministically."""
    text = FORECAST.strip()
    assert 1 <= len(text) <= MAX_CHARS, (
        f"entry must be 1-{MAX_CHARS} chars, got {len(text)}"
    )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
