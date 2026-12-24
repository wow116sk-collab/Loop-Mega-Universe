#!/usr/bin/env python3
"""How far would U1's core be if the drift that standard theory does not expect is its mark? (author's handle, 2026-12-24)
Needs numpy only. All distances are today's distances.
Inputs: excess drift = measured minus expected. Watkins et al. 2023 (419 against 120 km/s, 200 Mpc/h); CF4++ as quoted in
arXiv:2608.14265 (315, against 139 at 150 Mpc/h); Planck 2014 XIII: no drift above 254 km/s (95%) on Gpc scales; quasar counts,
about twice the 370 km/s expected (Secrest et al. 2021). First light: (k x)^2 Psi <= 5.8 Q, Q = 1.8e-5 (Erickcek, Carroll &
Kamionkowski 2008), as in cosmic_core_distance.py.
Assumption that carries everything [Hypo]: the core left a mark at birth that moves matter but not the first light (tilted
universe, Turner 1991). A plain gravity mark moves both alike and shows no drift (Erickcek et al. 2008).
The step from drift to depth uses the linear growth relation, so read the results as orders of magnitude."""
import numpy as np
c, H0, Om = 299792.458, 67.4, 0.315
f = Om**0.55; CH = c/H0*3.26156e-3                 # c/H0, billion light-years
x, lim, sight = 45.4, 5.8*1.8e-5/3, 46.4
K = lambda v: 3*Om*(v/c)/(2*f)/CH                  # depth needed per billion light-years: Phi0 = K D
near = lambda v: x*x*K(v)/lim                      # nearer than this the first light would show it
far = lambda v: 0.5/K(v)                           # farther than this it must be deeper than a black hole's edge
print("excess km/s | nearest | farthest (trillion ly) | depth at nearest | nearest to farthest, in edges of sight")
for name, v in (("CF4++ 315-139", 176), ("Planck cap", 254), ("Watkins 419-120", 299), ("quasars 2x", 370)):
    print(f"{name:16s} {v:4d} | {near(v)/1000:5.1f} | {far(v)/1000:5.1f} | {K(v)*near(v):.2f} | {near(v)/sight:.0f} to {far(v)/sight:.0f}")
print("if only part of Watkins' 299 km/s belongs to the core, the rest to a nearer lump:")
for s in (0.5, 0.25, 0.1): print(f"   {s:4.0%} = {299*s:3.0f} km/s: {near(299*s)/1000:5.2f} to {far(299*s)/1000:5.1f} trillion ly")
print("published version of the same idea (Ma, Gordon & Feldman 2010): u/c ~ (c/H0)/L")
for u in (254, 299, 400): print(f"   u = {u}: L ~ {CH*c/u/1000:.0f} trillion ly")
print("evenness: a source at D changes the drift across a region of radius r = 0.93 billion ly by about 2 r/D")
for D in (1.5, 3000., 8000.): print(f"   source at {D:g} billion ly: {2*0.93/D*100:.2g}%")
def u(l, b): l, b = np.radians([l, b]); return np.array([np.cos(b)*np.cos(l), np.cos(b)*np.sin(l), np.sin(b)])
def ang(p, q): return np.degrees(np.arccos(p@q/np.linalg.norm(p)/np.linalg.norm(q)))
drift = u(298, -8)
exc = 1.40e-2*u(233, 34)-0.55e-2*u(264.02, 48.25)   # far-galaxy dipole minus the part expected from our own motion (rough mean)
tilt = -exc                                         # way all matter would slide against the first light, if that excess is a tilt
l = np.degrees(np.arctan2(tilt[1], tilt[0])) % 360; b = np.degrees(np.arcsin(tilt[2]/np.linalg.norm(tilt)))
print(f"directions: drift (298, -8); slide implied by the far-galaxy excess ({l:.0f}, {b:.0f}); {ang(drift, tilt):.0f} deg apart")
