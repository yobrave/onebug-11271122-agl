# agl alibi runner r47 — generator chain style
import hashlib
import json
import os
from pathlib import Path

TOP = 200


def steps():
    base = Path(__file__).resolve().parent
    yield (base / "entry.txt").read_text(encoding="utf-8")


def guard(line):
    if len(line) > TOP:
        raise SystemExit("alibi exceeds cap")
    if not line.strip():
        raise SystemExit("silent alibi")
    return line


def store(line):
    nook = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "nook")
    nook.mkdir(parents=True, exist_ok=True)
    (nook / "entry.txt").write_bytes(line.encode("utf-8"))
    return {"stamp": hashlib.sha224(line.encode("utf-8")).hexdigest()[:10], "chars": len(line), "nook": str(nook)}


if __name__ == "__main__":
    for line in steps():
        print(json.dumps(store(guard(line)), ensure_ascii=True))
