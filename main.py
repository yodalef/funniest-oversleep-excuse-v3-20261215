"""Entry for the oversleeping-excuse one-liner contest.

Writes a single excuse line to entry.txt inside the output directory,
after confirming it fits the contest's character ceiling.
"""

import os
import sys

CEILING = 120

# The joke: the alarms were set, but the dream did the whole morning
# routine, so there was nothing left for the real morning to do.
EXCUSE = (
    "I set three alarms for 6:30, then dreamed I was up, showered, "
    "and commuting, so my brain clocked the shift as done."
)


def main() -> int:
    if not 1 <= len(EXCUSE) <= CEILING:
        print(f"excuse is {len(EXCUSE)} chars, outside 1..{CEILING}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")
    print(f"wrote {len(EXCUSE)} characters to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
