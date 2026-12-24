#!/usr/bin/env python3
"""Do we still catch up with the head of the funnel? (author's picture, 2026-12-24: head, tail, speed that dies down)
Needs numpy, scipy and audit_v332_check.py beside it.
Shell model: two things and the matter between them, followed as a shell around the hole; the push is spread evenly.
  y = gap measured on today's ruler (1 today, 0 = arrived).  y'' + (2-eps) y' = -Om a^-3/(2 h^2) (1/y^2 - y),  ' = d/d ln a
  growing mode at the start, tuned so that the closing speed today is the measured one.
Inputs, closing speed / stretching between them today:
  us -> Virgo              220 +- 70 / 1224 km/s, 55 million ly  (Karachentsev & Nasonova 2010, arXiv:1002.2085)
  Laniakea -> Shapley      230 / 17,000 km/s, 800 million ly (Cosmicflows-4, laniakea_shapley_fall.py); its own drift in that
                           direction is 250 to 380, but Shapley moves too, so the gap closes at only ~230
Push: (a) steady for ever; (b) field A, m = 0.8 H0, floor zero (Part II, V3.33).
Limit: (b) takes the field as smooth; that holds to the end of the run (a = e^7, ~1,100 times today), not for ever."""
import math, os, sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, sys.argv[1] if len(sys.argv) > 1 else '.')
import audit_v332_check as au
OM, TH, CH = au.OM, au.TH, au.CH
AI = au.start(0.8, 0.0)

def bg(kind, n, A=0.0, p=0.0):                       # h^2 and eps
    if kind == "steady":
        h = OM*math.exp(-3*n)+1-OM; return h, 1.5*OM*math.exp(-3*n)/h
    h = (3*OM*math.exp(-3*n)+0.32*A*A)/(3-0.5*p*p); return h, 0.5*(3*OM*math.exp(-3*n)/h+p*p)

def run(kind, e, n1):
    def f(n, s):
        y, q, t, x, A, p = s
        h, ep = bg(kind, n, A, p)
        dA, dp = (p, -(3-ep)*p-0.64*A/h) if kind != "steady" else (0, 0)
        return [q, -(2-ep)*q-OM*math.exp(-3*n)/(2*h)*(1/y**2-y), 1/math.sqrt(h), math.exp(-n)/math.sqrt(h), dA, dp]
    hit = lambda n, s: s[0]-0.02
    hit.terminal = True
    return solve_ivp(f, [-6, n1], [1-e, -e, 0, 0, AI, 0], rtol=1e-8, atol=1e-10, method="DOP853", dense_output=True, events=hit)

def tune(kind, r):                                   # start that gives closing/stretching = r today
    g = lambda e: (lambda s: -s[1]/s[0]-r)(run(kind, e, 0).y[:, -1])
    return brentq(g, 1e-7, 2.2e-3)

print("WHERE ON THE FUNNEL: two readings that do not agree, so our place on it is not settled")
print("  by speed, head = 100 = speed of light at a black hole's edge")
print(f"   drift of our whole neighbourhood 419 km/s = {419/299792.458*100:.2f};  toward Shapley 230 km/s = {230/299792.458*100:.2f}")
print("  by depth, if U1's core makes the 299 km/s excess (u1_core_from_excess_check.py); 0.5 = a black hole's edge")
for D in (3600, 8200): print(f"   core at {D} billion ly: depth where we stand {3*0.315**0.45*(299/299792.458)/2/CH*D:.2f}")
for name, r, v0, d0 in (("us -> Virgo", 220/1224, 220, 55), ("us -> Virgo, high end", 290/1224, 290, 55),
                        ("Laniakea -> Shapley", 230/17000, 230, 800)):
    for kind, n1 in (("steady", 6.0), ("floor zero", 7.0)):
        s = run(kind, tune(kind, r), n1); S = s.sol
        n = np.linspace(-3, s.t[-1], 60001); q = S(n); y0 = S(0)[0]; t = (q[2]-S(0)[2])*TH
        h = np.array([math.sqrt(bg(kind, a, b, c)[0]) for a, b, c in zip(n, q[4], q[5])])
        v = -np.exp(n)*h*q[1]; v = v/np.interp(0, n, v)*v0          # closing speed, km/s
        gap = np.exp(n)*q[0]/y0*d0                                   # real gap, million ly
        net = np.gradient(gap, t); turn = np.where((net[:-1] > 0) & (net[1:] <= 0) & (n[1:] > 0))[0]
        k = int(np.argmax(v[(n < 1.5)]))
        at = lambda T, z: np.interp(T, t, z)
        end = f"gap stops growing after {t[turn[0]]:.3g} billion years at {gap[turn[0]]:.3g} million ly" if len(turn) else f"gap still growing at the end of the run ({t[-1]:.2g} billion years)"
        print(f"{name:30s} {kind:10s} speed peaks {abs(t[k]):.1f} billion years {'ago' if t[k] < 0 else 'from now'}; now {v0}, in 10/38/100: {at(10,v):.0f}/{at(38,v):.0f}/{at(100,v):.1f} km/s; "
              f"gap in 38: {at(38,gap):.0f} million ly; on today's ruler it closes by {100*(1-q[0][-1]/y0):.0f}%; {end}")
print("IF THE SPEED JUST RUNS ON (no more pull), the whole way still ahead on today's ruler")
for kind, n1 in (("steady", 6.0), ("floor zero", 7.0)):
    s = run(kind, 1e-6, n1); n = np.linspace(0, n1, 60001); q = s.sol(n)
    h = np.array([math.sqrt(bg(kind, a, b, c)[0]) for a, b, c in zip(n, q[4], q[5])])
    I = np.trapezoid(np.exp(-2*n)/h, n)
    print(f"   {kind}: 419 km/s covers {419/299792.458*I*CH*1000:.0f} million ly in all time")
print("U1'S CORE at 3,600 to 8,200 billion ly (u1_core_from_excess_check.py)")
for D in (3600, 8200): print(f"   {D}: the space between grows at {D/CH:.0f} times the speed of light")
print("MASS LOSS: the Sun loses 6.13e-14 of itself a year: %.2f%% in 10 billion years" % (6.13e-14*1e10*100))
