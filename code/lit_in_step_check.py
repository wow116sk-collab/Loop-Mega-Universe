#!/usr/bin/env python3
"""Sawdust in U0, lit all at once, hot and swelling alike in every direction (author; topic 55, and 2026-12-24).
Standard library only. Om = 0.315, light and neutrinos 9.2e-5, H0 = 67.4 km/s/Mpc, first light at 1/1090 of today's size.
A place that lights later by dt stays behind by dt, so at the first light its heat differs by dT/T = H dt.
Evenness of the first light: about 1 part in 100,000 (Planck 2018)."""
import math
OM, OR, H0, YR = 0.315, 9.2e-5, 67.4e3/3.0857e22, 3.156e7
E = lambda a: math.sqrt(OR/a**4+OM/a**3+1-OM)
a1, N = 1/1090, 200000
t = sum(1/(((i+.5)/N*a1)*E((i+.5)/N*a1)) for i in range(N))*a1/N/H0/YR            # age, years
u = lambda a0, a2: sum(2*(math.sqrt(a0)+(i+.5)*(math.sqrt(a2)-math.sqrt(a0))/N)/math.sqrt(OR+OM*(math.sqrt(a0)+(i+.5)*(math.sqrt(a2)-math.sqrt(a0))/N)**2
    +(1-OM)*(math.sqrt(a0)+(i+.5)*(math.sqrt(a2)-math.sqrt(a0))/N)**8) for i in range(N))*(math.sqrt(a2)-math.sqrt(a0))/N/H0/YR
far, near = u(a1, 1.0), u(0.0, a1)                                                 # today's distances, light-years
H = H0*E(a1)*YR
dt = 1e-5/H
print(f"age at the first light {t:.0f} years; space then widened by {H:.1e} of itself a year")
print(f"places may light out of step by at most {dt:.0f} years")
print(f"the patch we see was then {2*far*a1/1e6:.0f} million light-years across; light since the start had covered only {near*a1/1e6:.2f} million, about {math.degrees(near/far):.1f} degrees on our sky")
print(f"a fire running through it at light speed from one side takes at least {2*far*a1:.1e} years, {2*far*a1/dt:.0e} times too long")
