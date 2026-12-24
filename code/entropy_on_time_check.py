#!/usr/bin/env python3
"""Author, 2026-12-24 21:36: U0 is where disorder is thrown, because it sticks to U0's line of time.
What each bit of light carries along its path, how much U0 can take, and what each round costs."""
import numpy as np
G=6.67430e-11;c=2.99792458e8;hbar=1.054571817e-34;kB=1.380649e-23;Ms=1.98847e30;yr=3.15576e7;ly=c*yr;aR=7.565733e-16
z3=1.2020569
print(f"1. one photon of heat light carries {2*np.pi**4/45/z3:.2f} k and keeps it as long as it hits nothing, in still or in stretching space")
S=6.7e111; E=8.6e70
print("2. how much a still U0 can take: region the food comes from, 6.5e70 ly at 1e-207 kg/m3")
rho=1e-207;V=4/3*np.pi*(6.5e70*ly)**3;Tm=(rho*c**2/aR)**.25;Smax=4/3*aR*Tm**3/kB*V
print(f"   all its energy as evenly spread light: {Tm:.1e} K, {Smax:.1e} k; one round throws out {S:.1e} k: full after {Smax/S:.0e} rounds")
print("3. what a round costs in food, thrown out as light f times colder than the food")
TH=hbar*c**3/(8*np.pi*G*1e11*Ms*kB)
for f in (10,100,1e4):
    w=0.5/f;print(f"   f={f:g}: {100*w:g}% per round; half of the food is gone after {np.log(2)/-np.log1p(-w):.0f} rounds; only holes above {1e11*f:.0e} Msun are cold enough to eat that light, and they last {5120*np.pi*G**2*(1e11*f*Ms)**3/(hbar*c**4)/yr:.0e} yr")
