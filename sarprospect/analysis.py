"""Structural analysis of radar images: lineaments, their density and a fuzzy score.

Angles are strikes: degrees clockwise from north, in [0, 180).
Pixel coordinates are (row, col); row grows southwards.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
import scipy.fft as sfft
from scipy import ndimage as ndi
from scipy.spatial import cKDTree

N_ANGLES = 24
SIGMA_ALONG_M, SIGMA_ACROSS_M = 240.0, 45.0
HIGH, LOW = 1.8, 1.2     # thresholds on filter energy, in multiples of its median
SUPPORT_LEVEL = 1.45      # energy at which a single radar view "sees" a lineament
ANGLE_TOL = 15.0


def angle_diff(a, b):
    """Smallest difference between two strikes, 0..90."""
    d = np.abs(np.asarray(a, float) - b) % 180
    return np.minimum(d, 180 - d)


# ---------------------------------------------------------------- filtering
def normalise(img, res, valid=None):
    """Local contrast normalisation so bright hills and dark plains weigh the same."""
    ok = np.isfinite(img) if valid is None else np.isfinite(img) & valid
    if ok.mean() < 0.05:
        return None
    lo, hi = np.percentile(img[ok], [0.5, 99.5])
    x = np.where(ok, np.clip(np.nan_to_num(img), lo, hi), 0.0).astype("float32")
    w, s = ok.astype("float32"), 900.0 / res
    n = np.maximum(ndi.gaussian_filter(w, s), 1e-3)
    mean = ndi.gaussian_filter(x, s) / n
    r = np.where(ok, x - mean, 0)
    std = np.sqrt(ndi.gaussian_filter(r * r, s) / n)
    # The floor keeps featureless plains from being amplified into false texture.
    return np.where(ok, r / np.maximum(std, np.median(std[ok])), 0).astype("float32")


def oriented_energy(img, res):
    """Elongated edge+line filters; returns energy[angle, row, col] over its median."""
    h, w = img.shape
    H, W = sfft.next_fast_len(h + 64, real=True), sfft.next_fast_len(w + 64, real=True)
    F = sfft.rfft2(img, (H, W), workers=-1)
    fr, fc = np.fft.fftfreq(H)[:, None], np.fft.rfftfreq(W)[None, :]
    su, sv = SIGMA_ALONG_M / res, max(SIGMA_ACROSS_M / res, 1.2)
    out = np.empty((N_ANGLES, h, w), "float32")
    for k in range(N_ANGLES):
        az = np.pi * k / N_ANGLES
        fu = fc * np.sin(az) - fr * np.cos(az)
        fv = fc * np.cos(az) + fr * np.sin(az)
        g = np.exp(-2 * np.pi ** 2 * ((su * fu) ** 2 + (sv * fv) ** 2))
        d1, d2 = 2 * np.pi * fv * g, (2 * np.pi * fv) ** 2 * g
        e = sfft.irfft2(F * (1j * d1 / np.sqrt(np.mean(d1 ** 2))), (H, W), workers=-1)[:h, :w]
        l = sfft.irfft2(F * (d2 / np.sqrt(np.mean(d2 ** 2))), (H, W), workers=-1)[:h, :w]
        out[k] = np.sqrt(e * e + l * l)
    m = np.median(out[:, ::4, ::4].max(axis=0))
    return out / max(m, 1e-6)


# ---------------------------------------------------------------- lineaments
@dataclass
class Lineament:
    r0: float
    c0: float
    r1: float
    c1: float
    strength: float
    support: float = 1.0          # fraction of radar views that show it
    views: list = field(default_factory=list)

    @property
    def length(self):
        return float(np.hypot(self.r1 - self.r0, self.c1 - self.c0))

    @property
    def strike(self):
        return float(np.degrees(np.arctan2(self.c1 - self.c0, -(self.r1 - self.r0))) % 180)

    def points(self, step=1.0):
        n = max(2, int(self.length / step) + 1)
        return np.linspace(self.r0, self.r1, n), np.linspace(self.c0, self.c1, n)


def _thin(best, theta):
    """Non-maximum suppression across the strike."""
    az = np.radians(theta)
    dr, dc = np.sin(az), np.cos(az)
    r, c = np.indices(best.shape, dtype="float32")
    keep = np.ones(best.shape, bool)
    for s in (1.0, -1.0):
        keep &= best >= ndi.map_coordinates(best, [r + s * dr, c + s * dc], order=1, mode="nearest")
    return keep


def _fit(rc, wt):
    """Weighted principal axis: endpoints and rms distance from the line."""
    mu = np.average(rc, axis=0, weights=wt)
    d = rc - mu
    _, vec = np.linalg.eigh((d * wt[:, None]).T @ d)
    t, off = d @ vec[:, 1], d @ vec[:, 0]
    a, b = mu + t.min() * vec[:, 1], mu + t.max() * vec[:, 1]
    return a, b, float(np.sqrt(np.average(off ** 2, weights=wt))), t


def _emit(rc, wt, min_len, out, depth=0):
    a, b, rms, t = _fit(rc, wt)
    if np.hypot(*(b - a)) < min_len:
        return
    if rms > 1.8 and depth < 4:      # bent: split and fit both halves
        for half in (t < 0, t >= 0):
            if half.sum() >= 5:
                _emit(rc[half], wt[half], min_len, out, depth + 1)
        return
    if len(rc) < 0.5 * np.hypot(*(b - a)):   # mostly gaps
        return
    out.append(Lineament(*map(float, (*a, *b)), float(wt.mean())))


def trace(best, theta, min_len, blocked=None):
    """Grow straight chains of ridge pixels with a consistent strike."""
    ridge = _thin(best, theta) & (best > LOW)
    if blocked is not None:
        ridge &= ~blocked
    ridge[[0, 1, -1, -2], :] = False
    ridge[:, [0, 1, -1, -2]] = False
    rr, cc = np.nonzero(ridge)
    st, th = best[rr, cc], theta[rr, cc]
    W = best.shape[1]
    index = {int(k): i for i, k in enumerate(rr * W + cc)}
    near = [dr * W + dc for dr in range(-2, 3) for dc in range(-2, 3) if dr or dc]
    keys, th2 = (rr * W + cc).tolist(), np.radians(2 * th)
    cx, sy = np.cos(th2).tolist(), np.sin(th2).tolist()
    used = bytearray(len(keys))
    cos_tol = np.cos(np.radians(2 * ANGLE_TOL))
    out = []
    for i in np.argsort(-st):
        i = int(i)
        if st[i] < HIGH:
            break
        if used[i]:
            continue
        used[i] = 1
        region, X, Y, q = [i], cx[i], sy[i], 0
        while q < len(region):
            k = keys[region[q]]
            q += 1
            for d in near:
                j = index.get(k + d)
                if j is None or used[j]:
                    continue
                if (cx[j] * X + sy[j] * Y) >= cos_tol * (X * X + Y * Y) ** 0.5:
                    used[j] = 1
                    region.append(j)
                    X += cx[j]
                    Y += sy[j]
        if len(region) >= 0.4 * min_len:
            ix = np.array(region)
            _emit(np.column_stack([rr[ix], cc[ix]]).astype(float), st[ix].astype(float), min_len, out)
    return out


def _link(lines, gap, max_angle=8.0, max_offset=3.0):
    """Join collinear pieces separated by short gaps (valleys, thin cover)."""
    lines = sorted(lines, key=lambda l: -l.length)
    for _ in range(4):
        if len(lines) < 2:
            break
        ends = np.array([[(l.r0, l.c0), (l.r1, l.c1)] for l in lines]).reshape(-1, 2)
        pairs = cKDTree(ends).query_pairs(gap)
        gone, merged = set(), []
        for a, b in sorted(pairs, key=lambda p: float(np.hypot(*(ends[p[0]] - ends[p[1]])))):
            i, j = a // 2, b // 2
            if i == j or i in gone or j in gone:
                continue
            p, q = lines[i], lines[j]
            if angle_diff(p.strike, q.strike) > max_angle:
                continue
            far = ends[[a ^ 1, b ^ 1]]
            d = far[1] - far[0]
            L = float(np.hypot(*d))
            if L < max(p.length, q.length) + 0.5 * min(p.length, q.length):
                continue                          # side by side, not end to end
            off = np.abs((ends[[a, b]] - far[0]) @ np.array([-d[1], d[0]])) / L
            if off.max() > max_offset:
                continue
            w = p.length + q.length
            merged.append(Lineament(*far[0], *far[1], (p.strength * p.length + q.strength * q.length) / w))
            gone |= {i, j}
        if not merged:
            break
        lines = [l for k, l in enumerate(lines) if k not in gone] + merged
    return lines


def _dedupe(lines, shape, dist=3):
    """Drop a line that runs alongside a longer one with the same strike."""
    painted = np.full((3, *shape), np.nan, "float32")
    keep = []
    for l in sorted(lines, key=lambda l: -l.length):
        r, c = (np.rint(v).astype(int) for v in l.points())
        ok = (r >= 0) & (c >= 0) & (r < shape[0]) & (c < shape[1])
        r, c = r[ok], c[ok]
        if not len(r):
            continue
        with np.errstate(invalid="ignore"):
            hit = (angle_diff(painted[:, r, c], l.strike) < 14).any(axis=0)
        if hit.mean() > 0.5:
            continue
        keep.append(l)
        slot = len(keep) % 3
        for dr in range(-dist, dist + 1):
            for dc in range(-dist, dist + 1):
                if dr * dr + dc * dc <= dist * dist:
                    painted[slot, np.clip(r + dr, 0, shape[0] - 1), np.clip(c + dc, 0, shape[1] - 1)] = l.strike
    return keep


def extract_lineaments(images, res, min_len_m=1000.0, blocked=None):
    """images: {view name: 2-D radar image in dB}. Returns lineaments and view names."""
    total, views = None, {}
    for name, img in images.items():
        x = normalise(img, res)
        if x is None:
            continue
        e = oriented_energy(x, res)
        k = e.argmax(axis=0)
        views[name] = (e.max(axis=0), (k * (180.0 / N_ANGLES)).astype("float32"))
        total = e ** 2 if total is None else total + e ** 2
    if total is None:
        return [], []
    total = np.sqrt(total / len(views))
    k = total.argmax(axis=0)
    best = total.max(axis=0)
    best /= max(float(np.median(best[::4, ::4])), 1e-6)
    # refine the strike between filter angles with a parabola
    a, b, c = (np.take_along_axis(total, ((k + s) % N_ANGLES)[None], 0)[0] for s in (-1, 0, 1))
    den = a - 2 * b + c
    shift = np.where(np.abs(den) > 1e-6, 0.5 * (a - c) / np.where(den == 0, 1, den), 0)
    theta = ((k + np.clip(shift, -0.5, 0.5)) * 180.0 / N_ANGLES) % 180
    lines = trace(best, theta, 0.6 * min_len_m / res, blocked)
    lines = _link(lines, gap=300.0 / res)
    lines = [l for l in _dedupe(lines, best.shape) if l.length >= min_len_m / res]
    for l in lines:
        r, c = l.points(2.0)
        r, c = (np.clip(np.rint(v).astype(int), 0, n - 1) for v, n in zip((r, c), best.shape))
        for name, (e, t) in views.items():
            seen = (e[r, c] > SUPPORT_LEVEL) & (angle_diff(t[r, c], l.strike) < 20)
            if seen.mean() >= 0.4:
                l.views.append(name)
        l.support = max(len(l.views), 1) / len(views)
    return lines, list(views)


# ---------------------------------------------------------------- evidence maps
def strike_weight(strike, preferred, tolerance=20.0):
    if preferred is None:
        return 1.0
    return float(0.2 + 0.8 * np.exp(-0.5 * (angle_diff(strike, preferred) / tolerance) ** 2))


def intersections(lines, min_angle=25.0, extend_px=0.0):
    """Crossing points (row, col, weight); each line is projected extend_px past its ends."""
    if len(lines) < 2:
        return np.empty((0, 3))
    p = np.array([(l.r0, l.c0) for l in lines])
    d = np.array([(l.r1 - l.r0, l.c1 - l.c0) for l in lines])
    e = extend_px / np.maximum(np.hypot(d[:, 0], d[:, 1]), 1e-9)[:, None]
    p, d = p - e * d, d * (1 + 2 * e)
    st, w = np.array([l.strike for l in lines]), np.array([l.support for l in lines])
    i, j = np.triu_indices(len(lines), 1)
    ok = angle_diff(st[i], st[j]) >= min_angle
    i, j = i[ok], j[ok]
    den = d[i, 0] * d[j, 1] - d[i, 1] * d[j, 0]
    q = p[j] - p[i]
    with np.errstate(divide="ignore", invalid="ignore"):
        t = (q[:, 0] * d[j, 1] - q[:, 1] * d[j, 0]) / den
        u = (q[:, 0] * d[i, 1] - q[:, 1] * d[i, 0]) / den
    hit = (t >= 0) & (t <= 1) & (u >= 0) & (u <= 1)
    i, j, t = i[hit], j[hit], t[hit]
    return np.column_stack([p[i] + t[:, None] * d[i], np.sqrt(w[i] * w[j])])


def density_maps(lines, points, shape, res, radius_m=700.0, preferred=None, tolerance=20.0):
    """Lineament density [km/km2], crossing density [1/km2], distance to major lines [m]."""
    line_px, cross = np.zeros(shape, "float32"), np.zeros(shape, "float32")
    major = np.zeros(shape, bool)
    long_m = max(3000.0, float(np.percentile([l.length for l in lines], 75)) * res) if lines else 0
    for l in lines:
        r, c = (np.rint(v).astype(int) for v in l.points())
        ok = (r >= 0) & (c >= 0) & (r < shape[0]) & (c < shape[1])
        np.add.at(line_px, (r[ok], c[ok]), l.support * strike_weight(l.strike, preferred, tolerance))
        if l.length * res >= long_m:
            major[r[ok], c[ok]] = True
    for r, c, w in points:
        if 0 <= r < shape[0] and 0 <= c < shape[1]:
            cross[int(r), int(c)] += w
    s = radius_m / res
    dens = ndi.gaussian_filter(line_px, s) * 1000.0 / res
    cr = ndi.gaussian_filter(cross, s) * (1000.0 / res) ** 2
    dist = ndi.distance_transform_edt(~major) * res if major.any() else np.full(shape, 1e6)
    return dens, cr, dist.astype("float32")


def exposure(dem, res):
    """0..1 likelihood of exposed bedrock from local relief (plains hide structure)."""
    z = np.where(np.isfinite(dem), dem, np.nanmedian(dem))
    z = ndi.gaussian_filter(z, 1)
    n = max(3, int(round(500 / res)) | 1)
    relief = ndi.maximum_filter(z, n) - ndi.minimum_filter(z, n)
    e = np.clip((relief - 12) / (50 - 12), 0, 1)
    gy, gx = np.gradient(z, res)
    slope = np.degrees(np.arctan(np.hypot(gx, gy)))
    return ndi.gaussian_filter((e * e * (3 - 2 * e)).astype("float32"), 150 / res), relief, slope


def ramp(x, ref, lo=20, hi=98):
    """Linear fuzzy membership between two percentiles of the reference pixels."""
    v = x[ref]
    v = v[np.isfinite(v)]
    if v.size < 50:
        return np.zeros_like(x, "float32")
    a, b = np.percentile(v, [lo, hi])
    return np.clip((np.nan_to_num(x, nan=a) - a) / max(b - a, 1e-9), 0, 1).astype("float32")


def fuzzy_gamma(layers, gamma=0.8):
    """Fuzzy gamma operator: between 'all agree' (product) and 'any' (sum)."""
    prod, inv = 1.0, 1.0
    for m in layers:
        prod, inv = prod * m, inv * (1 - m)
    return np.power(1 - inv, gamma) * np.power(prod, 1 - gamma)


def structural_score(dens, cross, dist, expo, ref, use_exposure=True):
    # 99.9: the maps are already smooth, and saturating earlier would tie the best spots
    m = [0.05 + 0.95 * ramp(dens, ref, 20, 99.9), 0.05 + 0.95 * ramp(cross, ref, 20, 99.9),
         0.05 + 0.95 * np.exp(-dist / 600.0)]
    s = fuzzy_gamma(m)
    if use_exposure:
        s = s * (0.1 + 0.9 * expo)
    return s.astype("float32")


def alteration(s2, ref):
    """Optional optical evidence: iron oxide (B4/B2) and clay/mica (B11/B12)."""
    iron, clay, ndvi = s2["s2_iron"], s2["s2_clay"], s2["s2_ndvi"]
    good = np.isfinite(iron) & np.isfinite(clay) & (np.nan_to_num(ndvi, nan=1) < 0.25)
    if (good & ref).sum() < 500:
        return None
    med = lambda x: ndi.median_filter(np.where(good, x, np.nanmedian(x[good])), 3)
    iron, clay = med(iron), med(clay)
    r = good & ref
    mi, mc = ramp(iron, r, 60, 99), ramp(clay, r, 60, 99)
    s = np.where(good, fuzzy_gamma([0.05 + 0.95 * mi, 0.05 + 0.95 * mc], 0.85), 0)
    return {"iron": np.where(good, iron, np.nan).astype("float32"),
            "clay": np.where(good, clay, np.nan).astype("float32"),
            "score": s.astype("float32")}


def combine(structure, alter, weight):
    """Weighted geometric mean, so both kinds of evidence are needed for a top score."""
    return np.exp((1 - weight) * np.log(np.maximum(structure, 0.02)) +
                  weight * np.log(np.maximum(alter, 0.02))).astype("float32")
