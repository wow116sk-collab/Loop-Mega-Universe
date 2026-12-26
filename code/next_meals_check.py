#!/usr/bin/env python3
"""After Andromeda: are we left behind, more and more alone, until we are L1?  That is the author's picture (26 December 2026): what tears off is dropped little by little from the head of the hole.
The road on to Virgo, to Laniakea's low point and to Shapley, L2 all the way, he gave as a supposition only; it is followed here to see when it could be open at all.
Same shell model as u1_catch_up_check.py (two things and the matter between them, the push spread evenly), but followed to the end and not for 77 trillion years only.
  y = gap on today's ruler, 0 = arrived.  y'' + (2-eps) y' = -(Om_m/2)(1/y^2 - y),  ' = d/d ln a.  Growing mode at the start, tuned to the closing speed of today.
  From a = e^7 on the field A swings many times while space doubles: it thins like matter and does not clump, so eps = 3/2 and the share fc of matter stays put (mean over the last swings).
Closing speed / stretching today:  Virgo 220 +- 70 / 1224 km/s (Karachentsev & Nasonova 2010);  Laniakea's low point, 250 million ly: 419 / 5170, all of our neighbourhood's drift (Cosmicflows-4) taken
as pointing there, so an upper limit;  Laniakea -> Shapley 230 / 17,000 (Cosmicflows-4).  Push: steady for ever, or field A with m = 0.8 H0 and floor zero (Part II).
Limits: one round shell for each gap, nothing else pulls, and the field stays smooth for ever.  It does not: above its own wavelength (Hu, Barkana & Gruzinov 2000) it clumps as matter does.  The last part
says when that length falls below each gap; from then on things go faster, so the later times are upper limits.  Holes per volume: Shankar, Weinberg & Miralda-Escude 2009; Laniakea's mass: Tully et al. 2014.  Needs numpy, scipy, audit_v332_check.py beside it."""
import math, os, sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audit_v332_check as au
OM, TH = au.OM, au.TH                                            # TH in billion years
AI = au.start(0.8, 0.0); N1 = 7.0
def bg(kind, n, A, p):
    if kind == 'steady': h = OM*math.exp(-3*n)+1-OM; return h, 1.5*OM*math.exp(-3*n)/h
    h = (3*OM*math.exp(-3*n)+0.32*A*A)/(3-0.5*p*p); return h, 0.5*(3*OM*math.exp(-3*n)/h+p*p)
def run(kind, e, n1, dense=False):
    def f(n, s):
        y, q, t, A, p = s; h, ep = bg(kind, n, A, p)
        dA, dp = (p, -(3-ep)*p-0.64*A/h) if kind != 'steady' else (0, 0)
        return [q, -(2-ep)*q-OM*math.exp(-3*n)/(2*h)*(1/y**2-y), 1/math.sqrt(h), dA, dp]
    hit = lambda n, s: s[0]-0.02
    hit.terminal = True
    return solve_ivp(f, [-6, n1], [1-e, -e, 0, AI, 0], rtol=1e-9, atol=1e-11, method='DOP853', events=hit, dense_output=dense)
def tune(kind, r):
    g = lambda e: (lambda s: -s[1]/s[0]-r)(run(kind, e, 0).y[:, -1])
    return brentq(g, 1e-7, 2.2e-3)
s = run('field', 1e-6, N1, True); n = np.linspace(N1-1.0, N1, 40001); q = s.sol(n)
fc = float(np.mean([OM*math.exp(-3*a)/bg('field', a, b, c)[0] for a, b, c in zip(n, q[3], q[4])]))
p = (-1+math.sqrt(1+24*fc))/4
print(f'far ahead matter is {100*fc:.1f}% of all that weighs, the field the rest; clumping then grows as (size of space)^{p:.3f}, that is as time^{2*p/3:.3f}: slowly, without end')
hE = lambda n: OM*math.exp(-3*n)/fc
def on(y, q, t, n2=400.):
    f = lambda n, s: [s[1], -0.5*s[1]-fc/2*(1/s[0]**2-s[0])]
    hit = lambda n, s: s[0]-0.02
    hit.terminal = True
    turn = lambda n, s: s[1]+s[0]                                # the real gap a*y stops growing
    z = solve_ivp(f, [N1, n2], [y, q], rtol=1e-9, atol=1e-12, method='DOP853', events=[hit, turn])
    T = lambda n: 2/3/math.sqrt(hE(n))*TH                        # billion years, H = 2/(3t)
    return (T(z.t_events[1][0]) if len(z.t_events[1]) else None), (T(z.t_events[0][0]) if len(z.t_events[0]) else None)
def say(x): return 'never in this run' if x is None else f'{x*1e9:.0e} yr'
for name, rs in (('us -> Virgo', (150/1224, 220/1224, 290/1224)), ("us -> Laniakea's low point (upper limit)", (419/5170,)), ('Laniakea -> Shapley', (230/17000,))):
    for r in rs:
        a = run('steady', tune('steady', r), 12.0); yS = a.y[0, -1]; arr = len(a.t_events[0]) > 0
        b = run('field', tune('field', r), N1); t0 = run('field', tune('field', r), 0).y[2, -1]
        turn, close = on(b.y[0, -1], b.y[1, -1], b.y[2, -1])
        print(f'{name:42s} r = {r:.4f} | steady push: '+('arrives' if arr else f'never; on the ruler of today the gap stops at {100*yS/run("steady", tune("steady", r), 0).y[0, -1]:.0f}% of what it is')+
              f' | push that fades: gap widest at {say(turn)}, closed at {say(close)}')
print('HOW ALONE WE GET: the real gap to Virgo (55 million ly today, closing speed 220 km/s), in million ly')
def gap(kind, ts, r=220/1224, d0=55.):
    e = tune(kind, r); z = run(kind, e, 12.0 if kind == 'steady' else N1, True); n = np.linspace(0, z.t[-1], 200001); q = z.sol(n); y0, t0 = q[0][0], q[2][0]
    t = (q[2]-t0)*TH; g = np.exp(n)*q[0]/y0*d0
    if kind != 'steady':
        f = lambda n, s: [s[1], -0.5*s[1]-fc/2*(1/s[0]**2-s[0])]
        hit = lambda n, s: s[0]-0.02
        hit.terminal = True
        w = solve_ivp(f, [N1, 400.], [q[0][-1], q[1][-1]], rtol=1e-9, atol=1e-12, method='DOP853', events=hit, dense_output=True)
        m = np.linspace(N1, w.t[-1], 200001)[1:]; t = np.r_[t, 2/3/np.sqrt(OM*np.exp(-3*m)/fc)*TH]; g = np.r_[g, np.exp(m)*w.sol(m)[0]/y0*d0]
    k = int(np.argmax(g)); return [float(np.interp(T, t, g)) if T <= t[-1] else float('nan') for T in ts], g[k], t[k]*1e9
ts = (10., 40., 100., 1e3, 1e5)
for kind, nm in (('steady', 'steady push'), ('field', 'push that fades')):
    v, gm, tm = gap(kind, ts); print(f'   {nm:16s} '+', '.join(f'{T:g} billion yr: '+('-' if x != x else f'{x:.3g}') for T, x in zip(ts, v))+('' if kind == 'steady' else f'; widest {gm:.2g} after {tm:.0e} yr'))
print(f'   steady push: nothing farther than {299792.458/67.4/math.sqrt(1-OM)*3.26156:.3g} million ly can ever reach us again (c/H far ahead)')
G, hb, c, Ms, yr = 6.67430e-11, 1.054571817e-34, 2.99792458e8, 1.98847e30, 3.15576e7
print(f'life of the last hole of our own group (1.4e8 Suns): {5120*math.pi*G**2*(1.443e8*Ms)**3/(hb*c**4)/yr:.0e} yr, so it is still there for every one of these meals')
print('when the wavelength of the field, on the ruler of today, falls below the gap (from then on the field clumps too):')
MPC = 299792.458/67.4                                            # c/H0 in Mpc
for name, D in (('Virgo, 55 million ly', 55/3.26156), ("Laniakea's low point, 250", 250/3.26156), ('Shapley, 800', 800/3.26156)):
    g = lambda n: math.log(2*math.pi/(6**.25*math.sqrt(.8*math.sqrt(hE(n))))*MPC/math.exp(n)/D)
    print(f'   {name:28s} after {2/3/math.sqrt(hE(brentq(g, 5, 60)))*TH*1e9:.0e} yr')
rho_m = .315*2.775e11*.674**2; rho_h = 4.2e5
for M in (1e15, 1e17): print(f'all holes that come with {M:.0e} Suns of matter, joined in one: {M*rho_h/rho_m:.1e} Suns; it would last {5120*math.pi*G**2*(M*rho_h/rho_m*Ms)**3/(hb*c**4)/yr:.0e} yr (upper limit: most never sink to one middle)')
