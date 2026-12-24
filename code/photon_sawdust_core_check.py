#!/usr/bin/env python3
"""Sawdust = the light in U0; the patch of high energy = the core of a black hole (author, 2026-12-24).
Standard library only. Model part [Hypo]: matter in the core is squeezed to the quantum ceiling, 0.41 Planck densities
(Ashtekar, Pawlowski & Singh 2006), and the new space swells inside the hole (Frolov, Markov & Mukhanov 1990).
A core that comes out when the hole is nearly gone is closed in V3.33 (dead-end C2) and is not used here.
LMU's inflation density 1.1e84 kg/m3 as in pressure_flip_check.py."""
import math
G, C, HB, KB, EV, MSUN = 6.6743e-11, 2.99792458e8, 1.054572e-34, 1.380649e-23, 1.602177e-19, 1.989e30
RP, RINF = 5.155e96, 1.1e84
planck = math.sqrt(HB*C**5/G)/EV
light = lambda suns: 2.7*HB*C**3/(8*math.pi*G*suns*MSUN)/EV              # mean energy of a hole's light over its life, eV
floor = (5.11e5)**2/planck                                              # weakest light that can still make an electron and a positron (Breit & Wheeler 1934)
print("1) CAN LIGHT IN U0 BURN BY ITSELF? Partner: the hottest light a flash can give, about the Planck energy, %.1e eV" % planck)
print(f"   the light must have at least {floor:.1e} eV each: only holes below {light(1)/floor:.0e} Suns give that")
for m in (1e11, 1.44e8, 4.3e6, 1e5, 10):
    e = light(m); print(f"   hole of {m:.3g} Suns: {e:.1e} eV each, " + (f"{floor/e:.0e} times too weak" if e < floor else "strong enough to make a pair, if the two ever meet"))
print("   a pair holds only the energy that the two lights brought: nothing stored is let out, so no fire spreads either way")
print("2) THE CORE of a 1e11-Sun hole, swelling inside")
rc = 0.41*RP
r = (3*1e11*MSUN/(4*math.pi*rc))**(1/3)
hub = C/math.sqrt(8*math.pi*G/3*RINF); size = r*(rc/RINF)**0.25
print(f"   radius {r:.1e} m, {rc/RINF:.0e} times denser than the start of inflation needs")
print(f"   thinned as light to the inflation density it is {size:.0e} m, needed {hub:.0e} m: {size/hub:.0e} times enough")
