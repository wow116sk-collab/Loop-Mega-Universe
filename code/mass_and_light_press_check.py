#!/usr/bin/env python3
"""As long as there is mass it presses the spacefield (author, 2026-12-24). How deep, and does light press too?
Standard library only. Depth at the surface = G M / (r c^2); 0.5 = a black hole's edge.
Light: densities Om = 0.315 for matter, 9.2e-5 for light and neutrinos, H0 = 67.4 km/s/Mpc (as in cosmic_core_distance.py)."""
import math
G, C = 6.6743e-11, 2.99792458e8
print("DEPTH OF THE DENT AT THE SURFACE")
for name, m, r in (("proton", 1.6726e-27, 8.4e-16), ("Earth", 5.972e24, 6.371e6), ("Sun", 1.989e30, 6.957e8),
                   ("dead star (white dwarf, 0.6 Suns, 8,800 km)", 0.6*1.989e30, 8.8e6)):
    print(f"   {name:46s} {G*m/r/C**2:.1e}")
OM, OR, H0 = 0.315, 9.2e-5, 67.4e3/3.0857e22
ae = OR/OM
N = 100000; t = 0.0
for i in range(N):
    a = ae*(i+0.5)/N; t += ae/N*a/math.sqrt(OR+OM*a)/H0
print(f"LIGHT PRESSED HARDER THAN MATTER until space was 1/{1/ae:.0f} of today's size, {t/3.156e7:.0f} years after the start")
