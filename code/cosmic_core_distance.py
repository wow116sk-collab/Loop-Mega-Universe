"""How near could one giant collapse centre ("core") be, if it lies outside what we can see?

A mass outside the visible region still stretches the first light (CMB) into a
two-sided pattern, the Grishchuk-Zel'dovich effect (1978). A quiet CMB therefore
gives a MINIMUM distance, never an exact one.

Published inputs
  Erickcek, Carroll & Kamionkowski 2008, eq. 34: (k x)^2 Psi <= 5.8 Q, Q = 1.8e-5 (3 sigma)
  Castro, Douspis & Ferreira 2003: lumps of order-one depth everywhere -> patch >= 3927 horizons
  DESI DR2 + CMB 2025: Omega_k = 0.0023 +- 0.0011
  Flat background: H0 = 67.4, Omega_m = 0.315, radiation 9.2e-5
Derived here
  A single mass at distance D gives a two-sided term Phi0 (x/D)^2 P2, while the wave of eq. 34
  gives (1/3) Psi (k x)^2 P2. Hence D/x >= sqrt(Phi0 / (5.8 Q / 3)).
  Phi0 = G M / (c^2 D) is the depth of the core's funnel where we stand (1 = black-hole-like).
Weak-field formula: read the Phi0 = 0.1 and 1 rows as orders of magnitude.
"""
import math

H0, OM, OR = 67.4, 0.315, 9.2e-5
OL = 1 - OM - OR
CH = 299792.458 / H0 * 3.26156e-3          # c/H0 in billion light-years
Q = 1.8e-5
G, C2, MSUN, GLY = 6.6743e-11, 8.98755e16, 1.98847e30, 9.4607e24


def comoving(a1):                           # Gly, from scale factor a1 to today
    n, s = 200000, 0.0
    u0, u1 = math.sqrt(a1), 1.0             # a = u^2 keeps the integrand smooth at a -> 0
    for i in range(n):
        u = u0 + (i + 0.5) * (u1 - u0) / n
        a = u * u
        s += 2 * u / math.sqrt(OR + OM * a + OL * a ** 4)
    return CH * s * (u1 - u0) / n


x = comoving(1 / 1090.0)
hor = comoving(0.0)
rho_m = OM * 3 * (H0 * 1000 / 3.0857e22) ** 2 / (8 * math.pi * G)
m_vis = 4 / 3 * math.pi * (hor * GLY) ** 3 * rho_m
lim = 5.8 * Q / 3

print(f"first light {x:.1f} Gly away, edge of the observable universe {hor:.1f} Gly, c/H0 {CH:.1f} Gly")
print(f"visible matter (incl. dark) {m_vis/MSUN:.2e} Msun")
print("\n1) One core in ordinary space: nearest allowed distance")
print("   depth where we stand   x first light      Gly        mass at that distance / visible matter")
for p in (1, 0.1, 0.01, 1e-3, 1e-4, lim, 1e-5):
    r = math.sqrt(p / lim)
    m = p * C2 * r * x * GLY / G
    print(f"   {p:10.2e} {r:18.1f} {r*x:12.0f} {m/m_vis:16.1f}")
print(f"\n2) Order-one lumps everywhere: >= 3927 horizons = {3927*hor:,.0f} Gly")
print(f"\n3) Extra stretching beyond the visible patch: ln({math.sqrt(1/lim):.0f}) = {math.log(math.sqrt(1/lim)):.1f}"
      f" to ln(3927) = {math.log(3927):.1f} e-folds")
print("\n4) Core in the 4th dimension (balloon picture): radius = c/H0 / sqrt(-Omega_k)")
for name, ok in (("DESI+CMB, 3 sigma low end", 0.0023 - 3 * 0.0011), ("ACT+Planck CMB only, 95%", -0.019)):
    print(f"   {name:28s} Omega_k > {ok:.4f}  radius >= {CH/math.sqrt(-ok):.0f} Gly = {CH/math.sqrt(-ok)/hor:.1f} horizons")
