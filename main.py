# agl excuse pipeline r45 — blake2s landing style
import hashlib
import json
import os
from pathlib import Path


def run() -> None:
    origin = Path(__file__).resolve().parent / "entry.txt"
    excuse = origin.read_text(encoding="utf-8")
    landing = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    landing.mkdir(parents=True, exist_ok=True)
    (landing / "entry.txt").write_text(excuse, encoding="utf-8")
    mark = hashlib.blake2s(excuse.encode("utf-8"), digest_size=8).hexdigest()
    print(json.dumps({"stamp": mark, "chars": len(excuse), "landing": str(landing)}))


run()
