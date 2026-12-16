"""Funnel shape one layer up: Milky Way + Andromeda, and a rich galaxy cluster.

Inputs are published values; nothing is fitted here.
  Halo masses M200 : MW 1.0e12, M31 1.3e12 Msun (Sawala et al. 2025)
  M31 distance     : 780 kpc (Karachentsev et al. 2009)
  M31 velocity     : 110 km/s inward; sideways 46.7 +- 24.0 (Wu et al. 2026)
                     or 76 (Sawala et al. 2025, Gaia DR3)
  Group edge       : 0.91-0.96 Mpc (Kashibadze & Karachentsev 2018; Karachentsev 2009)
Assumptions: spherical NFW haloes, concentration 10 (galaxies) and 5 (cluster),
H0 = 70 km/s/Mpc, stars and gas not added, no expansion term.
"""
import math

G = 4.30091e-6          # kpc (km/s)^2 / Msun
C = 299792.458          # km/s
KMS = 1.02271           # kpc per Gyr for 1 km/s
H = 70.0 / 1000.0       # km/s per kpc
RHO_C = 3 * H * H / (8 * math.pi * G)
LY = 3.26156e-3         # million light-years per kpc


def nfw_phi(m200, conc, r):
    r200 = (3 * m200 / (4 * math.pi * 200 * RHO_C)) ** (1 / 3)
    rs = r200 / conc
    k = G * m200 / (math.log(1 + conc) - conc / (1 + conc))
    return -k / rs if r < 1e-6 else -k * math.log(1 + r / rs) / r


MW, M31, D = 1.0e12, 1.3e12, 780.0


def phi(x):             # on the straight line from the Milky Way (0) to Andromeda (D)
    return nfw_phi(MW, 10, abs(x)) + nfw_phi(M31, 10, abs(D - x))


if __name__ == "__main__":
    print("1) Swirl or fall? Milky Way - Andromeda")
    for vt in (46.7, 76.0):
        lap = 2 * math.pi * D / (vt * KMS)
        print(f"   sideways {vt:5.1f} km/s: sideways/inward = {vt/110:.2f}, "
              f"one full turn at today's rate = {lap:.0f} Gyr = {lap/13.8:.1f} ages of the universe")
    sun = 2 * math.pi * 8.12 / (233 * KMS)
    print(f"   Sun round the Galaxy: {sun*1000:.0f} Myr a turn, {4.57/sun:.0f} turns since birth")

    print("2) Shape of the group's funnel (depth as phi/c^2, in parts per million)")
    ridge = max(range(50, 731), key=phi)
    for name, x in (("Milky Way centre", 0), ("ridge between them", ridge), ("Andromeda centre", D)):
        print(f"   {name:20s} x = {x:5.0f} kpc  depth {-phi(x)/C**2*1e6:.2f}")
    bary = D * M31 / (MW + M31)
    print(f"   centre of mass at {bary:.0f} kpc ({bary*LY:.2f} Mly) from us; nothing sits there")
    print(f"   edge 0.91-0.96 Mpc = {910*LY:.1f}-{960*LY:.1f} Mly; Andromeda is {D*LY:.2f} Mly away")

    print("3) A rich cluster, 1e15 Msun, concentration 5")
    print(f"   depth at the centre {-nfw_phi(1e15, 5, 0)/C**2*1e6:.0f} ppm, "
          f"{nfw_phi(1e15, 5, 0)/nfw_phi(MW, 10, 0):.0f} times the Milky Way's")

    print("4) Curve for the chart: x [Mly], depth [ppm]")
    for x in range(-260, 1041, 52):
        print(f"   {x*LY:6.2f} {phi(x)/C**2*1e6:7.2f}")
