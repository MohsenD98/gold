import numpy as np
import pytest

from sarprospect import analysis as A


def speckle(shape, seed, looks=8):
    r = np.random.default_rng(seed)
    return 10 * np.log10(r.gamma(looks, 1 / looks, shape))


def add_line(img, r0, c0, r1, c1, db, width=1.5):
    r, c = np.indices(img.shape)
    d = np.array([r1 - r0, c1 - c0], float)
    L = np.hypot(*d)
    t = ((r - r0) * d[0] + (c - c0) * d[1]) / L
    off = np.abs((r - r0) * d[1] - (c - c0) * d[0]) / L
    img[(t >= 0) & (t <= L) & (off <= width)] += db


def test_strike_convention():
    assert A.Lineament(100, 0, 0, 0, 1).strike == pytest.approx(0)      # north-south
    assert A.Lineament(0, 0, 0, 100, 1).strike == pytest.approx(90)     # east-west
    assert A.Lineament(100, 0, 0, 100, 1).strike == pytest.approx(45)   # NE
    assert A.Lineament(0, 0, 100, 100, 1).strike == pytest.approx(135)  # NW-SE
    assert A.angle_diff(179, 1) == pytest.approx(2)


@pytest.mark.parametrize("ends", [(50, 60, 330, 340), (340, 70, 60, 300), (200, 40, 200, 360), (40, 200, 360, 215)])
def test_finds_line_in_speckle(ends):
    img = speckle((400, 400), 1)
    add_line(img, *ends, db=2.5)
    lines, _ = A.extract_lineaments({"a": img}, 20.0)
    truth = A.Lineament(*ends, 1)
    top = max(lines, key=lambda l: l.length)
    assert A.angle_diff(top.strike, truth.strike) < 3
    assert top.length > 0.7 * truth.length
    d = np.array([truth.r1 - truth.r0, truth.c1 - truth.c0]) / truth.length
    mid = np.array([(top.r0 + top.r1) / 2 - truth.r0, (top.c0 + top.c1) / 2 - truth.c0])
    assert abs(mid[0] * d[1] - mid[1] * d[0]) < 3


def test_finds_boundary_between_units():
    img = speckle((400, 400), 2)
    r, c = np.indices(img.shape)
    img[(c - 200) > 0.5 * (r - 200)] += 3
    lines, _ = A.extract_lineaments({"a": img}, 20.0)
    top = max(lines, key=lambda l: l.length)
    assert A.angle_diff(top.strike, 180 - np.degrees(np.arctan(0.5))) < 3


def test_pure_speckle_gives_almost_nothing():
    counts = [len(A.extract_lineaments({"a": speckle((500, 500), s), "b": speckle((500, 500), s + 50)}, 20.0)[0])
              for s in range(4)]
    assert np.mean(counts) <= 2, counts


def test_support_counts_views():
    a, b = speckle((400, 400), 3), speckle((400, 400), 4)
    add_line(a, 50, 60, 330, 340, 4)
    lines, views = A.extract_lineaments({"a": a, "b": b}, 20.0)
    top = max(lines, key=lambda l: l.length)
    assert views == ["a", "b"] and top.views == ["a"] and top.support == 0.5


def test_intersections():
    x = [A.Lineament(0, 0, 100, 100, 1), A.Lineament(0, 100, 100, 0, 1), A.Lineament(0, 300, 100, 300, 1)]
    p = A.intersections(x)
    assert len(p) == 1 and np.allclose(p[0, :2], 50)


def test_density_units():
    # one straight line through the middle of a wide map: integral equals its length
    l = A.Lineament(200, 100, 200, 300, 1)
    dens, _, _ = A.density_maps([l], [], (400, 400), 20.0)
    assert dens.sum() * 0.02 ** 2 == pytest.approx(l.length * 0.02, rel=0.02)


def test_score_peaks_where_structures_cross_and_respects_exposure():
    ls = [A.Lineament(50, 50, 250, 250, 1), A.Lineament(50, 250, 250, 50, 1), A.Lineament(150, 40, 150, 260, 1)]
    dens, cr, dist = A.density_maps(ls, A.intersections(ls), (400, 400), 20.0)
    ref = np.ones((400, 400), bool)
    s = A.structural_score(dens, cr, dist, np.ones((400, 400)), ref)
    r, c = np.unravel_index(s.argmax(), s.shape)
    assert np.hypot(r - 150, c - 150) < 15
    flat = A.structural_score(dens, cr, dist, np.zeros((400, 400)), ref)
    assert flat.max() < 0.15


def test_combine_needs_both():
    a = A.combine(np.array([1.0, 1.0, 0.0]), np.array([1.0, 0.0, 1.0]), 0.5)
    assert a[0] == pytest.approx(1) and a[1] < 0.2 and a[2] < 0.2
