#!/usr/bin/env python3
"""Dark energy as the energy of a zone (U1): steady now, gone in the end (author's picture, 2026-12-24).
Needs numpy, scipy and audit_v332_check.py beside it.
A  decay at a rate of its own (Shafieloo, Hazra, Sahni & Starobinsky, arXiv:1610.05192); measured rates from Mukherjee, Shafieloo & Sahni, arXiv:2608.01844
B  the field A of Part II: the lighter it is, the longer it stays steady before it rolls to zero
C  near and far: where the pull of a mass loses to dark energy
"""
import math, os, sys
import numpy as np
from scipy.integrate import solve_ivp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audit_v332_check as au

print("A) DECAY AT A FIXED RATE: rho ~ exp(-Gamma t), w = -1 + Gamma/(3H)")
half = lambda x: math.log(2)/x*au.TH          # billion years
fits = (("Planck+DESI", -0.11, 0.15), ("Planck+DESI+Pantheon+", 0.088, 0.086), ("Planck+DESI+DES-Dovekie", 0.111, 0.079),
        ("Planck+DESI+Union3", 0.12, 0.11), ("P-ACT+DESI", -0.02, 0.15), ("P-ACT+DESI+Pantheon+", 0.131, 0.087),
        ("P-ACT+DESI+DES-Dovekie", 0.151, 0.082), ("P-ACT+DESI+Union3", 0.18, 0.11),
        ("Planck+full shape", -0.26, 0.21), ("Planck+full shape+DES-Dovekie", 0.163, 0.055))
for name, g, e in fits:
    txt = f"half-life {half(g):4.0f} at the central value, " if g > 0 else " "*41
    print(f"   {name:30s} Gamma/H0 = {g:+.3f} +- {e:.3f} ({g/e:+.1f} sigma from no decay); {txt}at least {half(g+2*e):.0f} at 2 sigma" if g+2*e > 0 else name)
print(f"   shortest half-life left at 2 sigma among these fits, all with the first light: {min(half(g+2*e) for _, g, e in fits):.0f} billion years")
print("B) FIELD A, floor zero")
print("   m/H0   w0       wa      push ends, billion years from now")
def push_end(m):
    ai = au.start(m, 0.0); w0, wa = au.today(m, ai, 0.0)[1:]
    h2 = lambda n, a, p: (3*au.OM*math.exp(-3*n)+0.5*m*m*a*a)/(3-0.5*p*p)
    eps = lambda n, a, p: 0.5*(3*au.OM*math.exp(-3*n)/h2(n, a, p)+p*p)
    def f(n, y):
        a, p, t = y
        return [p, -(3-eps(n, a, p))*p-m*m*a/h2(n, a, p), 1/math.sqrt(h2(n, a, p))]
    def ev(n, y): return -10 if n <= 0 else eps(n, y[0], y[1])-1
    ev.terminal, ev.direction = True, 1
    s = solve_ivp(f, [-6, 400], [ai, 0, 0], events=ev, rtol=1e-9, atol=1e-11, dense_output=True)
    return w0, wa, (s.y_events[0][0][2]-s.sol(0)[2])*au.TH
for m in (0.8, 0.5, 0.3, 0.1):
    print("   %.1f  %8.4f %8.4f  %7.0f" % ((m,)+push_end(m)))

print("D) FLOOR ZERO, m = 0.8 H0: light that sets out today")
q, _, _ = au.solve(0.8, au.start(0.8, 0.0), 0.0, 5.0, reach=True)
n = np.linspace(0, 5, 20001); y = q.sol(n)
x, t = (y[2]-y[2][0])*au.CH, (y[3]-y[3][0])*au.TH
for d in (16.7, 46.4):
    print(f"   from {d} billion light-years away it arrives in {np.interp(d, x, t):.0f} billion years")

print("C) NEAR AND FAR")
G, Msun, ly = 6.6743e-11, 1.989e30, 9.4607e15
H0 = au.H0*1e3/3.0857e22
for name, M in (("our group, 2.5e12 Suns", 2.5e12), ("a rich cluster, 1e15 Suns", 1e15)):
    r = (G*M*Msun/(au.OD*H0**2))**(1/3)/ly
    print(f"   {name}: pull = push of dark energy at {r/1e6:.1f} million light-years")
