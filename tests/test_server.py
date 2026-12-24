import json

import numpy as np
import pytest
from fastapi.testclient import TestClient

from sarprospect import data as D
from sarprospect import pipeline as P
from sarprospect import server as S

BBOX = [50.60, 33.60, 50.70, 33.68]


def fake_layers(grid):
    """A synthetic ridge country with two crossing faults and a third strike."""
    rng = np.random.default_rng(0)
    r, c = np.indices(grid.shape)
    h, w = grid.shape
    img = 10 * np.log10(rng.gamma(8, 1 / 8, grid.shape)) - 12
    for a, b in ((0.8, 0.1 * h), (-0.9, 0.95 * h), (0.1, 0.5 * h)):
        img[np.abs(r - (a * c + b)) < 2.5] += 5
    dem = 1500 + 120 * np.sin(r / 9) * np.cos(c / 11)
    return img.astype("float32"), dem.astype("float32")


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setattr(S, "RUNS", tmp_path / "runs")
    monkeypatch.setattr(S, "CACHE", tmp_path / "cache")
    monkeypatch.setattr(D, "load_dem", lambda g, t: ({"dem": fake_layers(g)[1]}, []))
    monkeypatch.setattr(D, "load_palsar", lambda g, t: ({"palsar_hh": fake_layers(g)[0], "palsar_hv": fake_layers(g)[0] - 8}, []))
    monkeypatch.setattr(D, "load_sentinel1", lambda g, n, t: ({"s1_ascending": fake_layers(g)[0]}, []))
    return TestClient(S.app)


def finish(client, **body):
    r = client.post("/api/runs", json={"bbox": BBOX, "quality": "fast", **body})
    assert r.status_code == 200, r.text
    S.pool.submit(lambda: None).result(timeout=60)     # the single worker is free again
    return r.json()["id"]


def test_full_run_and_exports(client):
    i = finish(client)
    assert client.get(f"/api/runs/{i}").json()["state"] == "done", client.get(f"/api/runs/{i}").json()
    r = client.get(f"/api/runs/{i}/result").json()
    assert r["stats"]["lineaments"] >= 3 and r["targets"]
    w, s, e, n = BBOX
    for t in r["targets"]:
        assert w <= t["lon"] <= e and s <= t["lat"] <= n and 0 < t["score"] <= 100
    assert r["targets"][0]["score"] == 100
    assert [t["score"] for t in r["targets"]] == sorted((t["score"] for t in r["targets"]), reverse=True)
    for f in S.DOWNLOADS | {"score.png", "density.png", "sar_l.png"}:
        assert client.get(f"/api/runs/{i}/files/{f}").status_code == 200, f
    json.loads(client.get(f"/api/runs/{i}/files/targets.geojson").text)
    assert client.get("/api/runs").json()[0]["id"] == i


def test_check_against_sites(client, monkeypatch):
    i = finish(client)
    t = client.get(f"/api/runs/{i}/result").json()["targets"][0]
    site = {"lat": t["lat"], "lon": t["lon"], "name": "x", "status": "", "commodities": ["AU"], "url": ""}
    monkeypatch.setattr(D, "known_gold", lambda b: [site, {**site, "lat": 10.0}])
    r = client.get(f"/api/runs/{i}/check").json()
    assert r["n"] == 1 and r["score"]["auc"] > 0.95        # a site on the best target ranks at the top
    monkeypatch.setattr(D, "known_gold", lambda b: [])
    assert client.get(f"/api/runs/{i}/check").json()["n"] == 0


@pytest.mark.parametrize("bbox", [[50, 33, 52, 35], [50, 33, 50.01, 33.01], [51, 33, 50, 34], [50, 33, 50.2, 95]])
def test_bad_area_is_rejected(client, bbox):
    assert client.post("/api/runs", json={"bbox": bbox}).status_code == 422


def test_no_path_escape(client):
    for p in ("/api/runs/..%2f..%2fsarprospect/files/score.tif", "/api/runs/x/files/result.json", "/api/runs/..%5C..%5Cdata/result"):
        assert client.get(p).status_code == 404


def test_data_error_reaches_user(client, monkeypatch):
    def boom(g, t):
        raise D.DataError("پیام خطا")
    monkeypatch.setattr(D, "load_dem", boom)
    i = finish(client)
    assert client.get(f"/api/runs/{i}").json() == {"state": "error", "pct": 1, "msg": "پیام خطا"} or \
        client.get(f"/api/runs/{i}").json()["msg"] == "پیام خطا"


def test_grid_roundtrip():
    g = D.make_grid(BBOX)
    lon, lat = g.lonlat(120, 200)
    r, c = g.rowcol(float(lon), float(lat))
    assert abs(r - 120) < 1e-3 and abs(c - 200) < 1e-3
    assert D.make_grid([33.7, -25.2, 33.9, -25.0]).epsg == 32736


def test_evaluate_is_neutral_for_random_sites():
    g = D.make_grid(BBOX)
    rng = np.random.default_rng(1)
    aoi = g.aoi_mask()
    rr, cc = np.nonzero(aoi)
    k = rng.integers(0, len(rr), 300)
    sites = [dict(zip(("lon", "lat"), map(float, g.lonlat(rr[i], cc[i])))) for i in k]
    from scipy.ndimage import gaussian_filter
    m = {"aoi": aoi, "score": gaussian_filter(rng.random(g.shape), 10)}
    assert abs(P.evaluate(m, g, sites)["score"]["auc"] - 0.5) < 0.06


def test_targets_are_real_peaks_not_box_edges(client):
    """A hot spot just outside the box must not show up as a target on its border."""
    g = D.make_grid(BBOX)
    r, c = np.indices(g.shape)
    bump = lambda r0, c0: np.exp(-((r - r0) ** 2 + (c - c0) ** 2) / (2 * 25 ** 2))
    full = (bump(g.pad - 30, 200) + 0.7 * bump(220, 250)).astype("float32")
    aoi, z = g.aoi_mask(), np.zeros(g.shape, "float32")
    t = P.rank_targets(dict(grid=g, lines=[], pts=np.empty((0, 3)), dens=z, dist=z, relief=z, slope=z, dem=z, alt=None,
                            ref=aoi, full=full, score=np.where(aoi, full, 0), aoi=aoi), 10)
    assert len(t) == 1
    row, col = g.rowcol(t[0]["lon"], t[0]["lat"])
    assert abs(row - 220) < 3 and abs(col - 250) < 3


def test_offline_fails_fast_with_a_clear_message(monkeypatch):
    import httpx
    calls = []

    def down(*a, **k):
        calls.append(1)
        raise httpx.ConnectError("getaddrinfo failed")
    monkeypatch.setattr(D.httpx, "request", down)
    monkeypatch.setattr(D.time, "sleep", lambda s: None)
    monkeypatch.setattr(D, "read", lambda *a, **k: pytest.fail("must not try the slow route while offline"))
    with pytest.raises(D.Offline, match="اینترنت"):
        D._s1_scene({"id": "x", "assets": {}}, D.make_grid(BBOX))
    assert len(calls) == 3


def test_known_gold_falls_back_to_the_original_server(monkeypatch):
    gml = ("<x><gml:featureMember><gml:pos>35.7 -115.6</gml:pos><ms:site_name>Old</ms:site_name>"
           "<ms:code_list> AG AU</ms:code_list></gml:featureMember></x>")
    good = {"features": [
        {"geometry": {"coordinates": [-115.6, 35.7]}, "properties": {"SITE_NAME": "A", "DEV_STAT": None, "URL": "", "CODE_LIST": " AU"}},
        {"geometry": {"coordinates": [-115.6, 35.7]}, "properties": {"SITE_NAME": "B", "DEV_STAT": "", "URL": "", "CODE_LIST": " CAUX"}}]}

    class Reply:
        def __init__(self, body): self.body, self.text = body, gml
        def json(self): return self.body
    replies = {D.MRDS_COPY: Reply(good), D.MRDS: Reply(None)}
    monkeypatch.setattr(D, "_request", lambda m, url, **k: replies[url])
    assert [s["name"] for s in D.known_gold((0, 0, 1, 1))] == ["A"]
    replies[D.MRDS_COPY] = Reply({"error": {"code": 400}})
    assert [s["name"] for s in D.known_gold((0, 0, 1, 1))] == ["Old"]


def test_dem_uses_90m_where_the_30m_release_has_a_hole(monkeypatch):
    g = D.make_grid(BBOX)
    half = np.full(g.shape, np.nan, "float32")
    half[:, :100] = 30
    have = {"cop-dem-glo-30": [1], "cop-dem-glo-90": [1]}
    monkeypatch.setattr(D, "search", lambda name, bbox: have[name])
    monkeypatch.setattr(D, "_dem_tile", lambda it, grid, name: half if name.endswith("30") else np.full(g.shape, 90, "float32"))
    dem, src = D.load_dem(g, lambda f: None)
    assert dem["dem"][0, 0] == 30 and dem["dem"][0, 200] == 90 and len(src) == 2
    have["cop-dem-glo-30"] = []
    assert (D.load_dem(g, lambda f: None)[0]["dem"] == 90).all()
    have["cop-dem-glo-90"] = []
    with pytest.raises(D.DataError):
        D.load_dem(g, lambda f: None)
