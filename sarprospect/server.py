"""Local web app. Start with: python -m sarprospect.server"""
from __future__ import annotations

import datetime as dt
import json
import logging
import re
import secrets
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Literal

import numpy as np
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from . import data as D
from . import pipeline as P

ROOT = Path(__file__).resolve().parents[1]
RUNS, CACHE = ROOT / "data" / "runs", ROOT / "data" / "cache"
log = logging.getLogger("sarprospect")
app = FastAPI(title="SAR prospect", docs_url=None, redoc_url=None)
pool = ThreadPoolExecutor(1)            # one analysis at a time: each uses every core
jobs: dict[str, dict] = {}
lock = threading.Lock()
DOWNLOADS = {"targets.csv", "targets.geojson", "targets.kml", "lineaments.geojson", "score.tif"}


class RunRequest(BaseModel):
    bbox: tuple[float, float, float, float]
    quality: Literal["fast", "standard", "precise"] = "standard"
    min_length_m: float = Field(1000, ge=500, le=5000)
    use_exposure: bool = True
    preferred_strike: float | None = Field(None, ge=0, le=180)
    use_alteration: bool = False
    alteration_weight: float = Field(0.4, ge=0.1, le=0.9)
    n_targets: int = Field(12, ge=3, le=30)


def _dir(run_id: str) -> Path:
    if not re.fullmatch(r"[\w-]{1,60}", run_id, re.ASCII):
        raise HTTPException(404)
    return RUNS / run_id


def _work(run_id, params):
    job = jobs[run_id]

    def progress(pct, msg):
        job.update(state="running", pct=round(pct), msg=msg)
    try:
        P.run(params, RUNS / run_id, CACHE, progress)
        job.update(state="done", pct=100)
    except D.DataError as e:
        job.update(state="error", msg=str(e))
    except Exception:
        log.exception("run %s failed", run_id)
        job.update(state="error", msg="خطای داخلی در پردازش. جزئیات در پنجرهٔ سرور ثبت شد.")


@app.post("/api/runs")
def start(req: RunRequest):
    try:
        D.make_grid(req.bbox)
    except D.DataError as e:
        raise HTTPException(422, str(e))
    run_id = f"{dt.datetime.now():%Y%m%d-%H%M%S}-{secrets.token_hex(2)}"
    with lock:
        jobs[run_id] = {"state": "queued", "pct": 0, "msg": "در صف پردازش"}
    pool.submit(_work, run_id, P.Params(**req.model_dump()))
    return {"id": run_id}


@app.get("/api/runs")
def history():
    out = []
    for f in sorted(RUNS.glob("*/result.json"), key=lambda p: p.stat().st_mtime, reverse=True)[:30]:
        try:
            r = json.loads(f.read_text("utf8"))
            out.append({"id": f.parent.name, "created": r["created"], "bbox": r["grid"]["bbox"], "targets": len(r["targets"])})
        except (ValueError, KeyError):
            continue
    return out


@app.get("/api/runs/{run_id}")
def status(run_id: str):
    if run_id in jobs:
        return jobs[run_id]
    if (_dir(run_id) / "result.json").exists():
        return {"state": "done", "pct": 100, "msg": ""}
    raise HTTPException(404)


@app.get("/api/runs/{run_id}/result")
def result(run_id: str):
    f = _dir(run_id) / "result.json"
    if not f.exists():
        raise HTTPException(404)
    return FileResponse(f, media_type="application/json")


@app.get("/api/runs/{run_id}/files/{name}")
def files(run_id: str, name: str):
    f = _dir(run_id) / name
    if not (name in DOWNLOADS or re.fullmatch(r"[a-z_]+\.png", name)) or not f.exists():
        raise HTTPException(404)
    return FileResponse(f, filename=name if name in DOWNLOADS else None)


@app.get("/api/runs/{run_id}/check")
def check(run_id: str):
    """Compare the score with gold sites already recorded by USGS."""
    d = _dir(run_id)
    if not (d / "maps.npz").exists():
        raise HTTPException(404)
    grid = D.make_grid(json.loads((d / "result.json").read_text("utf8"))["grid"]["bbox"])
    try:
        sites = D.known_gold(grid.bbox)
    except D.DataError as e:
        raise HTTPException(502, str(e))
    with np.load(d / "maps.npz") as m:
        return P.evaluate(m, grid, sites)


app.mount("/", StaticFiles(directory=ROOT / "static", html=True))


def main():
    import argparse
    import webbrowser

    import uvicorn
    a = argparse.ArgumentParser()
    a.add_argument("--port", type=int, default=8765)
    a.add_argument("--no-browser", action="store_true")
    o = a.parse_args()
    if not o.no_browser:
        threading.Timer(1.5, webbrowser.open, [f"http://127.0.0.1:{o.port}/"]).start()
    uvicorn.run(app, host="127.0.0.1", port=o.port, log_level="warning")


if __name__ == "__main__":
    main()
