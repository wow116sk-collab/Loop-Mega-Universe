#!/usr/bin/env python3
"""A hole has to reach a critical point before it works, and we have never met one (author, 2026-12-24). Which point could that be?
Standard library only."""
import math
G, C, HB, MSUN, YR = 6.6743e-11, 2.99792458e8, 1.054572e-34, 1.989e30, 3.156e7
AGE = 1.38e10
life = lambda kg: 5120*math.pi*G**2*kg**3/(HB*C**4)/YR
print("1) IF IT IS THE DENSITY OF THE CORE: longest fall from the horizon to the middle, pi G M / c^3")
for name, m in (("3 Suns", 3), ("Milky Way's hole, 4.3e6", 4.3e6), ("1e11 Suns", 1e11)):
    t = math.pi*G*m*MSUN/C**3; print(f"   {name:26s} {t:.1e} s = {t/86400:.2g} days")
print("2) IF IT IS THE END OF ITS LIFE: years to go, against an age of the universe of 1.38e10")
for name, m in (("3 Suns", 3), ("Milky Way's hole, 4.3e6", 4.3e6), ("1e11 Suns", 1e11)):
    print(f"   {name:26s} {life(m*MSUN):.1e} years = {life(m*MSUN)/AGE:.0e} ages of the universe")
print(f"   a hole ending now would have weighed {(AGE*YR*HB*C**4/(5120*math.pi*G**2))**(1/3):.1e} kg at the start (light only; more kinds of particles make it a few times heavier)")
print("3) IF IT IS A MASS: general relativity alone has no mass scale; with hbar the only one is the Planck mass, %.1e g" % (math.sqrt(HB*C/G)*1e3))
print(f"   the weight that the start of inflation needs, 8.1 g, is reached {life(8.1e-3)*YR:.0e} s before the end")
print("4) IF A CORE AT THE QUANTUM CEILING (0.41 Planck densities [Hypo]) KEEPS ITS SIZE: the horizon shrinks to it before the last second")
for name, m in (("3 Suns", 3), ("Milky Way's hole, 4.3e6", 4.3e6), ("1e11 Suns", 1e11)):
    r = (3*m*MSUN/(4*math.pi*0.41*5.155e96))**(1/3); ml = r*C**2/(2*G); left = life(ml)*YR
    print(f"   {name:26s} core {r:.1e} m; {ml:.1e} kg left; {left:.1e} s = {left/YR:.1e} years before the end")
print("   from then on the core is no longer inside: that is the route closed in V3.33 as dead-end C2, by two reasons (no core left; hoop wall)")
