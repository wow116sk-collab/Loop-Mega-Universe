"""Gas and lighter: a black hole leaks its energy for ages (gas) and ends in a hot burst (lighter). Does the picture work?

1. How much leaves slowly and how much in the last second, for a survivor of 1e11 Suns (Hawking; photon-only lifetime formula).
2. Where is the hole's own gas when the lighter fires? It left at light speed.
3. Is the spark strong enough? It must hold the energy of one inflating patch and be as hot as inflation
   (V^(1/4) = 8.3e15 GeV, the value used in LOG item 17). A hole's temperature goes as 1/mass, so heat and energy trade off.
4. How big a cloud of gas must be to close on itself, for a given thickness: R = c / sqrt(8 pi G rho / 3).
5. Waiting time against thinning, if the gas waits in a space that grows as ours does now.
6. Number of tries for a given chance per try.
"""
import numpy as np

G, C, HBAR, KB = 6.6743e-11, 2.99792458e8, 1.054571817e-34, 1.380649e-23
MSUN, YR, GEV = 1.98847e30, 3.15576e7, 1.602176634e-10
life = lambda m: 5120 * np.pi * G ** 2 * m ** 3 / (HBAR * C ** 4)                  # s, m in kg
left = lambda t: (t * HBAR * C ** 4 / (5120 * np.pi * G ** 2)) ** (1 / 3)          # kg still there t seconds before the end
temp = lambda m: HBAR * C ** 3 / (8 * np.pi * G * m * KB)                          # K

M = 1e11 * MSUN; T = life(M) / YR
m1 = left(1.0)
print(f"1. life {T:.1e} years; at the start {temp(M):.1e} K; in the last second {m1:.1e} kg is left at {temp(m1):.1e} K")
print(f"   share of the energy that goes in the last second: {m1/M:.0e}; energy {m1*C**2:.1e} J")
print(f"2. the first half of the energy left in the first {100*(1-0.125):.1f} % of the life, so it is more than {0.125*T:.0e} light-years away")
print(f"   own gas within 1 light-year when the lighter fires: {left(YR):.1e} kg = {left(YR)/1e3:.0f} tonnes")

V4 = 8.3e15
rho = (V4 * GEV) ** 4 / (HBAR * C) ** 3 / C ** 2
need = C ** 3 / (2 * G * np.sqrt(8 * np.pi * G * rho / 3))
gev = lambda m: temp(m) * KB / GEV
print(f"3. energy needed {need*1e3:.1f} g, heat needed {V4:.1e} GeV")
print(f"   with {need*1e3:.1f} g left the hole is at {gev(need):.1e} GeV: too cool by {V4/gev(need):.0f}")
hot = HBAR * C ** 3 / (8 * np.pi * G * V4 * GEV)
print(f"   when it reaches that heat only {hot*1e6:.1f} mg are left: too little by {need/hot:.0f}")

print("4. cloud that closes on itself")
for r in (1e-30, 1e-27, 1e-20):
    R = C / np.sqrt(8 * np.pi * G * r / 3)
    print(f"   {r:.0e} kg/m3: radius {R/(C*YR):.1e} light-years, {C**2*R/(2*G)/MSUN:.1e} Suns")

TH = 1 / (67.4e3 / 3.0857e22 * np.sqrt(0.685)) / YR
print(f"5. in a space growing as ours, light thins by 10^({4*T/TH/np.log(10):.0e}) during one such life")
print("6. tries needed at one chance in a million each: %.0f for 50 %%, %.1e for 99 %%" % (np.log(2) / 1e-6, np.log(100) / 1e-6))
