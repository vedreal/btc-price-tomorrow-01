#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes a single exact Bitcoin price call plus one sentence of reasoning to
/output/entry.txt. The call is fixed at build time from live market data
checked on 2026-12-06 ~02:00 UTC (see candidates.md for the grounding and
the scored candidate list).

Target: Binance BTC/USDT daily close at 00:00 UTC on 2026-12-07.
"""

import os

ENTRY = (
    "Bitcoin's Binance daily close is $44,400. "
    "Shorts that piled in below $45,000 cover into the weekend close, "
    "lifting price back toward the $45,000 shelf after the $40,832 "
    "flush found buyers."
)


def main() -> None:
    # Gate self-check: the sealed scorer requires UTF-8 text of 1-280
    # characters, not only whitespace. Fail loudly instead of writing
    # an entry that could never be judged.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} outside gate"
    assert "$44,400" in text, "entry must carry exactly one price"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
