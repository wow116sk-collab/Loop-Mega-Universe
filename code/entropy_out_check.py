#!/usr/bin/env python3
"""Author, 2026-12-24 21:29: at the birth of life disorder is put to use for a moment. What it takes to order a thing by
throwing its disorder out, for the Earth and for the food of a U1."""
import numpy as np
G=6.67430e-11;c=2.99792458e8;hbar=1.054571817e-34;kB=1.380649e-23;Ms=1.98847e30;yr=3.15576e7;ly=c*yr;aR=7.565733e-16
print("1. Earth: takes few hot photons, gives back many cold ones")
Ts,Te=5772.,255.
P=1361/4*0.70*4*np.pi*6.371e6**2
print(f"   {Ts/Te:.0f} out for each one in; power {P:.1e} W; disorder thrown out {4/3*P*(1/Te-1/Ts):.1e} W/K, that is {4/3*P*(1/Te-1/Ts)/kB:.0e} k per second")
print("2. a chance drop of disorder by dS happens with odds of about exp(-dS/k) (fluctuation theorem)")
for d in (1,10,100): print(f"   {d} k: {np.exp(-d):.1e}")
print("   6.7e111 k: 1 in 10^(%.1e)"%(6.7e111/np.log(10)))
print("3. food of a U1: 4.8e12 holes' worth of light")
M=1e11*Ms;N=4.82e12;TH=hbar*c**3/(8*np.pi*G*M*kB);S=4/3*4*np.pi*G*M**2/(hbar*c)*N;E=N*M*c**2
print(f"   the light: {TH:.1e} K, {S:.1e} k, {E:.1e} J")
for f in (1,10,100,1e4):
    T=TH/f;W=0.75*S*kB*T;V=W/(aR*T**4);R=(3*V/(4*np.pi))**(1/3)/ly
    print(f"   thrown out as light at {T:.0e} K (1/{f:g} of its own): takes {W/E:.1e} of the food and fills a ball of radius {R:.0e} ly")
