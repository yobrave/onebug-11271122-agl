import json, os, pathlib

class Excuse:
    CEILING = 200

    def __init__(self):
        self.home = pathlib.Path(__file__).resolve().parent
        self.line = (self.home / "entry.txt").read_text(encoding="utf-8").strip()

    def plausible(self):
        return 0 < len(self.line) <= self.CEILING

    def breath(self):
        return len(self.line.split())

    def deliver(self):
        bay = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
        bay.mkdir(parents=True, exist_ok=True)
        (bay / "entry.txt").write_bytes(self.line.encode("utf-8"))
        return {"excuse": self.line, "plausible": self.plausible(), "n": len(self.line), "breath": self.breath()}

if __name__ == "__main__":
    print(json.dumps(Excuse().deliver()))
