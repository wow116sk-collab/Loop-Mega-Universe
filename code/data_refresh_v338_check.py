#!/usr/bin/env python3
"""V3.38: the measured values that changed, or that this file had taken from one source only, held against what the chain gives.
Usage: data_refresh_v338_check.py [DATA]   DATA holds bao_data and sn_data of github.com/CobayaSampler (as for push_fit.py).
Part 3 needs camb. Every measured number carries its source; everything else is worked out here."""
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import push_fit as P
from scipy.optimize import minimize
sig = lambda d, *e: abs(d) / np.sqrt(sum(x * x for x in e))

print('1. THE PUSH AGAINST THE CORRECTED SUPERNOVA SETS (w0, wa with DESI DR2 and the first light; Gauss, distance in sigma, two numbers at once, quoted as one)')
# w0, wa of the field A at today, for each mass (Om = 0.31)
def w0wa(m, Om=.31):
    r, H, w = P.run(P.shoot(m, Om), m, Om)
    return w[-1], -(w[-1] - w[-2]) / P.h_
ms = np.arange(.1, 1.61, .05); L = np.array([w0wa(m) for m in ms]); pin = np.array(w0wa(.8))
print(f'   field A at m = 0.8 H0: w0 = {pin[0]:.3f}, wa = {pin[1]:.3f}')
def dist(c, s, rho, pts):
    C = np.array([[s[0]**2, rho*s[0]*s[1]], [rho*s[0]*s[1], s[1]**2]]); Ci = np.linalg.inv(C); d = np.atleast_2d(pts) - c
    return np.sqrt(np.einsum('ij,jk,ik->i', d, Ci, d))
sets = [('Pantheon+ as in DESI DR2', (-.838, -.617), (.055, .208), -.894, '2.8'),       # chains, V3.8
        ('Pantheon+ corrected (Hoyt+ 2026)', (-.813, -.68), (.055, .205), -.894, '3.2'),
        ('Union3 as in DESI DR2', (-.667, -1.09), (.088, .29), None, '3.8'),
        ('Union3.1 (Hoyt+ 2026)', (-.719, -.95), (.084, .275), None, '3.4'),
        ('DES-Dovekie (Popovic+ 2026)', (-.803, -.72), (.054, .21), -.89, '3.2; 3.4 by Hoyt+')]
from scipy.optimize import brentq
rU = brentq(lambda r: dist((-.667, -1.09), (.088, .29), r, [-1, 0])[0] - 3.80, -.99, -.5)   # this file's own 3.80 from the chains fixes rho for Union
for n, c, s, r, q in sets:
    r = rU if r is None else r; a = dist(c, s, r, [-1, 0])[0]; l = dist(c, s, r, L); p = dist(c, s, r, pin)[0]
    print(f'   {n:36s} rho {r:.3f} | constant push {a:.2f} (published {q}) | field A, best {l.min():.2f} at m = {ms[l.argmin()]:.2f} | at m = 0.8: {p:.2f}')

print('2. WHAT GALAXIES (DESI DR2) AND THE FIRST LIGHT GIVE FOR THE ZONE, WITH NO SUPERNOVAE')
def tot(p, m):
    if not (.27 < p[0] < .37 and .55 < p[1] < .8 and .02 < p[2] < .025): return 1e6
    a, b, _ = P.chi_bc(p, m); return a + b
fit = {}
for m in (0, .8):
    r = minimize(tot, [.303, .68, .0224], args=(m,), method='Nelder-Mead', options=dict(xatol=1e-7, fatol=1e-6, initial_simplex=[[.303,.68,.0224],[.309,.68,.0224],[.303,.674,.0224],[.303,.68,.0225]]))
    Om, h, wb = r.x; Or = 4.184e-5 / h**2; z = np.concatenate([np.linspace(0, 3, 601), np.geomspace(3.01, 1200, 900)])
    E = np.sqrt(P.E2(z, Om, Or, m)); age = np.trapezoid(1 / ((1 + z) * E), z) * 977.8 / (100 * h) + .00037
    fit[m] = dict(Om=Om, h=h, wb=wb, age=age)
    print(f'   m = {m}: chi2 {r.fun:.1f}, matter {Om:.4f}, H0 {100*h:.2f}, age {age:.2f} billion years')
A, K = fit[.8], fit[0]

print('3. HOW CLUMPED MATTER IS TODAY, S8 (the row that was missing)')
try:
    import camb
    def S8(f, m, ns, lnA=np.log(21.0)):
        pr = camb.CAMBparams(); mnu = .06; h = f['h']
        pr.set_cosmology(H0=100*h, ombh2=f['wb'], omch2=f['Om']*h*h - f['wb'] - mnu/93.14, mnu=mnu, omk=0, tau=.0544)
        pr.InitPower.set_params(As=np.exp(lnA)*1e-10, ns=ns); pr.set_matter_power(redshifts=[0.], kmax=5.)
        if m:
            r, H, w = P.run(P.shoot(m, f['Om']), m, f['Om']); pr.set_dark_energy_w_a(np.exp(P.X), np.clip(w, -1 + 1e-9, None), dark_energy_model='fluid')
        s = camb.get_results(pr).get_sigma8_0(); return s, s*np.sqrt(f['Om']/.3)
    for n, f, m, ns in (('constant push, n_s 0.9649', K, 0, .9649), ('constant push, n_s 0.9621', K, 0, .9621), ('field A m = 0.8, n_s 0.9621', A, .8, .9621)):
        s, S = S8(f, m, ns); print(f'   {n:30s} sigma8 {s:.4f}  S8 {S:.4f}')
    e = .008                                            # error of the prediction itself: matter, strength of the ripples (Planck+ACT+SPT+DESI size)
    for n, v, up, lo in (('DES year 6, lensing and galaxies (2026)', .789, .012, .012), ('DES year 6, lensing alone (2026)', .794, .009, .012), ('KiDS-Legacy, lensing (Wright+ 2025)', .815, .016, .021), ('first light alone, Planck+ACT+SPT', .836, .012, .013)):
        x = up if S > v else lo; print(f'   against {n:42s} {v} +{up} -{lo}: {S-v:+.3f} = {sig(S-v, x, e):.1f} sigma')
except ImportError:
    print('   camb is not installed: part 3 skipped')

print('4. THE RATE OF WIDENING, BY WAYS THAT DO NOT SHARE A LADDER')
S = P.sn('DES re-analysis (Dovekie)'); g = np.linspace(.2, .45, 51); Omd = []
for o in g:
    zz = P.zf; I = np.concatenate([[0], np.cumsum((1/np.sqrt(o*(1+zz[1:])**3+1-o) + 1/np.sqrt(o*(1+zz[:-1])**3+1-o))/2*np.diff(zz))]); Omd.append(P.chi_sn(S, I))
Omd = g[np.argmin(Omd)]
def f_dt(zl, zs, Om, m):                                # time-delay distance in units of c/H0, flat space
    zz = P.zf; I = P.cumulative_simpson(1/np.sqrt(P.E2(zz, Om, 9.1e-5, m)), x=zz, initial=0); cl, cs = np.interp([zl, zs], zz, I)
    return cl*cs/(cs - cl)
rat = [f_dt(zl, zs, A['Om'], .8)/f_dt(zl, zs, Omd, 0) for zl, zs in ((.3, 1.2), (.6, 1.7), (.9, 2.4))]
print(f'   lensed quasars: the published 71.1 takes a constant push with matter {Omd:.3f} (from the Dovekie table). Read with field A it is {71.1*rat[0]:.1f}, {71.1*rat[1]:.1f}, {71.1*rat[2]:.1f} for a near, a middle and a far lens')
for n, v, up, lo in (('local network (H0DN 2026)', 73.50, .81, .81), ('lensed quasars (TDCOSMO 2026)', 71.1, 2.4, 2.3), ('  the same, read with field A', 71.1*rat[1], 2.4, 2.3), ('red giants and carbon stars (CCHP 2025)', 68.81, np.hypot(1.79, 1.32), np.hypot(1.79, 1.32)), ('weight of matter and light (DESI DR1, 2026)', 69.0, 2.5, 2.5)):
    print(f"   {n:44s} {v:.2f} +{up:.2f} -{lo:.2f} | field A {100*A['h']:.1f}: {sig(v-100*A['h'], lo, .4):.1f} sigma | constant push {100*K['h']:.1f}: {sig(v-100*K['h'], lo, .3):.1f} sigma")

print('5. SINGLE ROWS')
print(f'   helium, chain 0.2470: LBT 0.2458+-0.0013 {sig(.2470-.2458,.0013):.1f} sigma; EMPRESS XV 0.2402+-0.0040 {sig(.2470-.2402,.0040):.1f} sigma')
for n, a, e in (('oldest of 146,810 stars (Banik+ 2026), start of stars +0.2', 14.00, np.hypot(.18, .4)), ('69 globular clusters (Valcin+ 2026), age of the zone', 13.81, np.hypot(.25, .23)), ('160 old stars (Tomasetti+ 2026), age of the zone', 13.8, np.hypot(1.0, 1.4)), ('HD 140283, tremors (Lundkvist+ 2025)', 14.2, .4), ('HD 140283, size and light (Tang & Joyce 2021)', 12.0, .5)):
    print(f"   {n}: {a}+-{e:.2f}; zone {A['age']:.2f} with field A, {K['age']:.2f} constant; difference {a-A['age']:+.2f} = {(a-A['age'])/e:+.1f} sigma (a star may be younger than the zone, not older)")
print(f'   counts of far radio galaxies: (3.67 - 1)/0.49 = {2.67/.49:.1f} sigma (Boehme+ 2025)')
for M in (4.9e9, 2.6e9, 1.2e9): print(f'   NGC 1277 at {M:.1e}: {M/4.3e6:.0f} times our hole; above the usual line by {np.log10(M) - (8.32+5.64*np.log10(317/200)):+.2f} dex; mean of the six relics {(.227*6 - .24 + np.log10(M)-(8.32+5.64*np.log10(317/200)))/6:+.3f}')
for r in (.0018, .0039, .0043, .009): print(f'   ripples of gravity r = {r}: LiteBIRD after its new plan (0.002 in all) sees {r/.002:.1f} sigma; the larger Simons Observatory (0.0012 by 2035, forecast) {r/.0012:.1f}')
print('   dark matter that turns into light lives at least 2.46e11 years (Alvi+ 2022); the chain asks for 2e28: no measurement reaches that, factor %.0e' % (2e28/2.46e11))
mX = 130.9*.9315; Er = 248e-6; vmax = (544 + 247)/299792.458          # xenon; GeV; escape speed plus the Earth's own, as the detector teams use
def Emax(m): mu = m*mX/(m + mX); return 2*mu*mu*vmax**2/mX*1e6
m = np.geomspace(1, 1e4, 40001); need = m[np.argmax(np.array([Emax(x) for x in m]) >= 248)]
print(f'   the odd knock in LZ, 248 keV (Akerib+ 2026): a grain of 5.03 GeV gives a xenon nucleus at most {Emax(5.03):.1f} keV; 248 keV asks for a grain of at least {need:.0f} GeV that hits like a ball')
print('   knocks between grains: the chain 7e-16 cm2/g; clusters allow below 0.63 (Jee+ 2026), 0.613 (arXiv:2508.20179), 0.35 (Sagunski+ 2021), 2 (Wittman+ 2018)')
