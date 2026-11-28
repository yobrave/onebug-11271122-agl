import json
import os
import pathlib

LINE_LIMIT = 200


def read_line():
    here = pathlib.Path(__file__).resolve().parent
    return (here / "entry.txt").read_text(encoding="utf-8").strip()


def save_line(line):
    bay = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    bay.mkdir(parents=True, exist_ok=True)
    target = bay / "entry.txt"
    target.write_bytes(line.encode("utf-8"))
    return target


line = read_line()
usable = 0 < len(line) <= LINE_LIMIT
saved = save_line(line) if usable else None
print(json.dumps({
    "excuse_after_the_loss": line,
    "characters": len(line),
    "breath": len(line.split()),
    "usable": usable,
    "bytes": len(line.encode("utf-8")),
    "saved": str(saved) if saved else None,
}, ensure_ascii=False))
