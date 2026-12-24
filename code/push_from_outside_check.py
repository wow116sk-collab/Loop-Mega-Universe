#!/usr/bin/env python3
"""If "dark energy" is only a name: what is measured, and can a pull from outside do it? (author, 2026-12-24)
Needs numpy only. Standard values: Om = 0.31, H0 = 67.4 km/s/Mpc."""
import numpy as np
G, Msun, ly, yr = 6.6743e-11, 1.989e30, 9.4607e15, 3.156e7
H0 = 67.4e3/3.0857e22; Om = 0.31
q_seen, q_none = Om/2-(1-Om), Om/2
print(f"1. speeding up is read as q0 = {q_seen:.2f} (minus = speeding up); with the same matter and no push at all it would be {q_none:+.2f} (slowing)")
r = 1e8*ly
print(f"   two galaxies 100 million light-years apart: the gap speeds up by {-q_seen*H0**2*r:.1e} m/s^2; without a push it would slow by {q_none*H0**2*r:.1e} m/s^2")
print(f"   so the push itself, before matter's slowing is taken off: {(q_none-q_seen)*H0**2*r:.1e} m/s^2 (check: {(1-Om)*H0**2*r:.1e})")
print(f"   with this matter and no push, in flat space: still growing when it reaches today\'s size, at {np.sqrt(Om):.2f} of the real rate")
# 2. a mass outside our sight: relative pull on points around us, averaged exactly over directions (Gauss-Legendre in cos theta)
mu, w = np.polynomial.legendre.leggauss(40)
def out(m, f):                                   # outward pull at distance f in direction m = cos(theta), units GM/D^2, minus the pull at the centre
    d = np.sqrt(1-2*f*m+f*f)
    return (m-f)/d**3-m
for f in (0.01, 0.1, 0.5):
    print(f"2. outside mass at distance 1, sphere of radius {f}: toward it {out(1.0, f)/f:+.2f}, across {out(0.0, f)/f:+.2f}, averaged over all directions {np.sum(w*out(mu, f))/2/f:+.1e}")
