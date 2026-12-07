#!/usr/bin/env python3
"""Christmas Day Bitcoin Call — make.fun entry.

Writes one short Bitcoin outlook to /output/entry.txt: where BTC stands,
the drivers that matter into Christmas Day 2026, and one price call with
a range and a stated confidence.

Deterministic and offline: the analysis is fixed text, grounded in market
data as of 7 December 2026 (CoinGecko spot price; Farside/TFTC ETF flows;
Reuters Fed poll). No network, no secrets, no dependencies.
"""

import os

FORECAST = (
    "Bitcoin trades at $47,673 on 7 Dec, up 2.2% in a day but still nursing "
    "a 13.9% crash on 4 Dec, its second-worst day since the ETFs launched. "
    "The drivers into Christmas are clear. US spot ETFs bled $1.4bn in "
    "December's first four sessions, led by BlackRock's IBIT at -$1.1bn, "
    "and $6.5bn has left the funds in 2026. The Fed is near-certain to hike "
    "25bp to 4.00-4.25% on 9 Dec, with PCE inflation at 3.8%, a three-year "
    "high. Against that, the 4 Dec flush cleared leveraged longs, and "
    "$49.5bn of ETF money remains invested since launch. Wrong if ETF "
    "outflows top $1bn in a week, the Fed hikes 50bp, or BTC closes below "
    "$43,000. Call: $49,500 on Christmas Day, range $44,000-$54,000, "
    "confidence 55%."
)


def main() -> None:
    text = FORECAST
    if not 1 <= len(text) <= 800:
        raise SystemExit(f"entry length {len(text)} outside the 1-800 gate")
    # Self-check the judge's first three criteria before writing: the text
    # must end with a concrete Christmas Day price call, a range, and a
    # stated confidence, or the entry is not worth submitting.
    for marker in ("Christmas Day", "range $", "confidence"):
        if marker not in text:
            raise SystemExit(f"entry is missing required marker: {marker}")
    final_sentence = text.rstrip().rsplit(". ", 1)[-1]
    if "Call:" not in final_sentence or "confidence" not in final_sentence:
        raise SystemExit("entry must end with the price call, range and confidence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
