"""How wide is the hole we are falling into, going by every collapse line around us?

Data: Cosmicflows-4 velocity map of Courtois et al. 2023 (64^3 cells, 1000 Mpc/h box, supergalactic axes), in the copy
kept at github.com/manlius/laniakea. CF4 = single galaxies, CF4gp = grouped galaxies.
Usage: python3 flow_hole_width.py [path to a clone of that repository]   (clones it when no path is given)

Steps
  0. Units: map x 52 km/s; checked against the published bulk flows (Courtois 2023, Table 1).
  1. The map has no curl, so v = -grad(phi). Every place is traced downhill in phi to the hole where it ends. The places
     that end where we end are our hole; width = diameter of a sphere of the same volume.
  2. One common centre for all lines inside 150 Mpc/h: best position, and the share of the flow it explains.
  3. The same on 200 random universes without any giant core (linear theory, Eisenstein & Hu 1998 spectrum, sigma8 = 0.811),
     faded with distance like the real map. The map's published error is added for the two flow tests only; the hole
     widths are compared without it, because an even drift over the whole box leaves no trace in phi.
  4. If space closes on itself: the full circle allowed by the measured flatness.
Limits: strong smoothing (from 45 or 60 Mpc/h up) makes the hole jump to 3,700-5,400 Mly, but over 90% of it then lies where the map
is weak, so those widths are not a measurement. The map is sound to ~200 Mpc/h only; its box is periodic, so it cannot show a pull from outside the box.
"""
import itertools
import pathlib
import subprocess
import sys
import tempfile

import numpy as np
from scipy.optimize import least_squares

N, L, F, MLY = 64, 1000.0, 52.0, 3.26156 / 0.70      # cells, box [Mpc/h], km/s, million light-years per Mpc/h (h = 0.70)
DX = L / N
AX = (np.arange(N) + 0.5) * DX - L / 2
P = np.stack(np.meshgrid(AX, AX, AX, indexing="ij"))
R = np.sqrt((P ** 2).sum(0))
k1 = 2 * np.pi * np.fft.fftfreq(N, DX)
K = np.stack(np.meshgrid(k1, k1, k1, indexing="ij"))
KN = np.sqrt((K ** 2).sum(0))
KN[0, 0, 0] = 1
F100 = 0.315 ** 0.55 * 100                           # growth rate x H0, in km/s per Mpc/h


def curl_share(v):
    w = [np.fft.fftn(a) for a in v]
    c = (K[1] * w[2] - K[2] * w[1], K[2] * w[0] - K[0] * w[2], K[0] * w[1] - K[1] * w[0])
    return sum((abs(a) ** 2).sum() for a in c) / (KN ** 2 * sum(abs(a) ** 2 for a in w)).sum()


def potential(v, smooth, m=128):
    ph = sum(1j * K[i] * np.fft.fftn(v[i]) for i in range(3)) / KN ** 2 * np.exp(-KN ** 2 * smooth ** 2 / 2)
    ph[0, 0, 0] = 0
    big, h = np.zeros((m, m, m), complex), N // 2
    s, t = np.r_[0:h, m - h:m], np.r_[0:h, N - h:N]
    big[np.ix_(s, s, s)] = ph[np.ix_(t, t, t)]
    return np.fft.ifftn(big).real * (m / N) ** 3


def holes(ph):                                       # steepest way down among 26 neighbours, followed to the end
    idx = np.arange(ph.size).reshape(ph.shape)
    best, ptr = np.zeros_like(ph), idx.copy()
    for s in itertools.product((-1, 0, 1), repeat=3):
        if any(s):
            g = (ph - np.roll(ph, s, (0, 1, 2))) / np.linalg.norm(s)
            m = g > best
            best[m], ptr[m] = g[m], np.roll(idx, s, (0, 1, 2))[m]
    p = ptr.ravel()
    while (p[p] != p).any():
        p = p[p]
    return p.reshape(ph.shape)


def our_hole(v, smooth, m=128):
    a = np.arange(m) * (L / m) + DX / 2 - L / 2
    g = np.stack(np.meshgrid(a, a, a, indexing="ij"))
    gr = np.sqrt((g ** 2).sum(0))
    b = holes(potential(v, smooth, m))
    end = b[np.unravel_index(gr.argmin(), gr.shape)]
    me = b == end
    return g.reshape(3, -1)[:, end], 2 * (me.sum() * (L / m) ** 3 * 3 / 4 / np.pi) ** (1 / 3), np.mean(gr[me] > 200)


def one_centre(v, r=150, step=3):                    # pull only, point-like or spread-out core
    rng = np.random.default_rng(0)
    m = np.flatnonzero((R < r).ravel())[::step]
    x, vv = P.reshape(3, -1)[:, m].T, v.reshape(3, -1)[:, m].T
    tot, u = (vv ** 2).sum(), vv.mean(0) / np.linalg.norm(vv.mean(0))

    def res(p):
        d = p[:3] * 100 - x
        g = d / ((d ** 2).sum(1) + (p[3] * 100) ** 2)[:, None] ** 1.5
        return ((vv - max((g * vv).sum() / (g * g).sum(), 0) * g) / np.sqrt(tot)).ravel()

    best = None
    for dist in (60, 150, 400, 1200):
        for j in range(2):
            w = u + rng.normal(size=3) * 0.3 * j
            f = least_squares(res, np.r_[w / np.linalg.norm(w) * dist / 100, 0.4], max_nfev=40)
            best = f if best is None or f.cost < best.cost else best
    return np.linalg.norm(best.x[:3] * 100), 1 - 2 * best.cost


def spectrum(k, h=0.674, om=0.315, ob=0.0493, ns=0.965):
    th, omh, fb = 2.7255 / 2.7, om * h * h, ob / om
    s = 44.5 * np.log(9.83 / omh) / np.sqrt(1 + 10 * (ob * h * h) ** 0.75)
    al = 1 - 0.328 * np.log(431 * omh) * fb + 0.38 * np.log(22.3 * omh) * fb ** 2
    q = k * th ** 2 / (om * h * (al + (1 - al) / (1 + (0.43 * k * h * s) ** 4)))
    lo = np.log(2 * np.e + 1.8 * q)
    return k ** ns * (lo / (lo + (14.2 + 731 / (1 + 62.5 * q)) * q * q)) ** 2


kk = np.logspace(-4, 2, 4000)
win = 3 * (np.sin(8 * kk) - 8 * kk * np.cos(8 * kk)) / (8 * kk) ** 3
PK = 0.811 ** 2 / np.trapezoid(kk ** 3 * spectrum(kk) * win ** 2 / (2 * np.pi ** 2), np.log(kk)) * spectrum(KN)
PK[0, 0, 0] = 0


def lumps(seed):
    d = np.fft.fftn(np.random.default_rng(seed).normal(size=(N,) * 3))
    return np.fft.ifftn(d * np.sqrt(PK / DX ** 3) * np.exp(-KN ** 2 * 8.0 ** 2 / 2)).real


def flow(d):
    dk = np.fft.fftn(d)
    return np.stack([np.fft.ifftn(1j * F100 * K[i] / KN ** 2 * dk).real for i in range(3)])


def fading(v):
    d = np.fft.ifftn(-sum(1j * K[i] * np.fft.fftn(v[i]) for i in range(3))).real / F100
    e, full = [0, 50, 100, 150, 200, 250, 300, 400, 900], np.mean([lumps(900 + i).std() for i in range(10)])
    return np.interp(R, [25, 75, 125, 175, 225, 275, 350, 500],
                     np.clip([d[(R >= a) & (R < b)].std() / full for a, b in zip(e[:-1], e[1:])], 0, 1))


if __name__ == "__main__":
    if len(sys.argv) > 1:
        repo = pathlib.Path(sys.argv[1])
    else:
        repo = pathlib.Path(tempfile.mkdtemp()) / "laniakea"
        subprocess.run(["git", "clone", "-q", "--depth", "1", "https://github.com/manlius/laniakea.git", str(repo)], check=True)
    published = {"CF4": (320, 332, 123.0), "CF4gp": (286, 272, 105.0)}        # here, published, published error at 150 Mpc/h
    for k in published:
        v = np.load(repo / "2_CF4_streamlines" / f"{k}_new_64-z008_velocity.npy").astype(float) * F
        bulk = np.linalg.norm(v[:, R < 150].mean(1))
        print(f"{k}: curl share {curl_share(v):.3f}; bulk flow inside 150 Mpc/h {bulk:.0f} km/s (published {published[k][1]})")
        for sm in (0, 15, 30, 45, 60, 80):
            end, w, far = our_hole(v, sm)
            print(f"   smoothing {sm:2d}: our hole ends at {np.round(end).astype(int)}, width {w:.0f} Mpc/h = {w*MLY:.0f} Mly, "
                  f"{100*far:.0f}% of it lies beyond 200 Mpc/h")
        dist, share = one_centre(v)
        w15 = our_hole(v, 15, 64)[1]
        fade, rng, sim = fading(v), np.random.default_rng(77), []
        for i in range(200):
            q = flow(lumps(i) * fade)
            width = our_hole(q, 15, 64)[1]
            q = q + rng.normal(0, published[k][2], 3)[:, None, None, None]
            sim.append((width, np.linalg.norm(q[:, R < 150].mean(1)), one_centre(q, step=8)[1]))
        sim = np.array(sim)
        print(f"   one common centre: {dist:.0f} Mpc/h away, explains {100*share:.0f}% of the flow")
        for name, j, ours in (("hole at least as wide", 0, w15), ("flow at least as strong", 1, bulk), ("one centre explains as much", 2, share)):
            print(f"   universes without a giant core, {name}: {100*np.mean(sim[:, j] >= ours):.0f}%")
    rc = 299792.458 / 67.4 * 3.26156e-3 / np.sqrt(0.0010)
    print(f"If space closes: radius >= {rc:.0f} Gly, full circle >= {2*np.pi*rc:.0f} Gly; "
          f"from here to the edge we see is <= {np.degrees(46.2/rc):.1f} of its 360 degrees")
