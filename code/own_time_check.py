#!/usr/bin/env python3
"""Author, 2026-12-24 21:37: a living thing has its own time, made by the disorder it keeps producing; when that stops it is dead.
The same clock read for a person, for two animals and for a U1."""
import numpy as np
G=6.67430e-11;c=2.99792458e8;hbar=1.054571817e-34;kB=1.380649e-23;Ms=1.98847e30;yr=3.15576e7
P,T,m,L=100.,293.,70.,80.
s=P/T;print(f"1. a person at rest, {P:.0f} W into air at {T:.0f} K: {s:.2f} J/K each second = {s/kB:.1e} k; in {L:.0f} years {s*L*yr/m/1e3:.0f} kJ/K for each kg")
print("2. heartbeats in a life (typical rates and life spans, my inputs)")
for n,b,l in (("mouse",600,2.5),("person",70,80),("elephant",30,65)): print(f"   {n}: {b*60*24*365.25*l:.1e}")
print("3. a U1 by the same clock")
kS=lambda M:4*np.pi*G*(M*Ms)**2/(hbar*c)
now=3.1e104;end=4/3*kS(1e11)*4.82e12
print(f"   made so far, nearly all by big holes: {now:.1e} k (Egan & Lineweaver 2010); at the end, all matter in holes of 1e11 Msun that evaporated: {end:.1e} k")
print(f"   share of its life by this clock: {now/end:.0e}; by years: {13.8e9/2.1e100:.0e}")
print("4. how long U0 lives by the same clock, if U1s are spread alike everywhere and nothing fresh is reached (author, 21:37)")
tau=5120*np.pi*G**2*(1e11*Ms)**3/(hbar*c**4)/yr;ly=c*yr;aR=7.565733e-16
V=4/3*np.pi*(6.5e70*ly)**3;T=(1e-207*c**2/aR)**.25;full=4/3*aR*T**3/kB*V/end
print(f"   each region is full of evenly spread light after at most {full:.0e} rounds of {tau:.1e} yr = {full*tau:.0e} yr; no final ceiling, see all_ages_check.py part 7")
print(f"   a front that spreads into fresh U0 at the speed of light has reached {(2*tau/(1*tau))**3:.0f} times more room after 2 rounds than after 1, {10**3} times after 10: it slows but never ends")
