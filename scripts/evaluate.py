"""Blind check: do known USGS gold sites score higher than the rest of their area?

Areas are drawn at random (fixed seed) from the arid western US, keeping cells where
MRDS lists at least MIN_SITES gold sites. AUC 0.5 is chance. "expo" is the baseline:
bare local relief, i.e. "mines are in the hills".
"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from sarprospect import data as D, pipeline as P

REGION, SIZE, MIN_SITES = (-119.5, 33.5, -113.0, 40.0), 0.2, 8
OUT = ROOT / "data" / "eval"


def one(job):
    i, bbox, sites = job
    try:
        P.run(P.Params(tuple(bbox), quality="fast", use_alteration=True), OUT / f"cell{i}", ROOT / "data" / "cache")
        with np.load(OUT / f"cell{i}" / "maps.npz") as m:
            e = P.evaluate(m, D.make_grid(bbox), sites)
        return {"bbox": bbox, "n": e["n"], **{k: e[k]["auc"] for k in ("structure", "expo", "alter", "score") if k in e},
                "ranks": e["structure"]["ranks"]}
    except Exception as x:
        return {"bbox": bbox, "error": repr(x)[:300]}


if __name__ == "__main__":
    want = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    rng, jobs = np.random.default_rng(0), []
    while len(jobs) < want:
        w, s = rng.uniform(REGION[0], REGION[2] - SIZE), rng.uniform(REGION[1], REGION[3] - SIZE)
        b = [round(float(v), 3) for v in (w, s, w + SIZE, s + SIZE)]
        sites = D.known_gold(b)
        print("cell", b, "gold sites", len(sites), flush=True)
        if len(sites) >= MIN_SITES:
            jobs.append((len(jobs), b, sites))
    res = []
    with ProcessPoolExecutor(3) as ex:
        for r in ex.map(one, jobs):
            res.append(r)
            print({k: v for k, v in r.items() if k != "ranks"}, flush=True)
    good = [r for r in res if "error" not in r]
    for k in ("structure", "expo", "alter", "score"):
        v = [r[k] for r in good if k in r]
        if v:
            print(f"{k:10s} mean AUC {np.mean(v):.3f}  range {min(v):.2f}-{max(v):.2f}  cells {len(v)}")
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "summary.json").write_text(json.dumps(res, indent=1))
