#!/usr/bin/env python3
"""Numbers behind AUDIT_V3.32_2026-12-24.md. Needs numpy and scipy only.

1  the floor: what V_min = (2.3 meV)^4 leaves for the rolling field A
2  the DESI comparison: LambdaCDM is the m -> 0 end of the thawing family
3  how far light can ever come, for each floor
4  the recoil gate with and without the in-plane kick
5  figures of the document recomputed: the tensor ratio r, Hawking lifetimes, the Buchdahl limit
Units in 1-3: 8 pi G = 1, H0 = 1; Om = 0.31, O_DE = 0.69 (Part II); H0 = 67.4 km/s/Mpc.

Owners: Klein-Gordon/thawing: Scherrer & Sen 2008. Kick formula: Campanelli et al. 2007
(gr-qc/0702133, K = 6.0e4 km/s, xi = 145 deg); hang-up form: Lousto, Zlochower, Dotti &
Volonteri 2012 (arXiv:1201.1923). The reading is the auditor's.
"""
import math
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

OM, OD, H0 = 0.31, 0.69, 67.4
CH = 299792.458 / H0 * 3.26156e-3      # c/H0 in billion light-years
TH = 977.8 / H0                        # 1/H0 in billion years


def solve(m, ai, floor, n1, reach=False):
    v0 = floor * 3 * OD

    def h2(n, a, p):
        return (3 * OM * math.exp(-3 * n) + v0 + 0.5 * m * m * a * a) / (3 - 0.5 * p * p)

    def f(n, y):
        a, p = y[0], y[1]
        h = h2(n, a, p)
        eps = 0.5 * (3 * OM * math.exp(-3 * n) / h + p * p)
        d = [p, -(3 - eps) * p - m * m * a / h]
        return d + [math.exp(-n) / math.sqrt(h), 1 / math.sqrt(h)] if reach else d

    y0 = [ai, 0, 0, 0] if reach else [ai, 0]
    s = solve_ivp(f, [-6, n1], y0, rtol=1e-9, atol=1e-11, dense_output=True, method="DOP853")
    return s, h2, v0


def today(m, ai, floor):
    s, h2, v0 = solve(m, ai, floor, 0.01)

    def w(n):
        a, p = s.sol(n)
        k = 0.5 * h2(n, a, p) * p * p
        v = v0 + 0.5 * m * m * a * a
        return (k - v) / (k + v)
    return h2(0, *s.sol(0)), w(0), -(w(1e-3) - w(-1e-3)) / 2e-3


def start(m, floor):                   # A_i that gives H = 1 today
    return brentq(lambda a: today(m, a, floor)[0] - 1, 1e-6, 30 / m)


def section1():
    print("1) THE FLOOR")
    g, c, hb, ev = 6.67430e-11, 299792458.0, 1.054571817e-34, 1.602176634e-19
    rho = OD * 3 * (H0 * 1e3 / 3.0857e22) ** 2 / (8 * math.pi * g) * c * c
    s = (rho * (hb * c) ** 3) ** 0.25 / ev * 1e3
    print(f"   all dark energy today = ({s:.3f} meV)^4; (2.3 meV)^4 is {(2.3/s)**4:.2f} of it")
    print(f"   Part VII limit, floor share 0.046 -> ({s*0.046**0.25:.2f} meV)^4")
    print("   floor share   w0       wa      acceleration changes sign at a =   (m = 0.8 H0)")
    for e in (0, 0.0043, 0.046, 0.1, 0.5, 0.9, 0.9999):
        ai = start(0.8, e)
        _, w0, wa = today(0.8, ai, e)
        s1, h2, _ = solve(0.8, ai, e, 6.0)
        n = np.linspace(-1.2, 6, 6000)
        acc = []
        for x in n:
            a, p = s1.sol(x)
            acc.append(1 - 0.5 * (3 * OM * math.exp(-3 * x) / h2(x, a, p) + p * p))
        i = np.where(np.diff(np.sign(acc)) != 0)[0]
        print(f"   {e:9.4f}  {w0:8.4f} {wa:8.4f}   {[round(math.exp(n[j]), 2) for j in i][:3]}")


def section2():
    print("\n2) DESI: THE THAWING FAMILY CONTAINS LambdaCDM")
    _, w0, wa = today(0.05, start(0.05, 0), 0)
    print(f"   m = 0.05 H0 gives (w0, wa) = ({w0:.4f}, {wa:.4f}): the end of the locus is (-1, 0)")
    m0, ma, s0, sa, r = -0.838, -0.617, 0.055, 0.208, -0.894
    ci = np.linalg.inv([[s0 * s0, r * s0 * sa], [r * s0 * sa, sa * sa]])

    def d(p):
        v = np.array(p) - [m0, ma]
        return math.sqrt(v @ ci @ v)
    best = min((d(today(m, start(m, 0), 0)[1:]), m) for m in np.arange(0.1, 2.01, 0.05))
    pin = d(today(0.8, start(0.8, 0), 0)[1:])
    lcdm = d((-1, 0))
    print(f"   Pantheon+: LambdaCDM {lcdm:.2f}, best thawing {best[0]:.2f} at m = {best[1]:.2f}, pinned m = 0.8 {pin:.2f}")
    print(f"   gain in chi^2: best {lcdm**2-best[0]**2:.2f}, pinned {lcdm**2-pin**2:.2f}")
    for k, a, t in (("Pantheon+", 3.04, 2.69), ("Union3", 3.80, 3.28), ("DESY5", 4.33, 3.24), ("+Omega_k", 2.61, 2.12)):
        x = a * a - t * t
        print(f"   {k:10s} gain {x:5.2f} for one extra parameter = {math.sqrt(x):.1f} sigma")


def section3():
    print("\n3) HOW FAR LIGHT CAN EVER COME (billion light-years, today's distances)")
    u = np.linspace(1e-6, 1, 400001)
    a = u * u
    y = 2 * u / np.sqrt(9.2e-5 + OM * a + (1 - OM - 9.2e-5) * a ** 4)
    seen = CH * float(np.sum((y[1:] + y[:-1]) / 2 * np.diff(u)))
    print(f"   seen now: {seen:.1f}")
    for e in (0, 0.0043, 0.046, 0.9999):
        s, _, _ = solve(0.8, start(0.8, e), e, 9.0, reach=True)
        n = np.linspace(0, 9, 6000)
        q = s.sol(n)
        x, t = (q[2] - q[2][0]) * CH, (q[3] - q[3][0]) * TH
        msg = "never" if x[-1] < 240 - seen else f"after {np.interp(240-seen, x, t)/1000:.0f} trillion years"
        lim = "no limit" if e == 0 else f"limit {seen+x[-1]:.0f}"
        print(f"   floor share {e:6.4f}: {lim:10s}; light from a core at 240: {msg}")


def section4():
    print("\n4) RECOIL GATE, share of mergers with a kick above 600 km/s (2 sigma, sigma = 300)")
    rng = np.random.default_rng(1)
    n = 400000

    def iso(a):
        z, p = rng.uniform(-1, 1, n), rng.uniform(0, 2 * np.pi, n)
        r = np.sqrt(1 - z * z)
        return a * np.array([r * np.cos(p), r * np.sin(p), z])

    def kick(q, a1, a2, mode):
        e = q / (1 + q) ** 2
        vm = 1.2e4 * e ** 2 * (1 - q) / (1 + q) * (1 - 0.93 * e)
        vp = 6.9e3 * e ** 2 / (1 + q) * (a2[2] - q * a1[2])
        if mode == "V3.32":
            return np.hypot(vm, vp)
        dp = np.hypot(a2[0] - q * a1[0], a2[1] - q * a1[1]) * np.cos(rng.uniform(0, 2 * np.pi, n))
        if mode == "with in-plane":
            vz = 6.0e4 * e ** 2 / (1 + q) * dp
        else:
            s = 2 * (a2[2] + q * q * a1[2]) / (1 + q) ** 2
            vz = 16 * e ** 2 / (1 + q) * (3677.76 + 2481.21 * s + 1792.45 * s ** 2 + 1506.52 * s ** 3) * dp
        return np.sqrt(vm ** 2 + vp ** 2 + 2 * vm * vp * math.cos(math.radians(145)) + vz ** 2)

    for name, q in (("q = 0.25 (q_typ)", np.full(n, 0.25)), ("q even in 0.1-1", rng.uniform(0.1, 1, n))):
        for mode in ("V3.32", "with in-plane", "hang-up"):
            v = kick(q, iso(0.55), iso(0.55), mode)
            print(f"   {name:17s} {mode:14s} >600: {np.mean(v>600)*100:4.1f}%  >1000: {np.mean(v>1000)*100:4.1f}%"
                  f"  >1750: {np.mean(v>1750)*100:4.1f}%  largest {v.max():.0f} km/s")
    q = rng.uniform(0.1, 1, n)
    e = q / (1 + q) ** 2
    for name, a, vesc, doc in (("field", 0.84, 206, 41), ("dwarf", 0.86, 60, 83)):
        c = rng.uniform(-1, 1, n)
        vm = 1.2e4 * e ** 2 * (1 - q) / (1 + q)
        old = np.hypot(vm, 6.9e3 * e ** 2 * a * c)
        new = kick(q, iso(a), iso(a), "V3.32")
        full = kick(q, iso(a), iso(a), "with in-plane")
        print(f"   {name}: table {doc}%; demo-script form {np.mean(old>vesc)*100:.0f}%, printed form"
              f" {np.mean(new>vesc)*100:.0f}%, with in-plane {np.mean(full>vesc)*100:.0f}%")


def section5():
    print("\n5) FIGURES OF THE DOCUMENT, RECOMPUTED")
    v = (1e16 / 2.435e18) ** 4                    # V / M_pl^4 at V^(1/4) = 1e16 GeV
    eps = v / (24 * math.pi ** 2 * 2.1e-9)        # from A_s = V / (24 pi^2 eps M_pl^4)
    print(f"   epsilon {eps:.2e}, r = 16 epsilon = {16*eps:.4f}, n_s at eta = -0.016: {1-6*eps-0.032:.4f}")
    g, c, hb, ms, yr = 6.67430e-11, 299792458.0, 1.054571817e-34, 1.989e30, 3.156e7

    def life(m):
        return 5120 * math.pi * g ** 2 * m ** 3 / (hb * c ** 4)
    print(f"   lifetime: 8.2 g {life(8.2e-3):.1e} s; 1e9 Suns {life(1e9*ms)/yr:.1e} yr; 1e11 Suns {life(1e11*ms)/yr:.1e} yr")
    print(f"   Buchdahl: (8/9)^1.5 = {(8/9)**1.5:.3f} of the patch")


if __name__ == "__main__":
    section1()
    section2()
    section3()
    section4()
    section5()
