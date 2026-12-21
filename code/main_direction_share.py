"""How much of the collapse flow goes one main way, and into how many holes?

Data: Cosmicflows-4 velocity map of Courtois et al. 2023 (64^3 cells, 1000 Mpc/h box, supergalactic axes), in the copy at
github.com/manlius/laniakea. Expansion of space is already taken out of the map. Units: map x 52 km/s, as in flow_hole_width.py.
Usage: python3 main_direction_share.py <folder with CF4_new_64-z008_velocity.npy and CF4gp_new_64-z008_velocity.npy>

Printed
  1. Inside a ball around us: the average drift, the share of the flow energy it carries, the share of space heading its way.
  2. The holes: every place traced downhill to where it ends; share of the ball that each hole drains.
  3. Standard cosmology, linear theory (Eisenstein & Hu 1998 spectrum, sigma8 = 0.811): the share of flow energy that one
     common drift is expected to carry, by size of the ball, out to the whole observable universe.
  4. How many holes of known size would fill the observable universe.
Limits: cells of ~16 Mpc/h, so groups and clusters that have really stopped expanding do not show; map sound to ~200 Mpc/h at best.
"""
import itertools
import pathlib
import sys

import numpy as np

N, L, MLY = 64, 1000.0, 3.26156 / 0.70
DX = L / N
A = (np.arange(N) + 0.5) * DX - L / 2
X = np.stack(np.meshgrid(A, A, A, indexing="ij"))
R = np.sqrt((X ** 2).sum(0))
k1 = 2 * np.pi * np.fft.fftfreq(N, DX)
K = np.stack(np.meshgrid(k1, k1, k1, indexing="ij"))
K2 = (K ** 2).sum(0)
K2[0, 0, 0] = 1
SHAPLEY = np.array([-124.0, 70.0, -7.0])             # bottom of the Shapley hole as traced in this map


def basins(v, smooth):
    p = sum(1j * K[i] * np.fft.fftn(v[i]) for i in range(3)) / K2 * np.exp(-K2 * smooth ** 2 / 2)
    p[0, 0, 0] = 0
    ph = np.fft.ifftn(p).real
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


def transfer(k, h=0.674, om=0.315, ob=0.0493):
    th, omh, fb = 2.7255 / 2.7, om * h * h, ob / om
    s = 44.5 * np.log(9.83 / omh) / np.sqrt(1 + 10 * (ob * h * h) ** 0.75)
    al = 1 - 0.328 * np.log(431 * omh) * fb + 0.38 * np.log(22.3 * omh) * fb ** 2
    q = k * th ** 2 / (om * h * (al + (1 - al) / (1 + (0.43 * k * h * s) ** 4)))
    lo = np.log(2 * np.e + 1.8 * q)
    return lo / (lo + (14.2 + 731 / (1 + 62.5 * q)) * q * q)


def ball(x):
    return np.where(x < 1e-2, 1 - x ** 2 / 10, 3 * (np.sin(x) - x * np.cos(x)) / np.maximum(x, 1e-9) ** 3)


if __name__ == "__main__":
    folder = pathlib.Path(sys.argv[1])
    home = np.unravel_index(R.argmin(), R.shape)
    for name in ("CF4", "CF4gp"):
        v = np.load(folder / f"{name}_new_64-z008_velocity.npy", allow_pickle=False).astype(float) * 52.0
        div = np.fft.ifftn(sum(1j * K[i] * np.fft.fftn(v[i]) for i in range(3))).real
        print(name)
        for rad in (100, 150, 200):
            m = R < rad
            w = v[:, m]
            drift = w.mean(1)
            size, speed = np.linalg.norm(drift), np.linalg.norm(w, axis=0)
            c = drift / size @ w / speed
            tilt = np.degrees(np.arccos(drift @ SHAPLEY / size / np.linalg.norm(SHAPLEY)))
            print(f"  within {rad * MLY:.0f} Mly: drift {size:.0f} km/s, {tilt:.0f} deg from Shapley; {100 * size ** 2 / (speed ** 2).mean():.0f}% "
                  f"of the flow energy; space heading the same half of the sky {100 * (c > 0).mean():.0f}% (chance 50), within 45 deg "
                  f"{100 * (c > 0.7071).mean():.0f}% (chance 15), nearly opposite {100 * (c < -0.7071).mean():.0f}% (chance 15)")
            print(f"     space where the flow gathers {100 * (div[m] < 0).mean():.0f}%, spreads {100 * (div[m] >= 0).mean():.0f}%; "
                  f"strongest gathering is {-100 * div[m].min() / 300:.0f}% of the expansion")
        for smooth in (0, 15):
            b = basins(v, smooth)
            m = R < 150
            ids, n = np.unique(b[m], return_counts=True)
            f = np.sort(100 * n / m.sum())[::-1]
            print(f"  smoothing {smooth:2d}, within {150 * MLY:.0f} Mly: {len(ids)} holes, shares {np.round(f).astype(int)}, "
                  f"ours {100 * (b[m] == b[home]).mean():.0f}%")
    k = np.logspace(-6, 2, 40000)
    p = k ** 0.965 * transfer(k) ** 2
    p *= 0.811 ** 2 / np.trapezoid(k ** 3 * p * ball(8 * k) ** 2 / (2 * np.pi ** 2), np.log(k))
    total = np.trapezoid(k * p, np.log(k))
    print("Expected share of flow energy in one common drift (standard cosmology)")
    for gly in (0.7, 2.4, 5, 15, 46):
        r = gly * 1000 / 3.26156 * 0.674
        print(f"  ball of {gly:4.1f} Gly radius: {100 * np.trapezoid(k * p * ball(r * k) ** 2, np.log(k)) / total:.4f}%")
    seen = 4 / 3 * np.pi * (14200 * 0.674) ** 3      # comoving radius 14,200 Mpc = 46 Gly
    for name, vol in (("Laniakea, 2.0e6", 2.0e6), ("Sloan Great Wall, 15.5e6", 15.5e6)):
        print(f"  observable universe holds {seen / vol:,.0f} holes the size of {name} (Mpc/h)^3; one is {100 * vol / seen:.6f}% of it")
