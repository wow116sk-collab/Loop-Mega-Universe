"""Straight collapse into a core black hole, moved into U0: what can stand in for the gas?

Candidates (author, 2026-12-21): dark matter, the pull of the cosmic web, Hawking radiation, photons.
Usage: python3 u0_fuel_swap_check.py      Needs numpy only.
Inputs: average density of a U0 that still looks at rest, <= 1e-207 kg/m^3 (KEYWORD_LOG topic 33).
Order-of-magnitude rule: a patch of density rho closes into a hole once it is about as wide as its own horizon,
R = c / sqrt(8 pi G rho / 3). For matter without pressure any size closes in time; for light this is the smallest size.
"""
import numpy as np

G, C, HB, KB, MS = 6.6743e-11, 2.99792458e8, 1.0545718e-34, 1.380649e-23, 1.98847e30
A = np.pi ** 2 * KB ** 4 / (15 * HB ** 3 * C ** 3)     # light: energy density = A T^4
LY, YR, AVG = 9.4607e15, 3.15576e7, 1e-207


def hole_temp(m):
    return HB * C ** 3 / (8 * np.pi * G * m * KB)


def life(m):                                          # years, 100-billion-Sun hole = 2e100 yr as in the log
    return 2e100 * (m / (1e11 * MS)) ** 3


def light_density(t):
    return A * t ** 4 / C ** 2


if __name__ == "__main__":
    print(f"light spread at the average density of U0 is at {(AVG * C ** 2 / A) ** 0.25:.0e} K")
    for n in (10, 1e6, 1e11):
        t = hole_temp(n * MS)
        rho = light_density(t)
        r = C / np.sqrt(8 * np.pi * G * rho / 3)
        m = r * C ** 2 / (2 * G)
        print(f"hole of {n:.0e} Suns: {t:.0e} K, gone in {life(n * MS):.0e} yr")
        print(f"   it grows on light only where light is denser than {rho:.0e} kg/m^3, {rho / AVG:.0e} times the average")
        print(f"   light as thin as that closes by itself only in a patch {r / LY:.0e} ly in radius -> hole of {m / MS:.0e} Suns, gone in {life(m):.0e} yr")
    m = 1e11 * MS
    rho = 3 * C ** 2 / (8 * np.pi * G * (2 * G * m / C ** 2) ** 2)
    print(f"to make a 1e11-Sun hole from light alone it must be packed to {rho:.0e} kg/m^3, i.e. at {(rho * C ** 2 / A) ** 0.25:.0e} K")
    print("same stock, different pieces (last flashes = tries):")
    for k in (1, 1e4, 1e10):
        print(f"   {k:.0e} holes of {1e11 / k:.0e} Suns: {k:.0e} tries, first after {life(1e11 / k * MS):.0e} yr")
    print("net weight per unit of energy: matter or dark matter 1, light 2 (energy + 3 x pressure)")
