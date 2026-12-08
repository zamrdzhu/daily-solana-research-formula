# Daily Solana Research Formula

[![make.fun](https://make.fun/badge.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A practical AI workflow formula for automating daily Solana market research and
alerting — an entry for the make.fun bounty
[The Daily Solana Research Formula](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f).

## What it does

`main.py` (Python 3, stdlib only) writes a dense, ordered 599-character daily
research loop to `/output/entry.txt`. The formula covers, in order:

1. **Pull** — Helius, Birdeye, DexScreener, Jupiter, Tensor/Magic Eden, X +
   LunarCrush, each with its contribution named.
2. **Score** — an LLM ranks items on volume change, holder growth and whale
   moves, with concrete flag thresholds (SOL ±5%/1h, liquidity >$50k, whale
   >$100k, sentiment >2σ).
3. **Decide** — 2 signals = watchlist brief, 3+ = trade-ready note with
   invalidation.
4. **Alert** — Telegram for urgent, Discord digest, with dedupe, a daily cap
   and low-value suppression.
5. **Harden** — rate limits, retries, caching, stale-feed handling and a daily
   cost cap, so the loop survives a quiet Sunday and a violent one alike.

## Run it

```bash
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py   # local test override
```

The output is deterministic: two runs produce byte-identical text, and the
program asserts the entry is 1–600 characters (the contest gate).

## License

MIT — see [LICENSE](LICENSE). SPDX-License-Identifier: MIT.
