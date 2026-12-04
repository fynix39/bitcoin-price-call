#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case.

Writes a single 280-character forecast to /output/entry.txt: a specific
BTC/USD price for 21:00 WIB (14:00 UTC) on 5 December 2026, plus the
reasoning behind it. Deterministic: the entry text is fixed.

The entry is assembled from named parts so each piece of the case is
auditable against the evidence (reference price, flush low, liquidation
size, analyst view, ETF flow, falsification condition) instead of living
as one opaque string literal.
"""

import os

# --- The call (target hour: 21:00 WIB / 14:00 UTC, 5 December 2026) ---
PRICE_CALL = "Bitcoin is $52,000 at 21:00 WIB 5 Dec."

# --- The evidence: flush low, liquidation size, unproven trigger ---
EVIDENCE = (
    "The quantum-panic flush to $50,713 liquidated $2B+ in longs, "
    "but no attack on Bitcoin's cryptography has been demonstrated "
    "\u2014 analysts call it overblown."
)

# --- The chain: forced selling exhausts, dip-buyers + ETF inflow lift it ---
CHAIN = "Selling exhausts; dip-buyers and $190M ETF inflow lift it back."

# --- The falsification: what would prove the call wrong ---
FALSIFICATION = "Wrong if $50k breaks."

ENTRY = " ".join([PRICE_CALL, EVIDENCE, CHAIN, FALSIFICATION])


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
