#!/usr/bin/env python3
"""Islands that go back to U0 one by one (author's picture, 2026-12-24).
Standard library only. Holes: Hawking lifetime 5120 pi G^2 M^3/(hbar c^4), pure evaporation, nothing falling in.
Space: floor zero, so long after the push has ended the size grows as t^(2/3) and the widening rate is H = 2/(3t) (V3.33, Part II)."""
import math
G, C, HB, MSUN, YR = 6.6743e-11, 2.99792458e8, 1.054572e-34, 1.989e30, 3.156e7
life = lambda m: 5120*math.pi*G**2*(m*MSUN)**3/(HB*C**4)/YR
last = life(1e11)
OURS = 4.3e6+1.4e8                                  # Milky Way and Andromeda share one island (own_dent_check.py), so one hole is left; mass lost in ripples not taken off
print(f"widening rate: U0 = 0 (author); today {67.4e3/3.0857e22*YR:.1e} of itself a year")
print("hole left by an island | gone after (years) | widening rate then (per year) | what its light has left when a 1e11-Sun hole goes, if it waits in U1's space")
for name, m in (("our island, holes merged, 1.44e8", OURS), ("Virgo's, M87 alone, 6.5e9", 6.5e9), ("top of the band, 1e11", 1e11)):
    t = life(m)
    print(f"   {name:34s} {t:.1e} | {2/(3*t):.1e} | 1 part in {(last/t)**(2/3):.1e}")
print(f"last over first: {last/life(OURS):.1e} times longer")
