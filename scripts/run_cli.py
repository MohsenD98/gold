"""Run one area from the command line: run_cli.py W S E N [--quality fast] [--alteration]"""
import argparse, json, sys, time
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from sarprospect import data as D, pipeline as P

a = argparse.ArgumentParser()
a.add_argument("bbox", nargs=4, type=float)
a.add_argument("--quality", default="standard", choices=P.PASSES)
a.add_argument("--alteration", action="store_true")
a.add_argument("--out", type=Path, default=ROOT / "data" / "runs" / time.strftime("cli-%Y%m%d-%H%M%S"))
o = a.parse_args()
sys.stdout.reconfigure(encoding="utf-8")
t, last = time.time(), [""]
def show(p, m):
    if m != last[0]:
        last[0] = m
        print(f"[{time.time()-t:5.1f}s] {p:3.0f}% {m}", flush=True)
r = P.run(P.Params(tuple(o.bbox), quality=o.quality, use_alteration=o.alteration), o.out, ROOT / "data" / "cache", show)
print(json.dumps({k: r[k] for k in ("stats", "views", "warnings", "rose")}, ensure_ascii=False))
for x in r["targets"][:6]:
    print({k: v for k, v in x.items() if k != "polygon"})
print("->", o.out)
