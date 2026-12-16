"""How much faster would our clock run if we climbed out of each funnel and stopped there?

Rate gain = depth of the funnel (phi/c^2) + the motion we would give up (v^2 / 2c^2). Weak-field, layer by layer.
Inputs: Earth surface potential 6.96e-10; Sun at 1 AU with 29.78 km/s; Milky Way escape speed to its mouth 550 km/s
(model, LOG item 19g; measured 528) with the Sun moving at 233 km/s; rich-cluster centre 1.21e-4 (galaxy_group_funnel.py).
"""
import math

GM, C, AU, YR = 1.32712e20, 299792458.0, 1.495979e11, 3.15576e7


def v2(v_kms):
    return (v_kms * 1e3 / C) ** 2 / 2


earth = 6.96e-10
sun = GM / (AU * C * C) + v2(29.78)
gal, gal_lo = v2(550) + v2(233), v2(528) + v2(233)
rows = (("out of Earth's funnel", earth), ("out of the Sun's funnel", sun), ("out of the Milky Way's", gal),
        ("   same, measured escape speed", gal_lo), ("from a rich cluster's centre", 1.21e-4))
for name, g in rows:
    print(f"{name:32s} {g:.3e}   {g*YR:10.3f} s a year   {g*YR*80/60:9.2f} min in 80 years")
tot = earth + sun
print(f"Earth + Sun together {tot*YR:.2f} s a year, {tot*YR*80:.0f} s in an 80-year life")
print(f"leaving faster than {C*math.sqrt(2*tot)/1e3:.0f} km/s turns it round: the traveller's clock then runs slower than ours")
for k in (10, 2, 1.1, 1.01):
    print(f"hovering at {k} x a black hole's radius: {math.sqrt(1 - 1/k):.3f} of far-away time")
