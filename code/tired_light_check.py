"""Does light just get tired, and does the expansion need something pushing it?

1. Supernova clocks. Duration seen = duration emitted x (1+z)^b. Expansion: b = 1. Tired light in a still universe: b = 0.
   Measured: b = 1.003 +- 0.005 (stat) +- 0.010 (sys), 1504 supernovae (White et al. 2024, Dark Energy Survey).
2. Pulled together yet moving apart: the blue hole (Laniakea) and Shapley, speeds from laniakea_shapley_fall.py.
3. No push needed: same matter, dark energy removed, nothing but gravity braking since the start (flat universe,
   H0 = 67.4, Om = 0.315, Planck 2018). Is it still growing when it reaches today's size?
4. When the brake (matter) lost to dark energy: 2 OL a^3 = Om.
"""
import numpy as np
from scipy.integrate import quad

H0, OM, OR = 67.4, 0.315, 9.2e-5
OL = 1 - OM - OR
GYR = 977.792 / H0                                   # 1/H0 in billion years

b, err = 1.003, np.hypot(0.005, 0.010)
print(f"1. b = {b} +- {err:.4f}; tired light (b = 0) is {b/err:.0f} error bars away")
for z in (0.5, 1.0):
    print(f"   a 20-day flash at z = {z}: expansion {20*(1+z):.0f} days, tired light 20 days, measured {20*(1+z)**b:.1f}"
          f" +- {20*(1+z)**b*np.log(1+z)*err:.1f}")

for name, grow, pull in (("CF4", 16808, 238), ("CF4gp", 17661, 224)):
    print(f"2. {name}: growing apart {grow} km/s, pulled together {pull} km/s -> net apart {grow-pull} km/s; "
          f"the pull takes off {100*pull/grow:.1f} %")

H = lambda a, ol: H0 * np.sqrt(OM / a**3 + OR / a**4 + ol)
age = lambda a, ol: quad(lambda x: H0 / (x * H(x, ol)), 1e-9, a, limit=400)[0] * GYR
print(f"3. with dark energy: growth rate today {H(1, OL):.1f}, age {age(1, OL):.1f} billion years")
print(f"   gravity only, nothing pushing: growth rate at today's size {H(1, 0):.1f} "
      f"({100*H(1, 0)/H(1, OL):.0f} % of the real one), reached after {age(1, 0):.1f} billion years, still growing")
a = 1 / 1101
print(f"   growth rate when the CMB was released: {H(a, OL):.3g} with, {H(a, 0):.3g} without dark energy (same start)")

at = (OM / (2 * OL)) ** (1 / 3)
print(f"4. braking turned into speeding up at z = {1/at-1:.2f}, {age(1, OL)-age(at, OL):.1f} billion years ago, "
      f"{age(at, OL):.1f} billion years after the start")
