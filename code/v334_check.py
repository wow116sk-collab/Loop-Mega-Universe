#!/usr/bin/env python3
"""Numbers that are new in V3.34 and in no other script: the slowing-down figure for the field A, the tilt that a shrinking stage leaves,
and the disorder of slow food against that of the start."""
import numpy as np
print("1. speeding up today, q0 = 1/2 + 3/2 w Omega")
Om=.31
for n,w in (("constant dark energy, w=-1",-1.),("field A at m=0.8 H0, w0=-0.908",-.908),("matter only, the same amount",0.)):
    print(f"   {n}: {.5+1.5*w*(1-Om) if w else .5*Om:+.2f}")
print("2. tilt of the ripples made while a zone shrinks with pressure w times its density: ns-1 = 3-2nu, nu = 3|1-w|/(2(1+3w)) (Wands 1999; Wilson-Ewing 2013)")
ns=lambda w:4-3*abs(1-w)/(1+3*w)
for n,w in (("cold matter",0.),("light",1/3.),("one field rolling fast",1.)): print(f"   {n}, w={w:.2f}: ns = {ns(w):.3f}")
from scipy.optimize import brentq
for t in (.965,.971): w=brentq(lambda x:ns(x)-t,-.02,.01); print(f"   measured {t}: needs w = {w:.4f} while those ripples are made")
print("3. disorder of the food against that of our start, 1.03e90 k (first light and neutrinos, the part we see)")
for n,s in (("dark matter as heavy slow particles, least",1e87),("most (Egan & Lineweaver 2010)",1e89),("light of 4.8e12 holes of 1e11 Msun",6.7e111)): print(f"   {n}: {s:.1e} k = {s/1.03e90:.0e} of the start")
print("4. disorder that U0 books for the hole of our food, if the surface of a hole counts (Bekenstein 1973): S = 4 pi G M^2/(hbar c)")
G,hb,c,Ms=6.6743e-11,1.054571817e-34,2.99792458e8,1.98847e30
S=4*np.pi*G*(4.8e23*Ms)**2/(hb*c)
print(f"   4.8e23 Suns: {S:.1e} k = {S/1.03e90:.0e} of our start; one hole of 1e11 Suns: {4*np.pi*G*(1e11*Ms)**2/(hb*c):.1e} k")
