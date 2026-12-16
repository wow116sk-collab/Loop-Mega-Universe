"""Voyager 1: does its clock jump against ours, and is it near the rim of the Sun's funnel?

Weak-field clock rate: d(tau)/dt = 1 - GM/(r c^2) - v^2/(2 c^2).
Inputs: distance and speed of Voyager 1 (JPL: launched 5 Sep 1977, ~3.6 AU/yr, 16.9 km/s, 172.5 AU from the
Sun in Nov-Dec 2026, when it passed one light-day, 173.1 AU, from Earth); Earth 29.78 km/s at 1 AU, surface potential 6.96e-10. Funnel mouth 100,000-283,000 AU
(LOG item 19). Path simplified: constant outward speed after launch, so totals are good to ~10-20%.
"""
import math

GM, C, AU, YR = 1.32712e20, 299792458.0, 1.495979e11, 3.15576e7
R_V, V_V, YEARS = 172.5, 16.9e3, 49.28


def slow(r_au, v):                       # fraction by which a clock runs slow
    return GM / (r_au * AU * C * C) + v * v / (2 * C * C)


earth = slow(1.0, 29.78e3) + 6.96e-10
voy = slow(R_V, V_V)
net = earth - voy
print(f"Earth clock slow by {earth:.3e}, Voyager 1 by {voy:.3e}")
print(f"Voyager 1 gains {net*YR:.2f} s a year = {net*86400*1000:.2f} thousandths of a second a day")

tot, n = 0.0, 100000
for i in range(n):                       # cruise from 1 AU to R_V, speed from energy conservation
    r = 1 + (R_V - 1) * (i + 0.5) / n
    v = math.sqrt(V_V**2 + 2 * GM / AU * (1 / r - 1 / R_V))
    tot += (earth - slow(r, v)) * (YEARS * YR / n)
print(f"added up since launch: about {tot:.0f} s, growing smoothly")

print(f"one-way light time at 173.1 AU from Earth: {173.1*AU/C/3600:.1f} h")
print(f"share of the way to the funnel mouth: {R_V/283000*100:.2f}% to {R_V/100000*100:.2f}%")
b = 1.0                                  # ray passing 1 AU from the Sun, the most common geometry
print(f"bending of the radio beam by the Sun at {b:.0f} AU: {4*GM/(C*C*b*AU)*206265*1000:.1f} milliarcsec")
print(f"extra delay from the Sun's well (Shapiro), ray at 1 AU: {2*GM/C**3*math.log(4*R_V*1/b**2)*1e6:.0f} microseconds")

AUY = V_V * YR / AU                      # AU per year; taken as constant from here on
LD, PC = 173.145, 206264.8               # one light-day and one parsec in AU
print(f"\nahead, at {AUY:.2f} AU a year:")
for name, d in (("2 light-days", 2 * LD), ("Sun's light focus, 550 AU", 550), ("funnel mouth, near value", 1e5),
                ("funnel mouth, far value", 2.83e5), ("1 parsec", PC), ("2 parsecs", 2 * PC)):
    print(f"   {name:26s} {d:9.0f} AU   in {(d - R_V)/AUY:9,.0f} years")
for r in (R_V, 2 * LD, 2 * PC):
    print(f"   clock gain at {r:9.1f} AU: {(earth - slow(r, V_V))*YR:.4f} s a year")
print(f"   total gain when 2 light-days out: about {tot + (2*LD - R_V)/AUY*net*YR:.0f} s")
