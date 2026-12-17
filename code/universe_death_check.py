"""Things made along the fall, an even expansion, and how the universe dies: numbers for the author's picture.

1. Can the unevenness of a falling track hide because we see only a small patch? And how much swelling wipes it out?
   Shear relative to the expansion rate falls as a^-3 during inflation (a^-2 taken as the slow case; no-hair: Wald 1983).
2. Were atoms made along the way? Share of ordinary matter at three times: first minutes (deuterium, Cooke et al. 2018:
   100 wb = 2.17 or 2.24 depending on the nuclear rate used, quoted from memory; within 2 sigma of Planck), 380,000 years (Planck 2018: 2.237 +- 0.015), now (radio bursts, Yang et al. 2022: Ob = 0.0490 +0.0036 -0.0033).
3. Black holes: Hawking temperature, time to evaporate, and when the sky gets colder than the hole, so that it starts to shrink.
4. Energy left in a space that keeps growing as ours does now: how fast it thins (dark energy taken as constant).
"""
import numpy as np

G, C, HBAR, KB, MSUN, YR = 6.6743e-11, 2.99792458e8, 1.054571817e-34, 1.380649e-23, 1.98847e30, 3.15576e7
H0, OM = 67.4e3 / 3.0857e22, 0.315
TH = 1 / (H0 * np.sqrt(1 - OM)) / YR                          # time to grow e-fold once dark energy rules

print("1. stretch along / sideways of the track at distance r from the mass, per unit v/r:")
for r in (1.0, 1e3, 1e6):
    f = lambda x: -np.sqrt(2 / x)
    d = r * 1e-6
    along = (f(r + d) - f(r - d)) / (2 * d); side = f(r) / r; unit = np.sqrt(2 / r) / r
    print(f"   r = {r:.0e}: {along/unit:+.2f} / {side/unit:+.2f}")
need = np.sqrt(3) / 1e-6
print(f"   swelling needed to bring {need:.2e} down to 1: {np.log(need)/3:.1f} e-folds (a^-3), {np.log(need)/2:.1f} (a^-2)")

h2 = 0.674 ** 2
print(f"2. ordinary matter, 100 wb: first minutes 2.17 to 2.24; 380,000 years 2.237 +- 0.015; "
      f"now {4.90*h2:.2f} +{0.36*h2:.2f} -{0.33*h2:.2f}")
print(f"   now / then = {4.90*h2/2.237:.2f} +- {0.35/4.90:.2f}; if matter were made to keep the density steady: x {1090.**3:.1e}")

print("3. black holes")
for name, m in (("10 Suns", 10), ("Sgr A*, 4.3 million", 4.3e6), ("100 billion Suns", 1e11)):
    M = m * MSUN
    T = HBAR * C ** 3 / (8 * np.pi * G * M * KB); t = 5120 * np.pi * G ** 2 * M ** 3 / (HBAR * C ** 4) / YR
    print(f"   {name}: {T:.1e} K, gone in {t:.1e} years; sky colder than it in ~{np.log(2.725/T)*TH/1e9:.0f} billion years")

print(f"4. every {TH/1e9:.1f} billion years lengths grow x{np.e:.2f}; light thins to a tenth every {TH*np.log(10)/4/1e9:.0f} billion years, "
      f"matter every {TH*np.log(10)/3/1e9:.0f}")
