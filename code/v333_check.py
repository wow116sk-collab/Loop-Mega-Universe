#!/usr/bin/env python3
"""Numbers added in V3.33. Needs numpy, scipy and audit_v332_check.py beside it.
A  a zone whose floor is exactly zero (author, 2026-12-24): when the push ends, how far light comes, H at the last flash
B  share of mergers that throw the hole out, for the archetypes of Part I section 4, draw stated
"""
import math
import os
import sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audit_v332_check as au

print("A) FLOOR ZERO, m = 0.8 H0, H0 = 67.4 km/s/Mpc")
m, e = 0.8, 0.0
s, h2, v0 = au.solve(m, au.start(m, e), e, 9.0, reach=True)
n = np.linspace(0, 9, 60001)
q = s.sol(n)
A, p, x, t = q[0], q[1], (q[2]-q[2][0])*au.CH, (q[3]-q[3][0])*au.TH
acc = np.array([1-0.5*(3*au.OM*math.exp(-3*k)/h2(k, a, b)+b*b) for k, a, b in zip(n, A, p)])
i = int(np.where(np.diff(np.sign(acc)) != 0)[0][0])
j = int(np.where(np.diff(np.sign(A)) != 0)[0][0])
print(f"   acceleration first ends at a = {math.exp(n[i]):.2f}, {t[i]:.1f} billion years from now")
print(f"   field first reaches its floor at a = {math.exp(n[j]):.2f}, {t[j]:.1f} billion years from now")
seen = 46.4
for d in (63, 100, 240):
    print(f"   light from {d} billion ly (today's distance) arrives in {np.interp(d-seen, x, t, right=np.nan)/1000:.3g} trillion years")
print(f"   H when a 1e11-Sun hole flashes, 2/(3t) at 2.1e100 yr: {2/(3*2.1e100):.1e} per year (today {1/(au.TH*1e9):.1e})")

print("\nB) RECOIL, share of mergers above the escape speed; spins at random, 400,000 draws")
rng = np.random.default_rng(1)
N = 400000
def iso(a):
    z, f = rng.uniform(-1, 1, N), rng.uniform(0, 2*np.pi, N)
    r = np.sqrt(1-z*z)
    return a*np.array([r*np.cos(f), r*np.sin(f), z])
def kick(q, a1, a2, inplane):
    y = q/(1+q)**2
    vm = 1.2e4*y**2*(1-q)/(1+q)*(1-0.93*y)
    vp = 6.9e3*y**2/(1+q)*(a2[2]-q*a1[2])
    if not inplane:
        return np.hypot(vm, vp)
    dp = np.hypot(a2[0]-q*a1[0], a2[1]-q*a1[1])*np.cos(rng.uniform(0, 2*np.pi, N))
    vz = 6.0e4*y**2/(1+q)*dp
    return np.sqrt(vm**2+vp**2+2*vm*vp*math.cos(math.radians(145))+vz**2)
print("   archetype   spin  v_esc | q = 0.25: printed, with in-plane | q even in 0.1-1: printed, with in-plane")
for name, a, v in (("field", 0.84, 206), ("cluster", 0.55, 600), ("cluster", 0.55, 1000), ("cluster", 0.55, 1750), ("dwarf", 0.86, 60)):
    r = []
    for qq in (np.full(N, 0.25), rng.uniform(0.1, 1, N)):
        for ip in (False, True):
            r.append(100*np.mean(kick(qq, iso(a), iso(a), ip) > v))
    print(f"   {name:9s}  {a:.2f}  {v:5d} | {r[0]:5.1f}% {r[1]:5.1f}% | {r[2]:5.1f}% {r[3]:5.1f}%")
