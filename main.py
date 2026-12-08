"""Solana 24h-low call: one pinned line, deterministic, stdlib only.

Market read, 8 Dec 2026 ~19:00 UTC: SOL about $60.65, fading after a
rejection at the $62.80 high of 7 Dec. The day's low so far is $58.76,
and the wider slide ran from $73.65 on 1 Dec down to $53.95 on 5 Dec,
so the bounce is still inside a downtrend. The call below says the
slide resumes, breaks the day's low, and probes back toward the
5 Dec breakdown area instead of holding the bounce.
"""

import hashlib
import os
import sys

ENTRY = "$57.42 — SOL breaks the $58.76 low after the $62.80 rejection, sliding back toward the Dec 5 breakdown zone."
EXPECTED_SHA256 = "b579dd1767b0d0990628c70ea3bd21f8a9d3337ca48eb731e8ec48cf949e162a"
EXPECTED_BYTES = 110
OUT_PATH = "/output/entry.txt"


def main() -> int:
    data = ENTRY.encode("utf-8")
    digest = hashlib.sha256(data).hexdigest()
    if not 1 <= len(ENTRY) <= 180:
        print(f"entry is {len(ENTRY)} chars, outside the 1-180 gate", file=sys.stderr)
        return 1
    if EXPECTED_SHA256 and digest != EXPECTED_SHA256:
        print(f"sha256 mismatch: got {digest}", file=sys.stderr)
        return 1
    if EXPECTED_BYTES >= 0 and len(data) != EXPECTED_BYTES:
        print(f"byte count mismatch: got {len(data)}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "wb") as f:
        f.write(data)
    print(f"wrote {len(data)} bytes to {OUT_PATH} sha256={digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
