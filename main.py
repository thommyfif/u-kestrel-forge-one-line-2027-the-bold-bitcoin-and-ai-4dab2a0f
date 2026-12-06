"""One Line, 2027: The Bold Bitcoin and AI Call — entry program.

Writes one bold, checkable prediction tying Bitcoin and AI to 2027
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

Python 3 stdlib only. The output file is chmodded 0644; no directory
is ever chmodded.

Grounding at build time (6 Dec 2026 ~18:30 WIB): BTC $45,008
(+2.64% / 24h) after the 5/12 crash to $42,270; network hashrate
~1,000 EH/s (blockchain.info 30-day chart). The line stakes a
specific mechanism — AI data centres outbidding miners for power —
with a named threshold (700 EH/s) and a date (1 Jul 2027).
"""

import os
import sys

LINE = (
    "By 1 Jul 2027, AI data centres will draw more power than all "
    "Bitcoin miners combined, and network hashrate will fall under "
    "700 EH/s as rigs convert to AI compute."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = LINE.strip()
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    for token in ("Bitcoin", "AI", "2027", "700 EH/s"):
        if token not in text:
            print(f"entry lost required token: {token}", file=sys.stderr)
            return 1
    if not 1 <= len(text) <= 180:
        print(f"entry is {len(text)} chars, gate needs 1-180", file=sys.stderr)
        return 1
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
