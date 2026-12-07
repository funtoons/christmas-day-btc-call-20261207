#!/usr/bin/env python3
"""Christmas Day Bitcoin Call entry.

Writes one deterministic, offline text to /output/entry.txt.
The text is a tight Bitcoin outlook in English ending with a
Christmas Day 2026 price call (headline + range + confidence),
built from verified figures dated 7 December 2026.
"""

import os

ENTRY = (
    "Bitcoin is near $47,000 on 7 December 2026 \u2014 up 8% in a day, "
    "down 21% in a week. It fell from $61,435 on 1 December to $40,810 "
    "on 5 December, its lowest since January 2024. The trigger: a "
    "2 December NSA/CISA warning that AI firms disclosed maths "
    "discoveries affecting encryption, though the agencies said no "
    "immediate threat. The drag is flows "
    "and rates: US spot ETFs lost $1.4bn in December ($715.6m on "
    "3 December) after a record $6.2bn November outflow, the 10-year "
    "yield tops 5%, and the Fed is expected to hike 9 December. But "
    "selling looks spent: $2.3bn of leveraged positions "
    "liquidated in one hour on 4 December. Christmas Day call: "
    "$51,000, range $44,000\u2013$58,000, confidence 55%. Wrong if the "
    "Fed hikes 50bp, or ETF outflows top $500m three sessions running "
    "\u2014 either points below $44,000."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
