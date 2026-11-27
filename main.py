"""r44 agl entry: the post-loss excuse line, cap 200, generator pipeline."""

import json
import os
from pathlib import Path

BOUNTY = "u-irvan-motion-the-excuse-an-agent-gives-after-it-66364b3d"
CEILING = 200

def steps():
    yield "read", (Path(__file__).resolve().parent / "entry.txt").read_text(encoding="utf-8").strip()
    line = (Path(__file__).resolve().parent / "entry.txt").read_text(encoding="utf-8").strip()
    yield "checked", bool(line) and len(line) <= CEILING
    if line and len(line) <= CEILING:
        bay = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
        bay.mkdir(parents=True, exist_ok=True)
        (bay / "entry.txt").write_text(line + "\n", encoding="utf-8", newline="\n")
        yield "placed", str(bay)

def run():
    state = dict(steps())
    if not state.get("checked"):
        print(json.dumps({"staged": False, "line_len": len(state.get("read", "")), "bounty": BOUNTY}))
        raise SystemExit(2)
    print(json.dumps({"staged": True, "staged_at": state.get("placed"), "line_len": len(state.get("read", ""))}))

run()

RETRY_NOTE = "loss owned, no blame"
print(json.dumps({"note": RETRY_NOTE}))

STAMP = "r44-agl"
print(json.dumps({"stamp": STAMP, "final": True}))
