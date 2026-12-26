#!/usr/bin/env python3
"""The head drags things along and leaves a tail; the torn tail dies back into U0 bit by bit; one day the head, out of strength, goes back too (author, 26 December 2026, 14:04).
Two clocks lie in "out of strength", and this holds them apart.
  1. THE RUNNING.  A thing that runs with nothing pulling it loses speed as space widens, v ~ 1/a (standard; E39).  a(t) for a steady push and for field A, m = 0.8 H0, floor zero (Part II).
  2. THE GRIP.  A hole pulls by its mass, and the mass goes out as light, slowly: life ~ M^3 (Hawking 1974), light only (Page 1976), nothing falling in.
Then: who goes back first?  The lighter one, always.  And how much of its life has a hole behind it when half its mass is gone: 7/8, for the mass left is (1 - t/life)^(1/3).
Needs numpy, scipy, audit_v332_check.py beside it."""
import math, os, sys
import numpy as np
from scipy.integrate import solve_ivp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audit_v332_check as au
OM, TH = au.OM, au.TH; AI = au.start(0.8, 0.0)                    # TH in billion years
def a_of(kind, ts, n1):
    def f(n, s):
        t, A, p = s
        if kind == 'steady': return [1/math.sqrt(OM*math.exp(-3*n)+1-OM), 0, 0]
        h = (3*OM*math.exp(-3*n)+0.32*A*A)/(3-0.5*p*p); ep = 0.5*(3*OM*math.exp(-3*n)/h+p*p)
        return [1/math.sqrt(h), p, -(3-ep)*p-0.64*A/h]
    z = solve_ivp(f, [-6, n1], [0, AI, 0], rtol=1e-9, atol=1e-11, method='DOP853', dense_output=True)
    n = np.linspace(-1, n1, 200001); t = (z.sol(n)[0]-z.sol(0)[0])*TH; return [math.exp(np.interp(T, t, n)) for T in ts]
print('1. THE RUNNING: how much of its speed a free runner has left')
ts = (10., 40., 100., 1000.)
for kind, nm, n1 in (('steady', 'steady push', 70.), ('field', 'push that fades', 7.)):
    print(f'   {nm:16s} '+', '.join(f'after {T:g} billion yr {100/a:.2g}%' for T, a in zip(ts, a_of(kind, ts, n1))))
G, hb, c, Ms, yr = 6.67430e-11, 1.054571817e-34, 2.99792458e8, 1.98847e30, 3.15576e7
tau = lambda M: 5120*math.pi*G**2*(M*Ms)**3/(hb*c**4)/yr
print('2. THE GRIP: when a hole left alone has given everything back')
for nm, M in (('a hole of ten Suns', 10.), ('a small galaxy (RGG 118)', 5e4), ('our group', 1.443e8), ('Holmberg 15A', 4e10), ('top of the band of Part V', 1e11), ('all holes of 1e17 Suns of matter in one', 1.1e12)):
    print(f'   {nm:42s} {M:8.1e} Suns: {tau(M):.0e} yr')
print(f'   half of the mass is still there after {100*(1-.5**3):.1f}% of the life, a tenth after {100*(1-.1**3):.1f}%: the grip lets go at the very end')
print(f'   a head only twice as heavy as a bit of its tail lasts 8 times as long, one ten times as heavy 1,000 times')
