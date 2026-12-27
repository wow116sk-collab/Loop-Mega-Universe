#!/usr/bin/env python3
"""push_is_the_brake_check.py  --  is the brake on the powder the push, field A?  (author, 26 December 2026)

The author's line: what slows the powder at the end of the tail is A.
Part 1  Virgo (the head) and our group (the powder): the pull on us against the push on us, today; the distance at
        which they are equal; and the same shell from the start to today, with the push and without it.
Part 1b the same with the thinner matter measured round us (0.08 in place of 0.315; Karachentsev et al. 2014), at two
        distances (16.5: Mei et al. 2007; 17.0) and two ages. Added 27 December: it takes back the plain reading of
        part 1. Without a push we come back only if the matter round us is as dense as the mean of the universe.
Part 2  how much of the stretching itself (H^2), which wears down every motion of a thing's own as dv/dt = -H v,
        comes from the push, now and before.
Part 3  the powder model (magnet_powder_check.py, case C) with a push added, the same for every grain, big or small.

Push: a constant one (w = -1), and field A of Part II as it is today (w0 = -0.908; m = 0.8 H0).
Numbers: Karachentsev & Nasonova 2010 (17.0 Mpc, 72 km/s/Mpc, 220 +- 70 km/s); Kashibadze et al. 2018, 2020
(7.4 +- 0.9 x 10^14 Suns); Planck 2018 (0.315, age 13.8). Owners: Friedmann; Peebles 1980 (motions wear down);
Chernin et al. 2010 (the line round Virgo where push and pull are equal).
Run:  python3 push_is_the_brake_check.py [outdir]     needs magnet_powder_check.py beside it, gcc, numpy; ~6 min (--short: without part 3).
"""
import sys, os, math, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import magnet_powder_check as mp

G, LY, GYR = 4.30091e-9, 3.26156, 1 / 977.792          # Mpc (km/s)^2/Msun ; Mly in a Mpc ; 1 Gyr in Mpc/(km/s)
D, H, FALL, DF, MV, DMV = 17.0, 72.0, 220.0, 70.0, 7.4e14, 0.9e14
OM, OA, AGE = 0.315, 0.685, 13.8
HP = 67.4                                              # the push goes by its own measured strength, OA HP^2
RHO = OM * 2.775e11 * 0.674**2
SEEN = H * D - FALL


def shell(M, oa, r_end=D, t_end=AGE * GYR, h=HP):
    """speed today of a shell that left together with everything else and stands at r_end after t_end.
    v^2 = 2GM/r + L r^2 + 2E,  L = oa h^2 ; E is found from the age"""
    L = oa * h * h
    def age(E):
        u = np.linspace(0, 1, 200001)[1:]; r = r_end * u * u                 # r = r_end u^2 keeps the start smooth
        q = 2 * G * M / r + L * r * r + 2 * E
        if (q <= 0).any(): return np.inf
        f = 2 * r_end * u / np.sqrt(q); return float(((f[1:] + f[:-1]) / 2).sum() * (u[1] - u[0]) + f[0] * u[0] / 2)
    lo, hi = -G * M / r_end * 1.5, 5 * G * M / r_end
    for _ in range(80):
        E = (lo + hi) / 2
        if age(E) > t_end: lo = E
        else: hi = E
    E = (lo + hi) / 2; v = math.sqrt(2 * G * M / r_end + L * r_end**2 + 2 * E)
    return v, E


def part1():
    print("PART 1  Virgo pulls, A pushes: us, 55 million light-years off")
    Mb = 4 / 3 * math.pi * D**3 * RHO; M = MV + Mb; pull = G * M / D**2
    for n, f in (("constant push", 1.0), ("field A today, w0 = -0.908", (3 * 0.908 - 1) / 2)):
        push = f * OA * HP**2 * D; pv = lambda m: (G * m / (f * OA * HP**2))**(1 / 3)
        print(f"  {n:28s} push / pull on us = {push/pull:.1f}   equal at {pv(MV)*LY:.0f} million light-years from Virgo ({pv(MV-DMV)*LY:.0f} to {pv(MV+DMV)*LY:.0f}; Virgo's own mass)")
    m = 1.9e12; print(f"  the same line round our own group: {(G*m/(OA*HP**2))**(1/3)*LY:.1f} million light-years: a bigger head reaches farther, as the cube root of its weight")
    print(f"  seen: we fall behind by {SEEN:.0f} +- {DF:.0f} km/s")
    for n, oa in (("with the push all along", OA), ("without any push", 0.0)):
        R = [shell(MV + dm + Mb, oa) for dm in (0, -DMV, DMV)]
        L = oa * HP**2
        def fate(E, Mx):                                 # turns round if v^2 reaches 0 somewhere outside
            r = np.geomspace(D, 1e5 * D, 400000); return "comes back" if (2 * G * Mx / r + L * r * r + 2 * E <= 0).any() else "gone for good"
        print(f"  same mass, same distance, same age, {n:24s}: {R[0][0]:.0f} km/s ({R[2][0]:.0f} to {R[1][0]:.0f}); {fate(R[0][1], M)}"
              + f"  [{fate(R[2][1], MV+DMV+Mb)} / {fate(R[1][1], MV-DMV+Mb)}]")


def part1b():
    print("\nPART 1b  does the speed tell a push from no push?  seen: 1004 +- 70 (Mei et al. 2007) or 946 +- 35 (Binggeli et al. 1993)")
    for om, n in ((OM, "matter round us as the mean, 0.315"), (0.08, "matter round us as measured, 0.08")):
        A, B, back, k = [], [], 0, 0
        for d in (16.5, 17.0):
            for age in (13.0, 13.8):
                for mv in (MV - DMV, MV, MV + DMV):
                    M = mv + om / OM * 4 / 3 * math.pi * d**3 * RHO
                    A.append(shell(M, OA, d, age * GYR)[0]); v, E = shell(M, 0.0, d, age * GYR); B.append(v); back += E < 0; k += 1
        M = MV + om / OM * 4 / 3 * math.pi * D**3 * RHO
        print(f"  {n:36s} with push {min(A):.0f} to {max(A):.0f}   without {min(B):.0f} to {max(B):.0f} (comes back in {back} of {k})   push / pull today {OA*HP**2*D/(G*M/D**2):.1f}")


def part2():
    print("\nPART 2  own motions wear down as dv/dt = -H v: share of H^2 that is the push (constant push)")
    for z in (0, 0.3, 0.5, 1, 2, 5):
        a = OM * (1 + z)**3; print(f"  z = {z:<4}: {100*OA/(a+OA):4.0f}%", end="")
    a = (OM / OA)**(1 / 3); t = 2 / (3 * 67.4 * math.sqrt(OA)) * np.arcsinh([math.sqrt(OA / OM) * a**1.5, math.sqrt(OA / OM)]) / GYR
    print(f"\n  half and half {t[1]-t[0]:.1f} billion years ago")


def part3(out):
    src = mp.C.replace("const char*out=g[10];", "const char*out=g[10];double w2=atof(g[11]);")
    k = "a[0][i]=ax;a[1][i]=ay;a[2][i]=az;}"; assert src.count(k) == 1 and "w2=atof" in src
    src = src.replace(k, "ax-=w2*dx;ay-=w2*dy;az-=w2*dz;" + k)      # push away from the head, by distance only
    d = tempfile.mkdtemp(); f = os.path.join(d, "p.c"); exe = os.path.join(d, "p"); open(f, "w").write(src)
    subprocess.run(["gcc", "-O3", "-march=native", "-ffast-math", "-o", exe, f, "-lm"], check=True)
    def one(j):
        rb, s = j; w2 = 0 if rb is None else rb**-3
        t = subprocess.run([exe, str(mp.N), "1", "1", "0", str(s), str(mp.T), str(mp.BETA), str(mp.MS), str(mp.V0), os.path.join(out, "x%s_%d.bin" % (rb, s)), str(w2)], capture_output=True, text=True, check=True).stdout.split("\n")
        h = next(np.array(list(map(float, l.split()[1:]))) for l in t if l.startswith("head")); g = np.array([list(map(float, l.split()[1:])) for l in t if l.startswith("g ")])
        al = g[:, 0] > 0; X, V = g[al, 1:4], g[al, 4:7]; lab = mp.groups(X, 0.05); m = mp.MS / mp.N; free = clump = 0
        for q in (lab == i for i in np.unique(lab)):
            n = q.sum(); x = X[q].mean(0) - h[1:4]; v = V[q].mean(0) - h[4:7]; r = np.linalg.norm(x); M = h[0] + n * m; E = v @ v / 2 - M / r - w2 * r * r / 2
            top = -np.inf if rb is None else -1.5 * M**(2 / 3) * w2**(1 / 3)      # height of the hill between pull and push
            gone = E > 0 if rb is None else ((r > (M / w2)**(1 / 3) and x @ v > 0) or (E > top and x @ v > 0))
            free += n * gone; clump += n * (n >= 12)
        return free / mp.N, clump / mp.N
    cases = [None, 6.0, 3.0]; jobs = [(c, s) for s in mp.SEEDS for c in cases]
    with ThreadPoolExecutor(2) as ex: R = dict(zip(jobs, ex.map(one, jobs)))
    print("\nPART 3  powder: pull on each other, hits among themselves, and a push on every grain alike")
    A = {c: 100 * np.array([R[(c, s)] for s in mp.SEEDS]) for c in cases}
    for c in cases:
        n = "no push" if c is None else f"push equals the head's pull at {c:g}"
        d = A[c][:, 0] - A[None][:, 0]
        print(f"  {n:34s} leaves {A[c][:,0].mean():5.1f} +- {A[c][:,0].std(ddof=1):4.1f}%   in clumps {A[c][:,1].mean():5.1f}%" + ("" if c is None else f"   change {d.mean():+.1f} +- {d.std(ddof=1)/math.sqrt(len(d)):.1f} points"))


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else tempfile.mkdtemp(); os.makedirs(out, exist_ok=True)
    part1(); part1b(); part2(); sys.stdout.flush()
    if "--short" not in sys.argv: part3(out)
