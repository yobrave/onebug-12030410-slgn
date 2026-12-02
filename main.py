import json, os, pathlib
from dataclasses import dataclass

ROOF = 140


@dataclass
class Slogan:
    body: str

    @classmethod
    def harvest(cls):
        src = pathlib.Path(__file__).resolve().parent / "entry.txt"
        return cls(src.read_text(encoding="utf-8").strip())

    def lawful(self):
        return 0 < len(self.body) <= ROOF

    def ship(self, dest):
        d = pathlib.Path(dest)
        d.mkdir(parents=True, exist_ok=True)
        (d / "entry.txt").write_bytes(self.body.encode("utf-8") + b"\n")


def main():
    s = Slogan.harvest()
    assert s.lawful(), "slogan empty or past roof"
    s.ship(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    print(json.dumps({"chars": len(s.body), "state": "shipped", "mark": "slgn-r62"}))


if __name__ == "__main__":
    main()
