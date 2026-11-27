import json
import os
import pathlib

BASE = pathlib.Path(__file__).resolve().parent
FIELD = "excuse"
CEILING = 200
STAMP = "agl-1128-round3"


def pull_source():
    text = (BASE / "entry.txt").read_text(encoding="utf-8")
    if STAMP not in text and not text.strip():
        raise ValueError("source vanished")
    return text


def build_receipt(text):
    issues = []
    if not text.strip():
        issues.append("blank")
    if len(text) > CEILING:
        issues.append("over_limit")
    return {FIELD: text, "chars": len(text), "issues": issues, "stamp": STAMP}


def deliver(receipt, folder):
    target = pathlib.Path(folder)
    target.mkdir(parents=True, exist_ok=True)
    placed = target / "entry.txt"
    with placed.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(receipt[FIELD])
    return placed


def main():
    receipt = build_receipt(pull_source())
    spot = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    placed = deliver(receipt, spot)
    echo = placed.read_text(encoding="utf-8")
    print(json.dumps({
        "receipt": receipt,
        "delivered_to": str(placed),
        "echo_matches": echo == receipt[FIELD],
    }))


if __name__ == "__main__":
    main()
