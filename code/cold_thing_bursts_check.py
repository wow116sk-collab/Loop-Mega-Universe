#!/usr/bin/env python3
"""Not a fire: something extremely cold that suddenly bursts open and is hot (author, 2026-12-24).
Standard library only. The coldest thing in the theory is a big black hole; losing energy makes it hotter (Hawking 1974)."""
import math
G, C, HB, KB, MSUN, YR = 6.6743e-11, 2.99792458e8, 1.054572e-34, 1.380649e-23, 1.989e30, 3.156e7
T = lambda kg: HB*C**3/(8*math.pi*G*kg*KB)
k = HB*C**4/(5120*math.pi*G**2)
M = 1e11*MSUN
print(f"1e11-Sun hole: {T(M):.1e} K; the first light today 2.725 K is {2.725/T(M):.0e} times hotter; the coldest gas made in a lab, 3.8e-11 K, {3.8e-11/T(M):.0e} times")
for t, name in ((YR, "one year left"), (1, "one second left"), (1e-9, "one billionth of a second left")):
    m = (k*t)**(1/3); print(f"   {name:32s} {m:.1e} kg, {T(m):.1e} K")
E = (k*1.0)**(1/3)*C**2
print(f"energy of the last second {E:.1e} J")
a = 7.5657e-16
for r, name in ((C, "one second later, a ball 1 light-second in radius"), (C*YR, "one year later")):
    print(f"   burst into still space, {name}: {(E/(a*4/3*math.pi*r**3))**0.25:.1e} K")
