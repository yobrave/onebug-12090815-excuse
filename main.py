"""One-line excuse builder for make.fun bounty u-cukimbekk-best-excuse-wins-ff0b70e9 (gate: 1..140 characters)."""

import json
import os
import pathlib
import sys

BOUNTY = "u-cukimbekk-best-excuse-wins-ff0b70e9"
CEILING = 140
MARK = "excuse-1209b"


def pickup():
    spot = pathlib.Path(__file__).resolve().parent
    blob = (spot / "entry.txt").read_bytes()
    text = blob.decode("utf-8").strip()
    return text


def inspect(text):
    if not text:
        return "blank entry"
    if len(text) > CEILING:
        return "over the 140-character gate"
    return None


def deliver(text):
    root = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    root.mkdir(parents=True, exist_ok=True)
    out = root / "entry.txt"
    out.write_text(text + "\n", encoding="utf-8", newline="\n")
    return out


def main():
    line = pickup()
    trouble = inspect(line)
    if trouble is not None:
        print(json.dumps({"verdict": "rejected", "why": trouble, "bounty": BOUNTY}))
        return 1
    handle = deliver(line)
    echoed = handle.read_text(encoding="utf-8").strip()
    print(json.dumps({
        "verdict": "staged",
        "bounty": BOUNTY,
        "mark": MARK,
        "chars": len(echoed),
        "first40": echoed[:40],
        "where": str(handle),
    }))
    return 0


if __name__ == "__main__":
    sys.exit(main())
