#!/usr/bin/env python3
"""It just runs on, and one day it falls into a hole that is still eating (author, 2026-12-24).
Needs numpy, scipy and audit_v332_check.py beside it. Orders of magnitude.
Capture of a slow thing by a hole: sigma = 16 pi (G M / (c v))^2 (Schwarzschild, impact parameter 4GM/(cv)).
Inside an island: density stays, so the rate stays; orbits are taken as well shuffled, a fixed round orbit would wait longer.
Between islands: holes thin out as a^-3 and speeds drop as 1/a, so the rate falls as a^-2 and the total chance is finite.
   My picks there: one 1.44e8-Sun hole in every 100 cubic Mpc, 100 km/s today, and no gathering of islands (a floor, not a forecast)."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audit_v332_check as au
G, C, HB, KB, MSUN, YR, LY, MPC = 6.6743e-11, 2.99792458e8, 1.054572e-34, 1.380649e-23, 1.989e30, 3.156e7, 9.4607e15, 3.0857e22
M, v = 1.443e8*MSUN, 1e5
sv = 16*math.pi*(G*M/(C*v))**2*v
life = 5120*math.pi*G**2*M**3/(HB*C**4)/YR
print("1) INSIDE OUR ISLAND, one hole of 1.44e8 Suns, stray at 100 km/s")
for r in (3e6, 4.9e6):
    T = 4/3*math.pi*(r*LY)**3/sv/YR
    print(f"   island {r/1e6:.1f} million ly in radius: falls in after ~{T:.0e} years; the hole lasts {life:.0e}, {life/T:.0e} times longer")
s, h2, _ = au.solve(0.8, au.start(0.8, 0.0), 0.0, 7.0, reach=True)
n = np.linspace(0, 7, 60001); q = s.sol(n)
h = np.array([math.sqrt(h2(k, a, b)) for k, a, b in zip(n, q[0], q[1])])
I = np.trapezoid(np.exp(-2*n)/h, n)                                 # integral of a^-2 dt, units 1/H0
print("2) BETWEEN ISLANDS, floor zero, holes and strays only thinning out")
print(f"   chance of ever falling in: {0.01/MPC**3*sv*I*au.TH*1e9*YR:.0e}")
print("3) WHAT COMES OUT of the 1.44e8-Sun hole: share of its mass given off once it is hot enough to make")
for name, ev in (("neutrinos of 0.05 eV", 0.05), ("electrons and positrons", 5.11e5)):
    m = HB*C**3/(8*math.pi*G*ev*1.602177e-19)                        # hole mass at which kT = that rest energy
    print(f"   {name:24s} hole below {m:.0e} kg: {m/M:.0e} of the whole")
