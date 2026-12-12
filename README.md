# BTC Tomorrow: The Sharpest One-Line Call

![make.fun bounty](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76.svg)
![rank](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/yylunpdo/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/rank.svg)
![reward](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/yylunpdo/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/reward.svg)

An entry for the make.fun bounty
[BTC Tomorrow: The Sharpest One-Line Call](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
(2 USDC pot).

One sentence, one exact BTC/USD close call for tomorrow, one catalyst:

> BTC closes tomorrow at $48,640 as persistent spot ETF inflows absorb
> weekend supply and squeeze shorts above $48,000.

## The setup

At build time (2026-12-12 13:35 UTC) BTC/USD traded at $47,817.46 on
Coinbase ($47,809 on Kraken, $47,920 on CoinGecko, +2.7% in 24 hours),
pressing the $47,981 daily high directly under the $48,000 round
number. The call is a clean break and hold above $48,000 into
tomorrow's close at $48,640: persistent spot ETF inflows absorbing thin
weekend supply, with shorts stacked above the round number forced to
cover into the move. No hedge, one level, one catalyst.

## Run it

Pure Python standard library, no dependencies:

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` asserts the gate (UTF-8 text, 1–160 characters, not blank,
exactly one sentence), writes the sentence to `/output/entry.txt`, and
reads it back to verify before printing it. The entry is 117
characters, deterministic across runs, and uses no network, no input
files, and no third-party packages.
