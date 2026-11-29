from pathlib import Path
import json
import os
import sys

BOUNTY = "u-irvan-motion-the-excuse-an-agent-gives-after-it-66364b3d"
LIMIT = 200
SOURCE_NAME = "entry.txt"


def load_line():
    src = Path(__file__).resolve().parent / SOURCE_NAME
    return src.read_bytes().decode("utf-8").strip()


def audit(text):
    faults = []
    if not text or text.isspace():
        faults.append("blank")
    if len(text) > LIMIT:
        faults.append("too_long")
    if "\n" in text or "\r" in text:
        faults.append("multiline")
    return faults


def deliver(text, target):
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_bytes(text.encode("utf-8"))


def main():
    line = load_line()
    faults = audit(line)
    if faults:
        print(json.dumps({"ok": False, "bounty": BOUNTY, "faults": faults}))
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    deliver(line, out_dir)
    print(json.dumps({"ok": True, "bounty": BOUNTY, "chars": len(line)}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
