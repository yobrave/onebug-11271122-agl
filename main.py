# agl r2 — excuse gate, ternary + pathlib style
import json
import os
import pathlib

BOUNTY_CAP = 200


def read_excuse():
    p = pathlib.Path(__file__).resolve().parent / "entry.txt"
    return p.read_text(encoding="utf-8").strip()


def classify(line):
    ok = (1 <= len(line) <= BOUNTY_CAP) if line else False
    return "seated" if ok else "held-at-door", len(line)


def write_out(line):
    d = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    d.mkdir(parents=True, exist_ok=True)
    (d / "entry.txt").write_text(line, encoding="utf-8")


def main():
    excuse = read_excuse()
    write_out(excuse)
    status, n = classify(excuse)
    print(json.dumps({"status": status, "chars": n, "cap": BOUNTY_CAP}))


if __name__ == "__main__":
    main()
