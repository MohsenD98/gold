"""End-to-end run: download, analyse, rank targets, write map layers and exports."""
from __future__ import annotations

import csv
import datetime as dt
import json
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict, dataclass
from pathlib import Path
from xml.sax.saxutils import escape

import numpy as np
import rasterio
from PIL import Image
from pyproj import Transformer
from rasterio.features import shapes
from rasterio.warp import Resampling, calculate_default_transform, reproject
from scipy import ndimage as ndi
from skimage.feature import peak_local_max

from . import analysis as A
from . import data as D

PASSES = {"fast": 4, "standard": 8, "precise": 14}


@dataclass
class Params:
    bbox: tuple[float, float, float, float]
    quality: str = "standard"
    min_length_m: float = 1000.0
    use_exposure: bool = True
    preferred_strike: float | None = None
    use_alteration: bool = False
    alteration_weight: float = 0.4
    n_targets: int = 12


def run(params: Params, out_dir: Path, cache_dir: Path, progress=lambda pct, msg: None) -> dict:
    out_dir.mkdir(parents=True, exist_ok=True)
    grid = D.make_grid(params.bbox)
    layers, sources, warnings = {}, [], []

    n = PASSES[params.quality]
    jobs = {"dem": (None, 1, lambda t: D.load_dem(grid, t)),
            "palsar": (None, 2, lambda t: D.load_palsar(grid, t)),
            "s1": (n, 4, lambda t: D.load_sentinel1(grid, n, t))}
    if params.use_alteration:
        jobs["s2"] = (None, 2, lambda t: D.load_sentinel2(grid, t))
    label = {"dem": "مدل ارتفاعی", "palsar": "رادار باند L (ALOS-2)", "s1": "رادار باند C (Sentinel-1)",
             "s2": "تصویر نوری (Sentinel-2)"}
    done = dict.fromkeys(jobs, 0.0)
    total = sum(j[1] for j in jobs.values())

    def fetch(name):
        key, _, load = jobs[name]

        def tick(f):
            done[name] = f
            left = "، ".join(label[k] for k in jobs if done[k] < 1)
            progress(1 + 73 * sum(done[k] * jobs[k][1] for k in jobs) / total, f"دریافت {left}" if left else "دریافت کامل شد")
        tick(0.0)
        got = D.cached(cache_dir, name, grid, key, lambda: load(tick), tick)
        tick(1.0)
        return got

    with ThreadPoolExecutor(len(jobs)) as ex:      # network bound: fetch every source at once
        for got, meta in ex.map(fetch, jobs):
            layers.update(got)
            sources += meta

    # ---- radar views used for structure
    views = {}
    for state in ("ascending", "descending"):
        if f"s1_{state}" in layers:
            views[f"C-{state}"] = layers[f"s1_{state}"]
    if "palsar_hh" in layers:
        v = 0.5 * (layers["palsar_hh"] + layers["palsar_hv"])
        m = layers.get("palsar_mask")
        if m is not None:  # 100 layover, 150 shadow, 50 water
            v = np.where(np.isin(m, (50, 100, 150)), np.nan, v)
        views["L"] = v
    if not views:
        raise D.DataError("برای این محدوده تصویر راداری رایگان پیدا نشد.")
    if len(views) == 1:
        warnings.append("فقط یک دید راداری در دسترس بود؛ احتمال خطای جهت دید بیشتر است.")
    elif not {"C-ascending", "C-descending"} <= set(views):
        warnings.append("Sentinel-1 فقط از یک جهت این منطقه را تصویربرداری کرده؛ بعضی امتدادها ممکن است کم‌تر دیده شوند.")

    progress(76, "استخراج خطواره‌ها از تصاویر راداری")
    expo, relief, slope = A.exposure(layers["dem"], grid.res)
    steep = ndi.binary_dilation(slope > 40, iterations=2)
    lines, view_names = A.extract_lineaments(views, grid.res, params.min_length_m, blocked=steep)
    aoi = grid.aoi_mask()

    progress(88, "محاسبهٔ تراکم، تقاطع‌ها و امتیاز")
    pts = A.intersections(lines, extend_px=500 / grid.res)
    dens, cross, dist = A.density_maps(lines, pts, grid.shape, grid.res, preferred=params.preferred_strike)
    ref = aoi & (expo > 0.3) if params.use_exposure and (aoi & (expo > 0.3)).mean() > 0.02 else aoi
    exposed_share = float((expo[aoi] > 0.3).mean())
    if exposed_share < 0.15:
        warnings.append("بیشتر این محدوده دشت یا پوشیده از رسوب است. رادار ساختار زیر رسوبات ضخیم را نمی‌بیند و نتیجه ضعیف است.")
    structure = A.structural_score(dens, cross, dist, expo, ref, params.use_exposure)
    score, alt = structure, None
    if params.use_alteration:
        alt = A.alteration(layers, ref) if "s2_iron" in layers else None
        if alt is None:
            warnings.append("پوشش گیاهی یا ابر مانع نقشهٔ دگرسانی شد؛ امتیاز فقط بر پایهٔ رادار است.")
        else:
            alt["zone"] = A.ramp(ndi.gaussian_filter(alt["score"], 250 / grid.res), ref, 40, 99.5)
            score = A.combine(structure, alt["zone"], params.alteration_weight)
    full = ndi.gaussian_filter(score, 120 / grid.res).astype("float32")   # includes the margin
    score = np.where(aoi, full, 0)
    if not lines:
        warnings.append("هیچ خطوارهٔ قابل اعتمادی پیدا نشد.")

    progress(93, "رتبه‌بندی اهداف و ساخت لایه‌های نقشه")
    ctx = dict(grid=grid, lines=lines, pts=pts, dens=dens, dist=dist, relief=relief, slope=slope,
               dem=layers["dem"], alt=alt, ref=ref, score=score, full=full, aoi=aoi)
    targets = rank_targets(ctx, params.n_targets) if lines else []

    overlays = write_overlays(out_dir, grid, views, layers, score, dens, alt, aoi)
    write_geotiff(out_dir / "score.tif", grid, np.where(aoi, score, np.nan))
    np.savez_compressed(out_dir / "maps.npz", score=score, structure=structure, dens=dens, expo=expo,
                        aoi=aoi, **({"alter": alt["zone"]} if alt else {}))
    lin = lineaments_geojson(grid, lines)
    (out_dir / "lineaments.geojson").write_text(json.dumps(lin, ensure_ascii=False), encoding="utf8")
    write_exports(out_dir, targets)
    ref_strikes = np.zeros(18)
    for l in lines:
        ref_strikes[int(l.strike // 10) % 18] += l.length * grid.res / 1000
    result = {
        "params": asdict(params), "created": dt.datetime.now().isoformat(timespec="seconds"),
        "grid": {"epsg": grid.epsg, "res": grid.res, "bbox": grid.bbox},
        "sources": sources, "views": view_names, "warnings": warnings,
        "stats": {"lineaments": len(lines), "total_km": round(float(sum(l.length for l in lines)) * grid.res / 1000, 1),
                  "crossings": int(len(pts)), "exposed_share": round(exposed_share, 3),
                  "all_views_share": round(float(np.mean([l.support > 0.99 for l in lines])), 3) if lines else 0},
        "rose": [round(float(v), 2) for v in ref_strikes],
        "overlays": overlays, "targets": targets,
    }
    (out_dir / "result.json").write_text(json.dumps(result, ensure_ascii=False), encoding="utf8")
    progress(100, "تمام شد")
    return result


# ---------------------------------------------------------------- targets
def rank_targets(c, n):
    g, score = c["grid"], c["score"]
    top = float(score.max())
    if top < 0.05:
        return []
    # Peaks are sought with the margin included: a value that only tops out because the
    # box was cut there is the flank of something outside, not a target.
    peaks = peak_local_max(c["full"], min_distance=max(3, int(1200 / g.res)), threshold_abs=max(0.05, 0.35 * top),
                           exclude_border=False)
    peaks = [p for p in peaks if c["aoi"][tuple(p)]][:n]
    if not peaks:
        return []
    top = float(score[tuple(peaks[0])])
    vals = np.sort(score[c["ref"]])
    out = []
    to_ll = Transformer.from_crs(g.epsg, 4326, always_xy=True)
    rr, cc = np.indices(score.shape, sparse=True)
    for k, (r, q) in enumerate(peaks, 1):
        near = (rr - r) ** 2 + (cc - q) ** 2 <= (1200 / g.res) ** 2
        blob, _ = ndi.label((score >= 0.8 * score[r, q]) & near)
        zone = blob == blob[r, q]
        poly = max((s for s, v in shapes(zone.astype("uint8"), mask=zone, transform=g.transform) if v),
                   key=lambda s: len(s["coordinates"][0]))
        ring = [[round(v, 6) for v in to_ll.transform(x, y)] for x, y in poly["coordinates"][0]]
        lon, lat = g.lonlat(r, q)
        rad = 1000 / g.res
        local = [l for l in c["lines"] if _seg_dist(l, r, q) <= rad]
        w = np.array([l.length * l.support for l in local])
        a2 = np.radians([2 * l.strike for l in local])
        strike = float(np.degrees(np.arctan2((w * np.sin(a2)).sum(), (w * np.cos(a2)).sum())) / 2 % 180) if local else None
        focus = float(np.hypot((w * np.sin(a2)).sum(), (w * np.cos(a2)).sum()) / w.sum()) if local else 0
        p = c["pts"]
        t = {"id": k, "lat": round(float(lat), 6), "lon": round(float(lon), 6),
             "score": round(float(100 * score[r, q] / top)),
             "percentile": round(float(100 * np.searchsorted(vals, score[r, q]) / max(len(vals), 1)), 1),
             "area_km2": round(float(zone.sum() * g.res ** 2 / 1e6), 2),
             "density": round(float(c["dens"][r, q]), 2),
             "crossings_1km": int((np.hypot(p[:, 0] - r, p[:, 1] - q) <= rad).sum()) if len(p) else 0,
             "major_dist_m": int(c["dist"][r, q]) if c["dist"][r, q] < 1e5 else None,
             "strike": round(strike) if strike is not None and focus > 0.3 else None,
             "support": round(float(np.average([l.support for l in local], weights=[l.length for l in local])), 2) if local else 0,
             "elevation": int(np.nan_to_num(c["dem"][r, q])), "slope": int(c["slope"][r, q]),
             "relief": int(c["relief"][r, q]), "polygon": ring}
        if c["alt"]:
            t["alteration"] = round(float(100 * c["alt"]["zone"][r, q]))
        out.append(t)
    return out


def _seg_dist(l, r, c):
    d = np.array([l.r1 - l.r0, l.c1 - l.c0])
    t = np.clip(((r - l.r0) * d[0] + (c - l.c0) * d[1]) / max(d @ d, 1e-9), 0, 1)
    return float(np.hypot(l.r0 + t * d[0] - r, l.c0 + t * d[1] - c))


def lineaments_geojson(grid, lines):
    feats = []
    for l in lines:
        lon, lat = grid.lonlat([l.r0, l.r1], [l.c0, l.c1])
        feats.append({"type": "Feature",
                      "geometry": {"type": "LineString", "coordinates": [[round(float(x), 6), round(float(y), 6)] for x, y in zip(lon, lat)]},
                      "properties": {"km": round(l.length * grid.res / 1000, 2), "strike": round(l.strike),
                                     "support": round(l.support, 2), "views": l.views}})
    return {"type": "FeatureCollection", "features": feats}


# ---------------------------------------------------------------- files
def write_geotiff(path, grid, a):
    with rasterio.open(path, "w", driver="GTiff", width=grid.width, height=grid.height, count=1, dtype="float32",
                       crs=grid.epsg, transform=grid.transform, nodata=np.nan, compress="deflate") as f:
        f.write(a.astype("float32"), 1)


def write_exports(out, targets):
    keys = ["id", "lat", "lon", "score", "percentile", "area_km2", "density", "crossings_1km", "major_dist_m",
            "strike", "support", "elevation", "slope", "relief"]
    if targets and "alteration" in targets[0]:
        keys.append("alteration")
    with open(out / "targets.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, keys, extrasaction="ignore")
        w.writeheader()
        w.writerows(targets)
    fc = {"type": "FeatureCollection", "features": [
        {"type": "Feature", "geometry": {"type": "Polygon", "coordinates": [t["polygon"]]},
         "properties": {k: t.get(k) for k in keys}} for t in targets]}
    (out / "targets.geojson").write_text(json.dumps(fc), encoding="utf8")
    marks = "".join(
        f"<Placemark><name>T{t['id']} ({t['score']})</name><description>"
        + escape(f"score {t['score']}/100, density {t['density']} km/km2, crossings within 1 km: {t['crossings_1km']}")
        + f"</description><Point><coordinates>{t['lon']},{t['lat']}</coordinates></Point></Placemark>" for t in targets)
    (out / "targets.kml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?><kml xmlns="http://www.opengis.net/kml/2.2"><Document>'
        f"<name>SAR structural targets</name>{marks}</Document></kml>", encoding="utf8")


def _stretch(a, ok, lo=1, hi=99):
    v = a[ok & np.isfinite(a)]
    if not v.size:
        return np.zeros(a.shape, "uint8")
    p, q = np.percentile(v, [lo, hi])
    return (np.clip((np.nan_to_num(a, nan=p) - p) / max(q - p, 1e-6), 0, 1) * 255).astype("uint8")


# one hue, light to dark, more opaque as the value grows
AMBER = [(0, (255, 236, 179, 0)), (.25, (255, 224, 130, 70)), (.5, (255, 193, 40, 150)),
         (.75, (240, 140, 0, 205)), (1, (178, 74, 0, 235))]
TEAL = [(0, (178, 235, 242, 0)), (.3, (128, 222, 234, 60)), (.6, (0, 172, 193, 160)), (1, (0, 96, 100, 230))]
VIOLET = [(0, (225, 190, 231, 0)), (.3, (206, 147, 216, 60)), (.6, (156, 39, 176, 160)), (1, (90, 10, 120, 230))]


def _colour(x, stops):
    p = [s[0] for s in stops]
    return np.stack([np.interp(x, p, [s[1][i] for s in stops]) for i in range(4)], -1).astype("uint8")


def write_overlays(out, grid, views, layers, score, dens, alt, aoi):
    """Reproject to Web Mercator so images line up exactly with the base map."""
    t, w, h = calculate_default_transform(grid.epsg, 3857, grid.width, grid.height, *grid.bounds)
    ll = Transformer.from_crs(3857, 4326, always_xy=True)
    west, north = ll.transform(t.c, t.f)
    east, south = ll.transform(t.c + w * t.a, t.f + h * t.e)
    bounds = [[south, west], [north, east]]
    res = []

    def save(name, title, rgba):
        dst = np.zeros((4, h, w), "uint8")
        src = np.where(aoi[None], np.moveaxis(rgba, -1, 0), 0).astype("uint8")
        for i in range(4):
            reproject(src[i], dst[i], src_transform=grid.transform, src_crs=grid.epsg, dst_transform=t, dst_crs=3857,
                      resampling=Resampling.nearest if i == 3 else Resampling.bilinear)
        Image.fromarray(np.moveaxis(dst, 0, -1)).save(out / f"{name}.png", optimize=False, compress_level=4)
        res.append({"name": name, "title": title, "bounds": bounds})

    def grey(a):
        g = _stretch(a, aoi)
        return np.stack([g, g, g, np.where(np.isfinite(a), 255, 0).astype("uint8")], -1)

    top = max(float(score.max()), 1e-6)
    save("score", "امتیاز ساختاری" if alt is None else "امتیاز ترکیبی", _colour(score / top, AMBER))
    save("density", "تراکم خطواره", _colour(np.clip(dens / max(np.percentile(dens[aoi], 99.8), 1e-6), 0, 1), TEAL))
    if alt:
        save("alteration", "دگرسانی (نوری)", _colour(alt["zone"], VIOLET))
    c = [views[k] for k in ("C-ascending", "C-descending") if k in views]
    if c and "L" in views:
        bands = [layers["palsar_hh"], layers["palsar_hv"], D._nanmean(c)]
        ok = np.isfinite(bands[0]) & np.isfinite(bands[2])
        save("sar_rgb", "ترکیب رنگی رادار (L-HH, L-HV, C)",
             np.stack([_stretch(b, aoi) for b in bands] + [np.where(ok, 255, 0).astype("uint8")], -1))
    names = {"C-ascending": "رادار باند C، صعودی", "C-descending": "رادار باند C، نزولی", "L": "رادار باند L"}
    for k, a in views.items():
        save("sar_" + k.lower().replace("-", "_"), names[k], grey(a))
    return res


# ---------------------------------------------------------------- check against known sites
def evaluate(maps, grid: D.Grid, sites, radius_m=500.0):
    """Where do known sites fall in the score distribution? 0.5 is what chance gives.

    Site coordinates are often off by hundreds of metres, so both the sites and the
    background use the maximum score within radius_m.
    """
    aoi = maps["aoi"]
    n = int(round(radius_m / grid.res))
    y, x = np.ogrid[-n:n + 1, -n:n + 1]
    disk = x * x + y * y <= n * n
    px = []
    for s in sites:
        r, c = grid.rowcol(s["lon"], s["lat"])
        r, c = int(round(float(r))), int(round(float(c)))
        if 0 <= r < aoi.shape[0] and 0 <= c < aoi.shape[1] and aoi[r, c]:
            px.append((r, c, s))
    out = {"n": len(px)}
    for name in ("score", "structure", "expo", "alter"):
        if name not in maps or not px:
            continue
        m = ndi.maximum_filter(np.where(aoi, maps[name], 0), footprint=disk)
        bg = np.sort(m[aoi][::7])
        q = [0.5 * (np.searchsorted(bg, m[r, c], "left") + np.searchsorted(bg, m[r, c], "right")) / len(bg) for r, c, _ in px]
        out[name] = {"auc": round(float(np.mean(q)), 3), "ranks": [round(float(v), 3) for v in q]}
    out["sites"] = [s | {"rank": round(100 * out["score"]["ranks"][i])} for i, (_, _, s) in enumerate(px)] if px else []
    return out
