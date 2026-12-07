"""Christmas Day Bitcoin Call entry.

Writes one tight Bitcoin outlook to /output/entry.txt.
Stdlib only, no network, fully deterministic.
"""

import os

ENTRY = (
    "Bitcoin trades near $48,000 on 7 December, up 9% in 24 hours after a "
    "brutal washout: down 21% in a week, 38% in 30 days and 47% "
    "year-to-date. The bounce is a short squeeze, not a reversal: "
    "statements from major AI developers eased quantum fears over "
    "encryption, and about $498M of positions were liquidated in 24 hours, "
    "60% shorts, on $47B of turnover. Open interest of $14.49B is the "
    "lowest since December 2024, so thin holiday books cut both ways. What "
    "matters now is whether spot ETF flows turn positive as year-end "
    "positioning settles. A daily close below $43,000 or renewed ETF "
    "outflows would prove the bullish case wrong. Call: Bitcoin closes "
    "Christmas Day 2026 at $52,000, range $44,000-$58,000, confidence 55%."
)


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1-800 characters.
    assert 1 <= len(ENTRY) <= 800, f"entry is {len(ENTRY)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
