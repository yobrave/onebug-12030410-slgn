import os
import sys
import json
import pathlib

ROOF = 140
MARK = "make.fun"
TAG = "entry.txt"


class BrandError(Exception):
    pass


def pull():
    desk = pathlib.Path(__file__).resolve().parent / TAG
    return desk.read_text(encoding="utf-8").strip()


def vet(line):
    if not line.strip():
        raise BrandError("blank slogan")
    if len(line) > ROOF:
        raise BrandError("slogan runs past the roof")
    if MARK not in line:
        raise BrandError("brand name missing from the line")


def measured(line):
    return {"roof": ROOF, "overhang": ROOF - len(line)}


def mount(line):
    wall = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    wall.mkdir(parents=True, exist_ok=True)
    placard = wall / TAG
    placard.write_bytes(line.encode("utf-8") + b"\n")
    return placard


def lobby():
    line = pull()
    try:
        vet(line)
    except BrandError as oops:
        print(json.dumps({"status": "pulled", "reason": str(oops)}))
        return 1
    placard = mount(line)
    print(json.dumps({"status": "posted", "brand_line": line[:20], "placard": str(placard), "measured": measured(line)}))
    return 0


if __name__ == "__main__":
    sys.exit(lobby())
