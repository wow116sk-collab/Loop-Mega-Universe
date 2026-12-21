"""Add up the energy that black holes give back until it is enough to collapse: is the pile then hot enough to be a birth?

Usage: python3 u0_add_up_check.py      Needs numpy only.
A pile of mass M closes at density 3 c^2 / (8 pi G r_s^2), r_s = 2 G M / c^2, so the density at closing falls as 1/M^2.
Compared with LMU's inflation: ~8.2 g filling its own horizon (KEYWORD_LOG topics 24 and 39).
Temperature: as if the pile were all light, energy density = A T^4 (two kinds of light wave).
"""
import numpy as np

G, C, HB, KB, MS, LY = 6.6743e-11, 2.99792458e8, 1.0545718e-34, 1.380649e-23, 1.98847e30, 9.4607e15
A = np.pi ** 2 * KB ** 4 / (15 * HB ** 3 * C ** 3)
SEED = 8.2e-3


def closing(m):
    r = 2 * G * m / C ** 2
    rho = 3 * C ** 2 / (8 * np.pi * G * r ** 2)
    return r, rho, (rho * C ** 2 / A) ** 0.25


if __name__ == "__main__":
    need = closing(SEED)[1]
    for name, m in (("8.2 g", SEED), ("10 Suns", 10 * MS), ("1e11 Suns", 1e11 * MS), ("all matter in sight, 5e23 Suns", 5e23 * MS)):
        r, rho, t = closing(m)
        print(f"{name:32s} closes at radius {r:.1e} m, density {rho:.1e} kg/m^3, {t:.1e} K; density short of a birth by {need / rho:.0e} times")
    m = 1e11 * MS
    print(f"energy of one 1e11-Sun hole / energy of the seed: {m / SEED:.0e}")
    t = HB * C ** 3 / (8 * np.pi * G * m * KB)
    wave = 2 * np.pi * HB * C / (2.82 * KB * t)
    print(f"light from that hole: {t:.0e} K, one wave ~{wave / LY:.1f} ly long; the seed is {closing(SEED)[0]:.0e} m in radius: {wave / closing(SEED)[0]:.0e} times smaller")
    left = SEED
    print(f"the hole itself, with {left * 1e3:.1f} g left: {HB * C ** 3 / (8 * np.pi * G * left * KB):.1e} K (the only natural step that packs energy this small)")
    # topic 55: holes that can set off stored energy, 1e5 to 1e9 Planck masses (arXiv:1803.02871, which also writes "1 g - 10 tonnes")
    planck = (HB * C / G) ** 0.5
    for label, m in (("1e5 Planck masses", 1e5 * planck), ("1e9 Planck masses", 1e9 * planck), ("10 tonnes", 1e4)):
        print(f"{label}: {m * 1e3:.1e} g = {m / planck:.0e} Planck masses, gone in {5120 * np.pi * G ** 2 * m ** 3 / (HB * C ** 4):.0e} s")
    # topic 56: energy scale of dark energy today against the scale of LMU's inflation (~8e15 GeV, topic 26)
    ev = 1.602177e-19
    rho = 0.685 * 3 * (67.4e3 / 3.0857e22) ** 2 / (8 * np.pi * G) * C ** 2
    now = (rho * (HB * C) ** 3) ** 0.25 / ev
    print(f"dark energy today sits at {now:.1e} eV, inflation at 8e24 eV: {8e24 / now:.0e} times higher, energy density {(8e24 / now) ** 4:.0e} times")
