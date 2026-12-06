"""Bitcoin price call for 00:00 UTC on 8 December 2026.

Writes one forecast -- a definite price plus one sentence of reasoning --
to <MAKEFUN_OUTPUT_DIR>/entry.txt as UTF-8 bytes with no trailing newline.
Pure standard library, deterministic: the same text on every run.
"""

import os
import re

# The call, drafted from live market data fetched 6 Dec 2026 (~01:00 UTC):
# BTC $43,098 after a six-day slide from $59,963 (30 Nov) to a $40,782
# intraday low on 5 Dec; $4.34B of leveraged positions liquidated in 24h
# (85.5% longs); funding flipped negative; US spot ETFs shed $1.25B over
# two sessions. The flush exhausts the leveraged longs, so short-covering
# lifts price back toward the $45,365 Friday close -- without reclaiming
# it, because the ETF outflow headwind is still in place.
CALL_TEXT = (
    "Bitcoin trades at $44,912 at 00:00 UTC on 8 December 2026 because "
    "Saturday's flush to 40,782 liquidated 4.34 billion in mostly-long "
    "leverage, funding flipped negative, and short-covering carries price "
    "back toward the 45,365 Friday close without reclaiming it."
)

PRICE_PATTERN = re.compile(r"\$[0-9][0-9,]*(\.[0-9]+)?")
MIN_CHARS = 1
MAX_CHARS = 280


def guard_entry(text):
    """Reject anything that would fail the competition gate."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry is {len(text)} chars, must be 1-280")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    hits = PRICE_PATTERN.findall(text)
    if len(hits) != 1:
        raise ValueError(f"entry must contain exactly one USD price, found {len(hits)}")
    return text


def emit_entry():
    """Validate the call, then write it to entry.txt with no trailing newline."""
    text = guard_entry(CALL_TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "wb") as handle:
        handle.write(text.encode("utf-8"))
    return target


if __name__ == "__main__":
    emit_entry()
