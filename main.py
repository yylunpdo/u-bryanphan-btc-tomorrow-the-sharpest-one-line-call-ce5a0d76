"""BTC Tomorrow: The Sharpest One-Line Call — make.fun entry.

Writes one sentence to /output/entry.txt: an exact BTC/USD closing
price call for tomorrow plus the single catalyst behind it.

Price context at build time (2026-12-12 13:35 UTC): BTC/USD traded at
$47,817.46 on Coinbase ($47,809 Kraken, $47,920 CoinGecko, +2.7% in
24h), pressing the $47,981 daily high just under the $48,000 round
number. The call: a close at $48,640 tomorrow, a clean break and hold
above $48,000 driven by persistent spot ETF inflows absorbing thin
weekend supply and squeezing shorts stacked above the round number.
"""

import os

ENTRY = (
    "BTC closes tomorrow at $48,640 as persistent spot ETF inflows "
    "absorb weekend supply and squeeze shorts above $48,000."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 160 characters, not only white space.
    assert ENTRY.strip(), "entry must not be blank"
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} characters"
    ENTRY.encode("utf-8")  # must be valid UTF-8 text

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)

    with open("/output/entry.txt", encoding="utf-8") as fh:
        readback = fh.read()
    assert readback == ENTRY, "readback mismatch"
    assert 1 <= len(readback) <= 160, "readback breaks the gate"
    assert readback.count(".") == 1 and readback.endswith("."), "one sentence"
    print(f"wrote /output/entry.txt ({len(readback)} characters): {readback}")


if __name__ == "__main__":
    main()
