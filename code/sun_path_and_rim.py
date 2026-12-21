"""Two checks: is the Sun's path a spring wound round the arm, and does sitting near a rim point to a giant hole out of sight?

Usage: python3 sun_path_and_rim.py [folder with CF4_new_64-z008_velocity.npy and CF4gp_new_64-z008_velocity.npy]
Needs numpy, scipy, galpy.

1. Sun: orbit in the McMillan 2017 Milky Way (8.21 kpc, 233.1 km/s, Schoenrich 2010 solar motion), 2 billion years ahead. The model
   is smooth: no arms, no bar, no giant clouds, so the far future is a pattern and not a forecast.
   A spring would go round in the cross-section (in-out against up-down) always the same way, once per turn of the wire.
2. Rim: on the Cosmicflows-4 map (Courtois 2023), how far we are from the edge of our own hole, against every other place within
   200 Mpc/h (~930 million ly) of us, the part where the map is sound. The rest of the map is left out of the count.
3. Horizons for Planck 2018 values, and the size of the ~8 g hole that a new universe is, seen from U0 (KEYWORD_LOG topic 39).
"""
import itertools
import pathlib
import sys
import warnings

import numpy as np

warnings.filterwarnings("ignore")
LY = 3261.56                                          # light-years per kpc


def sun_orbit(gyr=2.0, n=20001):
    import astropy.units as u
    from galpy.orbit import Orbit
    from galpy.potential.mwpotentials import McMillan17
    ts = np.linspace(0, gyr, n) * u.Gyr
    o = Orbit(ro=8.21, vo=233.1, zo=0.0208, solarmotion="schoenrich")      # no coordinates given: the Sun
    o.integrate(ts, McMillan17)
    val = lambda q: np.asarray(getattr(q, "value", q))
    return ts.value * 1000, val(o.R(ts)), val(o.z(ts)), np.unwrap(val(o.phi(ts)))


def period(t, y):
    y = y - y.mean()
    return np.diff(t[np.where((y[:-1] < 0) & (y[1:] >= 0))[0]]).mean()


def sun_report():
    t, r, z, phi = sun_orbit()
    pr, pz, lap = period(t, r), period(t, z), 2 * np.pi * (t[-1] - t[0]) / abs(phi[-1] - phi[0])
    mid, ar, az = (r.max() + r.min()) / 2, (r.max() - r.min()) / 2, np.abs(z).max()
    x, y = (r - mid) / ar, z / az
    turn = x[:-1] * np.diff(y) - y[:-1] * np.diff(x)
    print(f"Sun: {r.min() * LY:.0f}-{r.max() * LY:.0f} ly from the centre, {-z.min() * LY:.0f} ly below to {z.max() * LY:.0f} ly above the disc")
    print(f"  one lap {lap:.0f} Myr; in-out {pr:.0f} Myr ({lap / pr:.2f} per lap); up-down {pz:.0f} Myr ({lap / pz:.2f} per lap)")
    print(f"  in-out swing is {ar / az:.1f} times the up-down swing; both are {100 * ar / mid:.1f}% and {100 * az / mid:.1f}% of the circle's radius")
    print(f"  cross-section turns one way {100 * (turn > 0).mean():.0f}% of the time (a spring: 0 or 100%)")
    speed = np.linalg.norm([11.1, 233.1 + 12.24, 7.25])
    print(f"  Earth: the Sun moves {speed:.0f} km/s = {speed * 3.15576e7 / 1.495979e8:.0f} times the Earth-Sun distance each year")
    from astropy.coordinates import SkyCoord
    pole = SkyCoord(lon=0, lat=90, unit="deg", frame="barycentricmeanecliptic").galactic.cartesian.xyz.value
    print(f"  the Sun's motion is {np.degrees(np.arccos(abs(pole @ np.array([11.1, 245.34, 7.25]) / speed))):.0f} deg from the axis of Earth's orbit")
    w = 2 * np.pi / lap * 977.8
    print(f"  the Sun goes round at {w:.1f} km/s/kpc; time to pass from one of four arms to the next, by arm speed:",
          {p: round(2 * np.pi / abs(w - p) * 977.8 / 4) for p in (18, 22, 25, 28.2)}, "Myr")


def basins(v, smooth, n=64, box=1000.0, m=128):
    dx = box / n
    k1 = 2 * np.pi * np.fft.fftfreq(n, dx)
    k = np.stack(np.meshgrid(k1, k1, k1, indexing="ij"))
    k2 = (k ** 2).sum(0)
    k2[0, 0, 0] = 1
    p = sum(1j * k[i] * np.fft.fftn(v[i]) for i in range(3)) / k2 * np.exp(-k2 * smooth ** 2 / 2)
    p[0, 0, 0] = 0
    big = np.zeros((m, m, m), complex)
    a, b = np.r_[0:n // 2, m - n // 2:m], np.r_[0:n // 2, n // 2:n]
    big[np.ix_(a, a, a)] = p[np.ix_(b, b, b)]
    ph = np.fft.ifftn(big).real * (m / n) ** 3
    idx = np.arange(ph.size).reshape(ph.shape)
    best, ptr = np.zeros_like(ph), idx.copy()
    for s in itertools.product((-1, 0, 1), repeat=3):
        if any(s):
            g = (ph - np.roll(ph, s, (0, 1, 2))) / np.linalg.norm(s)
            c = g > best
            best[c], ptr[c] = g[c], np.roll(idx, s, (0, 1, 2))[c]
    r = ptr.ravel()
    while (r[r] != r).any():
        r = r[r]
    return r.reshape(ph.shape)


def rim_report(folder, m=128, box=1000.0):
    from scipy.ndimage import distance_transform_edt as edt
    mly = 3.26156 / 0.70
    a = np.arange(m) * (box / m) + box / 128 - box / 2
    far = np.sqrt(a[:, None, None] ** 2 + a[None, :, None] ** 2 + a[None, None, :] ** 2)
    home = np.unravel_index(far.argmin(), far.shape)
    for name in ("CF4", "CF4gp"):
        v = np.load(pathlib.Path(folder) / f"{name}_new_64-z008_velocity.npy", allow_pickle=False).astype(float) * 52.0
        for smooth in (0, 15):
            b = basins(v, smooth)
            d = np.zeros(b.shape)
            for i in np.unique(b[far < 200]):
                d[b == i] = (edt(b == i) * (box / m))[b == i]
            mine = b == b[home]
            print(f"{name}, smoothing {smooth:2d}: we are {d[home] * mly:.0f} Mly from the rim (cells of {box / m * mly:.0f}), the deepest place {d[mine].max() * mly:.0f}; "
                  f"{100 * (d[mine] <= d[home]).mean():.0f}% of our hole and {100 * (d[far < 200] <= d[home]).mean():.0f}% of the places within {200 * mly:.0f} Mly of us sit at least as near a rim")


if __name__ == "__main__":
    sun_report()
    if len(sys.argv) > 1:
        rim_report(sys.argv[1])
    print(f"In any ball half of the space lies within {100 * (1 - 0.5 ** (1 / 3)):.0f}% of the radius from the rim")
    from scipy.integrate import quad
    f = lambda s: 1 / (s * s * np.sqrt(0.315 / s ** 3 + 9e-5 / s ** 4 + 0.68491))
    gly = 299792.458 / 67.4 * 3.26156e-3
    print(f"Farthest place whose light sent today can ever reach us: {quad(f, 1, np.inf)[0] * gly:.1f} Gly; farthest seen today: {quad(f, 1e-9, 1, limit=500)[0] * gly:.0f} Gly")
    g, c, mass = 6.6743e-11, 2.99792e8, 8.2e-3
    area = 27 * np.pi * (g * mass / c ** 2) ** 2
    print(f"An 8.2 g hole is {2 * g * mass / c ** 2:.1e} m in radius; while it lasts (5e-23 s) it can catch light only from {area * c * 5e-23:.0e} cubic metres")
