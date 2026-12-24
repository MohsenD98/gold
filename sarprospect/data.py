"""Free satellite data access: STAC search, URL signing and windowed reads.

Everything is read anonymously from Microsoft Planetary Computer. Crops are cut and
scaled to 8 bits on their server (about 1 MB per radar pass instead of 10-20 MB), and
the original COG is read directly when that service is unavailable.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import io
import math
import os
import threading
import time
import warnings
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from pathlib import Path

os.environ.setdefault("GDAL_DISABLE_READDIR_ON_OPEN", "EMPTY_DIR")
os.environ.setdefault("CPL_VSIL_CURL_ALLOWED_EXTENSIONS", ".tif,.tiff")
os.environ.setdefault("GDAL_HTTP_TIMEOUT", "40")
os.environ.setdefault("GDAL_HTTP_CONNECTTIMEOUT", "10")
os.environ.setdefault("GDAL_HTTP_MAX_RETRY", "3")
os.environ.setdefault("GDAL_HTTP_RETRY_DELAY", "1")
os.environ.setdefault("GDAL_HTTP_MULTIPLEX", "YES")

import httpx
import numpy as np
import rasterio
import rasterio.errors
from PIL import Image
from pyproj import Transformer
from rasterio.enums import Resampling
from rasterio.transform import from_bounds, from_origin
from rasterio.vrt import WarpedVRT
from rasterio.warp import reproject
from shapely.geometry import box, shape
from shapely.ops import unary_union

# Pixels without data in any scene stay NaN; crops carry their position separately.
# (Set once here: catch_warnings is not safe in the download threads.)
warnings.filterwarnings("ignore", "All-NaN slice|Mean of empty slice", RuntimeWarning)
warnings.filterwarnings("ignore", category=rasterio.errors.NotGeoreferencedWarning)

API = "https://planetarycomputer.microsoft.com/api"
MRDS = "https://mrdata.usgs.gov/services/wfs/mrds"
MRDS_COPY = ("https://services.arcgis.com/v01gqwM5QqNysAAi/ArcGIS/rest/services/"
             "Mineral_Resources_Data_System_MRDS_Compact_Version/FeatureServer/0/query")
UA = {"User-Agent": "sar-prospect/0.1"}
PAD_M = 1500.0  # extra margin so filters have no edge effects inside the AOI
MIN_SIDE_KM, MAX_SIDE_KM = 4.0, 50.0


class DataError(RuntimeError):
    """A problem worth showing to the user as is."""


class Offline(DataError):
    """No connection at all: retrying another route is pointless."""


# ---------------------------------------------------------------- grid
@dataclass(frozen=True)
class Grid:
    bbox: tuple[float, float, float, float]  # requested lon/lat box
    epsg: int
    res: float
    x0: float
    y1: float
    width: int
    height: int
    pad: int

    @property
    def transform(self):
        return from_origin(self.x0, self.y1, self.res, self.res)

    @property
    def shape(self):
        return self.height, self.width

    @property
    def bounds(self):
        return (self.x0, self.y1 - self.height * self.res,
                self.x0 + self.width * self.res, self.y1)

    def lonlat(self, row, col):
        """Pixel-centre row/col to lon, lat."""
        t = Transformer.from_crs(self.epsg, 4326, always_xy=True)
        return t.transform(self.x0 + (np.asarray(col) + 0.5) * self.res,
                           self.y1 - (np.asarray(row) + 0.5) * self.res)

    def rowcol(self, lon, lat):
        t = Transformer.from_crs(4326, self.epsg, always_xy=True)
        x, y = t.transform(lon, lat)
        return ((self.y1 - np.asarray(y)) / self.res - 0.5,
                (np.asarray(x) - self.x0) / self.res - 0.5)

    def aoi_mask(self):
        m = np.zeros(self.shape, bool)
        p = self.pad
        m[p:self.height - p, p:self.width - p] = True
        return m


def make_grid(bbox) -> Grid:
    w, s, e, n = map(float, bbox)
    if not (-180 <= w < e <= 180 and -80 <= s < n <= 80):
        raise DataError("مختصات محدوده معتبر نیست.")
    lon, lat = (w + e) / 2, (s + n) / 2
    epsg = (32600 if lat >= 0 else 32700) + min(60, int((lon + 180) // 6) + 1)
    x0, y0, x1, y1 = Transformer.from_crs(4326, epsg, always_xy=True).transform_bounds(w, s, e, n)
    side = max(x1 - x0, y1 - y0) / 1000
    if side > MAX_SIDE_KM:
        raise DataError(f"محدوده خیلی بزرگ است ({side:.0f} کیلومتر). هر ضلع حداکثر {MAX_SIDE_KM:.0f} کیلومتر باشد.")
    if min(x1 - x0, y1 - y0) / 1000 < MIN_SIDE_KM:
        raise DataError(f"محدوده خیلی کوچک است. هر ضلع حداقل {MIN_SIDE_KM:.0f} کیلومتر باشد.")
    res = 20.0 if side <= 32 else 30.0
    pad = int(PAD_M / res)
    x0 = math.floor(x0 / res) * res - pad * res
    y1 = math.ceil(y1 / res) * res + pad * res
    width = math.ceil((x1 - x0) / res) + pad
    height = math.ceil((y1 - y0) / res) + pad
    return Grid((w, s, e, n), epsg, res, x0, y1, width, height, pad)


# ---------------------------------------------------------------- STAC
def _request(method, url, tries=4, timeout=40, **kw):
    err = None
    for i in range(tries):
        try:
            r = httpx.request(method, url, headers=UA, timeout=timeout, follow_redirects=True, **kw)
            if r.status_code in (429, 500, 502, 503, 504):
                raise httpx.HTTPError(f"HTTP {r.status_code}")
            r.raise_for_status()
            return r
        except httpx.HTTPError as e:
            err = e
            if isinstance(e, httpx.HTTPStatusError):
                break
            if isinstance(e, httpx.ConnectError) and i == 2:
                raise Offline("اتصال اینترنت برقرار نیست یا سرور داده در دسترس نیست. اتصال را بررسی کنید و دوباره شروع کنید؛ داده‌های کامل‌شده ذخیره مانده‌اند.") from e
            if i < tries - 1:
                time.sleep(1.5 * 2 ** i)
    raise DataError(f"ارتباط با سرور داده برقرار نشد: {err}")


def search(collection, bbox, datetime=None, query=None, limit=250, max_items=500):
    body = {"collections": [collection], "bbox": list(bbox), "limit": limit}
    if datetime:
        body["datetime"] = datetime
    if query:
        body["query"] = query
    url, out = f"{API}/stac/v1/search", []
    while url and len(out) < max_items:
        d = _request("POST", url, json=body).json()
        out += d["features"]
        nxt = next((l for l in d.get("links", []) if l["rel"] == "next"), None)
        if not nxt or not d["features"]:
            break
        url, body = nxt["href"], nxt.get("body", body)
    return out


_tokens: dict[str, tuple[str, float]] = {}
_token_lock = threading.Lock()


def sign(collection, href):
    with _token_lock:
        tok, exp = _tokens.get(collection, ("", 0))
        if time.time() > exp:
            tok = _request("GET", f"{API}/sas/v1/token/{collection}").json()["token"]
            _tokens[collection] = (tok, time.time() + 1500)
    return f"{href}?{tok}"


# ---------------------------------------------------------------- reads
def crop(collection, item, grid: Grid, assets, bands, decode=None, multiband=False):
    """Server-side crop. bands: up to three (expression, low, high); returns float32 arrays.

    Each expression is scaled to 0..255, so the step is (high - low) / 255. That is far
    below radar speckle (0.14 dB) and band-ratio noise. A byte of 0 means "below range or no
    data", unless decode merges the bytes into one array itself. With multiband, bands of
    an asset are named ASSET_b1, ASSET_b2 and so on.
    """
    x0, y0, x1, y1 = grid.bounds
    t = Transformer.from_crs(grid.epsg, 4326, always_xy=True)
    w, s, e, n = t.transform_bounds(x0, y0, x1, y1)
    W = math.ceil((e - w) * 111320 * math.cos(math.radians((s + n) / 2)) / grid.res)
    H = math.ceil((n - s) * 110900 / grid.res)
    use = list(bands) + [(f"0*{assets[0]}", 0, 1)] * (3 - len(bands) if len(bands) == 2 else 0)
    r = _request("GET", f"{API}/data/v1/item/bbox/{w:.6f},{s:.6f},{e:.6f},{n:.6f}/{W}x{H}.png", params={
        "collection": collection, "item": item["id"], "assets": list(assets), "asset_as_band": str(not multiband).lower(),
        "expression": ";".join(b[0] for b in use), "rescale": [f"{b[1]},{b[2]}" for b in use],
        "resampling": "bilinear"})
    img = np.asarray(Image.open(io.BytesIO(r.content)))
    if img.ndim != 3 or img.shape[-1] != len(use) + 1:
        raise DataError(f"پاسخ نامعتبر از سرور برش تصویر ({collection})")
    src_t = from_bounds(w, s, e, n, img.shape[1], img.shape[0])
    if decode:
        planes = [np.where(img[..., -1] > 0, decode(img.astype("float32")), np.nan)]
    else:
        planes = [np.where((img[..., -1] > 0) & (img[..., i] > 0), lo + img[..., i] * ((hi - lo) / 255.0), np.nan)
                  for i, (_, lo, hi) in enumerate(bands)]
    out = []
    for a in planes:
        dst = np.full(grid.shape, np.nan, "float32")
        reproject(a.astype("float32"), dst, src_transform=src_t, src_crs=4326, src_nodata=np.nan,
                  dst_transform=grid.transform, dst_crs=grid.epsg, dst_nodata=np.nan,
                  resampling=Resampling.bilinear)
        out.append(dst)
    return out


def read(collection, href, grid: Grid, nodata=None, resampling=Resampling.average, **open_kw):
    """Warp one COG band onto the grid; returns float32 with NaN for nodata."""
    err = None
    for i in range(3):
        try:
            with rasterio.open(sign(collection, href), **open_kw) as src:
                nd = nodata if nodata is not None else src.nodata
                with WarpedVRT(src, crs=grid.epsg, transform=grid.transform, width=grid.width,
                               height=grid.height, resampling=resampling, src_nodata=nd,
                               nodata=nd if nd is not None else -32768.0,
                               dtype="float32") as vrt:
                    a = vrt.read(1)
            a[a == (nd if nd is not None else -32768.0)] = np.nan
            return a
        except rasterio.errors.RasterioError as e:
            err = e
            time.sleep(1 + 2 * i)
    raise DataError(f"خواندن تصویر ماهواره‌ای ناموفق بود ({collection}): {err}")


def _mosaic(arrays):
    out = arrays[0]
    for a in arrays[1:]:
        out = np.where(np.isnan(out), a, out)
    return out


def _run(tasks, tick, workers=6):
    """Run {key: callable} concurrently; returns {key: result}."""
    out = {}
    with ThreadPoolExecutor(workers) as ex:
        futs = {ex.submit(f): k for k, f in tasks.items()}
        try:
            for f in as_completed(futs):
                out[futs[f]] = f.result()
                tick(len(out) / len(futs))
        except BaseException:
            for f in futs:
                f.cancel()
            raise
    return out


def _spread(items, n):
    """n items evenly spaced through a list."""
    if len(items) <= n:
        return items
    return [items[round(i * (len(items) - 1) / (n - 1))] for i in range(n)] if n > 1 else [items[-1]]


# ---------------------------------------------------------------- products
def _s1_passes(grid, n):
    """Pick n passes per look direction, each from a single repeat orbit."""
    aoi = box(*grid.bbox)
    today = dt.date.today()
    items = search("sentinel-1-rtc", grid.bbox,
                   f"{today - dt.timedelta(days=540)}/{today}", max_items=750)
    if not items:  # older acquisitions still describe the same rocks
        items = search("sentinel-1-rtc", grid.bbox, max_items=750)
    groups = defaultdict(lambda: defaultdict(list))
    for it in items:
        p = it["properties"]
        if not {"vv", "vh"} <= set(it["assets"]):
            continue
        groups[p["sat:orbit_state"]][(p["sat:relative_orbit"], p["datetime"][:10])].append(it)
    chosen = {}
    for state, passes in groups.items():
        by_orbit = defaultdict(list)
        for (orbit, day), its in passes.items():
            cov = unary_union([shape(i["geometry"]) for i in its]).intersection(aoi).area / aoi.area
            by_orbit[orbit].append((day, cov, its))
        def quality(ps):
            top = max(c for _, c, _ in ps)
            return (round(top, 2), sum(c > top - 0.02 for _, c, _ in ps))
        orbit = max(by_orbit, key=lambda o: quality(by_orbit[o]))
        top = max(c for _, c, _ in by_orbit[orbit])
        if top < 0.6:
            continue
        good = sorted((p for p in by_orbit[orbit] if p[1] > top - 0.02), key=lambda p: p[0])
        chosen[state] = _spread(good, n)
    return chosen


def _s1_scene(item, grid):
    """Mean of VV and VH in dB."""
    try:
        return crop("sentinel-1-rtc", item, grid, ("vv", "vh"), [("5*log10(vv*vh)", -34, 2)])[0]
    except Offline:
        raise
    except DataError:
        vv, vh = (read("sentinel-1-rtc", item["assets"][p]["href"], grid, overview_level=0) for p in ("vv", "vh"))
        return 0.5 * (_db(vv) + _db(vh))


def load_sentinel1(grid, n, tick):
    """C-band: per look direction, the temporal median of n passes."""
    chosen = _s1_passes(grid, n)
    tasks = {(state, day, j): (lambda it=it: _s1_scene(it, grid))
             for state, passes in chosen.items() for day, _, its in passes for j, it in enumerate(its)}
    if not tasks:
        return {}, []
    got = _run(tasks, tick, 8)
    out, meta = {}, []
    for state, passes in chosen.items():
        stack = [_mosaic([got[(state, day, j)] for j in range(len(its))]) for day, _, its in passes]
        out[f"s1_{state}"] = _nanmedian(stack)
        meta.append({"source": "Sentinel-1 RTC", "band": "C", "look": state,
                     "dates": [d for d, _, _ in passes]})
    return out, meta


def _palsar_scene(item, grid):
    """HH, HV gamma0 in dB. 10 log10(DN^2) - 83.0 (JAXA PALSAR-2 mosaic description)."""
    try:
        return crop("alos-palsar-mosaic", item, grid, ("HH", "HV"),
                    [("20*log10(HH)-83", -32, 6), ("20*log10(HV)-83", -40, -2)])
    except Offline:
        raise
    except DataError:
        out = []
        for p in ("HH", "HV"):
            dn = read("alos-palsar-mosaic", item["assets"][p]["href"], grid, nodata=0)
            out.append(_db(np.where(dn > 1, dn, np.nan) ** 2) - 83.0)
        return out


def load_palsar(grid, tick):
    """L-band: multi-year power average of the JAXA 25 m yearly mosaics."""
    items = search("alos-palsar-mosaic", grid.bbox)
    by_year = defaultdict(list)
    for it in items:
        if {"HH", "HV"} <= set(it["assets"]):
            by_year[(it["properties"].get("datetime") or it["properties"]["start_datetime"])[:4]].append(it)
    years = sorted(by_year)[-5:]
    if not years:
        return {}, []
    tasks = {(y, j): (lambda it=it: _palsar_scene(it, grid)) for y in years for j, it in enumerate(by_year[y])}
    for j, it in enumerate(by_year[years[-1]]):
        if "mask" in it["assets"]:
            tasks[("mask", j)] = lambda h=it["assets"]["mask"]["href"]: read(
                "alos-palsar-mosaic", h, grid, nodata=0, resampling=Resampling.nearest)
    got = _run(tasks, tick, 6)
    out = {}
    for i, pol in enumerate(("hh", "hv")):
        power = [10 ** (_mosaic([got[(y, j)][i] for j in range(len(by_year[y]))]) / 10) for y in years]
        out[f"palsar_{pol}"] = _db(_nanmean(power))
    masks = [got[k] for k in got if k[0] == "mask"]
    if masks:
        out["palsar_mask"] = np.nan_to_num(_mosaic(masks)).astype("float32")
    return out, [{"source": "ALOS-2 PALSAR-2 mosaic", "band": "L", "look": "mosaic", "dates": years}]


def _dem_tile(item, grid, collection="cop-dem-glo-30"):
    """Elevation in metres, sent as two bytes: whole 40 m steps plus the remainder (0.16 m)."""
    try:
        return crop(collection, item, grid, ("data",),
                    [("floor((data+500)/40)", 0, 255), ("(data+500)-40*floor((data+500)/40)", 0, 40)],
                    decode=lambda v: v[..., 0] * 40 + v[..., 1] * (40 / 255) - 500)[0]
    except Offline:
        raise
    except DataError:
        return read(collection, item["assets"]["data"]["href"], grid, resampling=Resampling.bilinear)


def load_dem(grid, tick):
    """30 m elevation; the 90 m version fills tiles the 30 m release leaves out (e.g. NW Iran)."""
    dem, sources = None, []
    for res in (30, 90):
        name = f"cop-dem-glo-{res}"
        items = search(name, grid.bbox)
        if items:
            got = _run({j: (lambda it=it: _dem_tile(it, grid, name)) for j, it in enumerate(items)}, tick, 2)
            part = _mosaic([got[j] for j in sorted(got)])
            dem = part if dem is None else _mosaic([dem, part])
            sources.append({"source": f"Copernicus DEM GLO-{res}", "band": "-", "look": "-", "dates": []})
        if dem is not None and np.isnan(dem).mean() < 0.02:
            break
    if dem is None:
        raise DataError("برای این محدوده مدل ارتفاعی پیدا نشد. شاید محدوده روی دریا باشد.")
    return {"dem": dem}, sources


def _s2_scene(item, grid):
    """Iron oxide ratio B4/B2, clay ratio B11/B12, and NDVI (1 where too dark to trust)."""
    # Processing baseline >= 04.00 adds an offset of 1000 DN that would bias ratios.
    o = 1000 if float(item["properties"].get("s2:processing_baseline") or 0) >= 4 else 0
    b = {k: f"({k}-{o})" for k in ("B02", "B04", "B08", "B11", "B12")}
    return crop("sentinel-2-l2a", item, grid, tuple(b), [
        (f"{b['B04']}/{b['B02']}", 0.6, 4.0), (f"{b['B11']}/{b['B12']}", 0.7, 2.6),
        (f"where(({b['B12']}>500)&({b['B08']}>600),({b['B08']}-{b['B04']})/({b['B08']}+{b['B04']}),1)", -0.3, 1.0)])


def load_sentinel2(grid, tick, n=3):
    """Optional optical bands: median reflectance of the clearest high-sun dates."""
    aoi = box(*grid.bbox)
    today = dt.date.today()
    items = search("sentinel-2-l2a", grid.bbox, f"{today - dt.timedelta(days=900)}/{today}",
                   {"eo:cloud_cover": {"lt": 8}}, max_items=750)
    days = defaultdict(list)
    for it in items:
        days[(it["properties"]["datetime"][:10], it["properties"].get("sat:relative_orbit"))].append(it)
    ranked = []
    for (day, _), its in days.items():
        cov = unary_union([shape(i["geometry"]) for i in its]).intersection(aoi).area / aoi.area
        zen = np.mean([i["properties"].get("s2:mean_solar_zenith", 45) for i in its])
        cc = np.mean([i["properties"]["eo:cloud_cover"] for i in its])
        ranked.append((round(cov, 1), -(zen + 2 * cc), day, its))
    ranked.sort(key=lambda r: r[:3], reverse=True)
    ranked = ranked[:n]
    if not ranked:
        return {}, []
    got = _run({(d, j): (lambda it=it: _s2_scene(it, grid))
                for _, _, d, its in ranked for j, it in enumerate(its)}, tick, 4)
    out = {}
    for i, name in enumerate(("iron", "clay", "ndvi")):
        out[f"s2_{name}"] = _nanmedian([_mosaic([got[(d, j)][i] for j in range(len(its))]) for _, _, d, its in ranked])
    return out, [{"source": "Sentinel-2 L2A", "band": "optical", "look": "-",
                  "dates": sorted(r[2] for r in ranked)}]


def _nanmedian(stack):
    return np.nanmedian(np.stack(stack), axis=0).astype("float32")


def _nanmean(stack):
    return np.nanmean(np.stack(stack), axis=0).astype("float32")


def _db(power):
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(power > 0, 10 * np.log10(power), np.nan).astype("float32")


# ---------------------------------------------------------------- cache
def cached(cache_dir: Path, name, grid, params, loader, tick):
    """Keep composites on disk so changing analysis settings needs no download."""
    import json
    key = hashlib.sha1(json.dumps([name, [round(v, 5) for v in grid.bbox], grid.res, params]).encode()).hexdigest()[:16]
    path = cache_dir / f"{name}_{key}.npz"
    if path.exists():
        try:
            with np.load(path, allow_pickle=False) as z:
                meta = json.loads(str(z["__meta__"]))
                tick(1.0)
                return {k: z[k] for k in z.files if k != "__meta__"}, meta
        except (OSError, ValueError, KeyError):
            path.unlink(missing_ok=True)
    layers, meta = loader()
    if layers:
        cache_dir.mkdir(parents=True, exist_ok=True)
        tmp = path.with_suffix(f".{threading.get_ident()}.tmp.npz")
        np.savez(tmp, __meta__=json.dumps(meta), **layers)
        os.replace(tmp, path)
    return layers, meta


# ---------------------------------------------------------------- known occurrences
def known_gold(bbox):
    """Gold records of the USGS MRDS database inside a lon/lat box.

    The copy USGS keeps on ArcGIS Online is asked first: the original server is often down.
    """
    try:
        return _mrds_copy(bbox)
    except Offline:
        raise
    except (DataError, ValueError, KeyError):
        return _mrds_original(bbox)


def _mrds_copy(bbox):
    out, offset = [], 0
    while True:
        d = _request("GET", MRDS_COPY, tries=2, timeout=20, params={
            "where": "CODE_LIST LIKE '%AU%'", "geometry": ",".join(f"{v:.5f}" for v in bbox),
            "geometryType": "esriGeometryEnvelope", "spatialRel": "esriSpatialRelIntersects",
            "inSR": 4326, "outSR": 4326, "outFields": "SITE_NAME,DEV_STAT,URL,CODE_LIST",
            "orderByFields": "OBJECTID", "resultOffset": offset, "f": "geojson"}).json()
        feats = d["features"]        # an error reply has no features: KeyError, then the original server
        for f in feats:
            p, (lon, lat) = f["properties"], f["geometry"]["coordinates"][:2]
            codes = (p["CODE_LIST"] or "").split()
            if "AU" in codes:
                out.append({"lat": lat, "lon": lon, "name": (p["SITE_NAME"] or "").strip(),
                            "status": p["DEV_STAT"] or "", "commodities": codes, "url": p["URL"] or ""})
        more = d.get("exceededTransferLimit") or d.get("properties", {}).get("exceededTransferLimit")
        if not more or not feats:
            return out
        offset += len(feats)


def _mrds_original(bbox):
    import re
    r = _request("GET", MRDS, tries=2, timeout=20, params={
        "service": "WFS", "version": "1.1.0", "request": "GetFeature", "typeName": "mrds",
        "maxFeatures": "3000", "bbox": ",".join(f"{v:.5f}" for v in bbox)})
    out = []
    for m in r.text.split("<gml:featureMember>")[1:]:
        def g(tag):
            f = re.search(f"<ms:{tag}>(.*?)</ms:{tag}>", m, re.S)
            return f[1].strip() if f else ""
        pos = re.search(r"<gml:pos>\s*([-\d.]+)\s+([-\d.]+)", m)
        codes = g("code_list").split()
        if pos and "AU" in codes:
            out.append({"lat": float(pos[1]), "lon": float(pos[2]), "name": g("site_name"),
                        "status": g("dev_stat"), "commodities": codes, "url": g("url")})
    return out
