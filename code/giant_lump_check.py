"""A giant lump falls, dents spacetime and leaves debris along its track: can the debris be our galaxies?

1. Debris falling along one track toward a mass: the pieces do move apart along the track, but close in sideways.
   Cold fall from far away: v = sqrt(2GM/r). Checked by following five test pieces.
2. The measured limit on uneven expansion: shear / H < 1e-6 for the loosest mode (Saadeh et al. 2016).
3. How heavy the lump would have to be to leave everything we can see (Planck 2018: H0 = 67.4, Om = 0.315, Ob = 0.049).
4. How little is needed if the start is inflation: one Hubble patch at V^(1/4) = 8.3e15 GeV (value used in LOG item 17).
5. Universe with gravity only and no dark energy, read at the real age and at the real size.
"""
import numpy as np
from scipy.integrate import quad, solve_ivp

G, C, MSUN, LY, GYR = 6.6743e-11, 2.99792458e8, 1.98847e30, 9.4607e15, 3.15576e16
H0, OM, OB, OR = 67.4e3 / 3.0857e22, 0.315, 0.049, 9.2e-5
OL = 1 - OM - OR

# 1. units GM = 1; middle piece at r = 1, neighbours ahead, behind and to two sides
d = 1e-4
start = np.array([[1, 0, 0], [1 + d, 0, 0], [1 - d, 0, 0], [1, d, 0], [1, 0, d]], float)
def fall(p):
    r = np.linalg.norm(p, axis=1)[:, None]
    return -np.sqrt(2 / r) * p / r
def move(t, y):
    p, v = y[:15].reshape(5, 3), y[15:].reshape(5, 3)
    return np.concatenate([v.ravel(), (-p / np.linalg.norm(p, axis=1)[:, None] ** 3).ravel()])
y0 = np.concatenate([start.ravel(), fall(start).ravel()])
dt = 1e-3
y1 = solve_ivp(move, (0, dt), y0, rtol=1e-12, atol=1e-14).y[:, -1][:15].reshape(5, 3)
gap = lambda p: np.array([p[1, 0] - p[2, 0], p[3, 1] - p[0, 1], p[4, 2] - p[0, 2]])
rate = (gap(y1) / gap(start) - 1) / dt / np.sqrt(2)                    # in units of v / r
print("1. growth of the gaps, in units of v/r: along the track %+.2f, sideways %+.2f and %+.2f" % tuple(rate))
mean = rate.mean(); shear = np.sqrt(0.5 * ((rate - mean) ** 2).sum())
print(f"   average {mean:+.2f} (the debris cloud shrinks); unevenness shear/average = {shear/abs(mean):.2f}")
print(f"2. measured unevenness of the real expansion < 1e-6, so the track is {shear/abs(mean)/1e-6:.1e} times too uneven")

E = lambda z: np.sqrt(OM * (1 + z) ** 3 + OR * (1 + z) ** 4 + OL)
R = C / H0 * quad(lambda z: 1 / E(z), 0, np.inf, limit=400)[0]
rho = 3 * H0 ** 2 / (8 * np.pi * G); V = 4 / 3 * np.pi * R ** 3
print(f"3. radius we can see {R/LY/1e9:.1f} billion ly; all matter {OM*rho*V/MSUN:.1e} Suns, ordinary matter {OB*rho*V/MSUN:.1e} Suns")
M = OM * rho * V
print(f"   against a 4e10-Sun black hole: {M/MSUN/4e10:.1e} times; as one black hole its edge would be {2*G*M/C**2/LY/1e9:.0f} billion ly from its centre")

GEV4 = 1.602176634e-10 ** 4 / (1.054571817e-34 * C) ** 3 / C ** 2       # GeV^4 -> kg/m^3
rinf = 8.3e15 ** 4 * GEV4; Hinf = np.sqrt(8 * np.pi * G * rinf / 3)
m = 4 / 3 * np.pi * (C / Hinf) ** 3 * rinf
print(f"4. density {rinf:.1e} kg/m3; one patch of radius {C/Hinf:.1e} m weighs {m*1e3:.1f} g; "
      f"matter we see / that = {M/m:.0e}")

age = lambda a, ol: quad(lambda x: 1 / (x * np.sqrt(OM/x**3 + OR/x**4 + ol)), 1e-9, a, limit=400)[0] / H0 / GYR
t0 = age(1, OL)
lo, hi = 0.1, 2.0
for _ in range(80):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if age(mid, 0) < t0 else (lo, mid)
print(f"5. gravity only: at the real age ({t0:.1f} billion years) growth rate = {100*np.sqrt(OM/lo**3+OR/lo**4):.0f} % of the real one, "
      f"size {lo:.2f} of ours; at our size = {100*np.sqrt(OM+OR):.0f} %, after {age(1,0):.1f} billion years")
