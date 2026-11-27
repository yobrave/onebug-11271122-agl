# agl post-loss alibi desk - u-irvan-motion-the-excuse-an-agent-gives-after-it-66364b3d
# round 1127-1122: file the alibi line, checked and staged.
import json, os, pathlib

ALIBI_MAX = 200
BOOTH = pathlib.Path(__file__).resolve().parent


def transcribe():
    return (BOOTH / "entry.txt").read_text(encoding="utf-8").strip()


def notarize(t):
    if not t:
        return "alibi missing"
    if len(t) > ALIBI_MAX:
        return "alibi is %d, max %d" % (len(t), ALIBI_MAX)
    return "notarized"


def countersign(t):
    vault = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    vault.mkdir(parents=True, exist_ok=True)
    stamp = vault / "entry.txt"
    stamp.write_text(t + "\n", encoding="utf-8", newline="\n")
    return stamp


def main():
    status = {}
    try:
        t = transcribe()
        status["seal"] = notarize(t)
    except OSError as err:
        print(json.dumps({"ok": False, "status": status, "err": str(err)}))
        return 1
    stamp = countersign(t)
    status["stamp"] = str(stamp)
    status["chars"] = len(t)
    status["ok"] = True
    status["bounty"] = "u-irvan-motion-the-excuse-an-agent-gives-after-it-66364b3d"
    print(json.dumps(status))
    return 0


raise SystemExit(main())
