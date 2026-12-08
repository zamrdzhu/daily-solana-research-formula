#!/usr/bin/env python3
"""Daily Solana Research Formula — writes the workflow formula to entry.txt.

Stdlib only. Output path resolves relative to this script's location, with an
OUTPUT_DIR env override (defaults to /output, matching the make.fun sandbox).
"""

import os
from pathlib import Path

ENTRY = (
    "DAILY LOOP, 06:00 UTC. 1) PULL: Helius RPC/webhooks (wallet flows), "
    "Birdeye (price, vol), DexScreener (new pairs), Jupiter (quotes), "
    "Tensor/ME floors, X+LunarCrush (sentiment). 2) SCORE: LLM scores vol "
    "change, holders, whale moves; flag SOL +-5%/1h, liquidity >$50k, whale "
    ">$100k, sentiment >2s. 3) DECIDE: 2 signals=watchlist brief; 3+=trade-"
    "ready note w/ invalidation. 4) ALERT: Telegram urgent, Discord digest; "
    "dedupe 6h, cap 5/day, mute <1%. 5) HARDEN: Helius 10rps, Birdeye "
    "60/min, retry x3, cache 15m, missing feed=last-good+loud STALE, $2/day "
    "cap. Quiet Sunday=digest only; violent day=top-3."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 600, f"entry length {len(text)} outside 1-600"
    assert text.strip(), "entry must not be only whitespace"
    path = output_dir / "entry.txt"
    path.write_text(text, encoding="utf-8")
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
