"""ETH Tomorrow: Sharpest Price Call Wins $3 — make.fun entry.

Writes one short ETH price forecast for tomorrow (Dec 6, 2026) as plain
text to /output/entry.txt: the price call, the thesis behind it, and the
level at which the idea is wrong. Python stdlib only, no network,
deterministic: the entry is a fixed string written verbatim.
"""

import os

ENTRY = (
    "ETH $1,385 by end of Dec 6. Friday's record $3.76B liquidation flush "
    "drove ETH from $1,560 to a $1,243 low and exhausted sellers: funding "
    "reset, leveraged longs are wiped out, and the $1,243-$1,300 shelf "
    "held twice. The snapback is already underway -- ETH reclaimed $1,293 "
    "off the low -- and weekend short-covering plus dip buyers point it "
    "toward $1,380-$1,400 prior support. Wrong if ETH closes below "
    "$1,243: that breaks the shelf and opens $1,180."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
