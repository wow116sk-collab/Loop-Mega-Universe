#!/usr/bin/env python3
"""Author, 2026-12-24 21:25: put the food into something like a black hole but with no edge (no horizon).
What such a body can hold, how hot it gets, how even it has to be, and which field would make one of our size."""
import numpy as np
G=6.67430e-11;c=2.99792458e8;hbar=1.054571817e-34;kB=1.380649e-23;eV=1.602176634e-19;Ms=1.98847e30;yr=3.15576e7;ly=c*yr;aR=7.565733e-16
Mu=4.82e23
print("1. how small a body of ordinary pressure may be and still have no edge: R > (9/8) 2GM/c^2 (Buchdahl 1959)")
for m in (Mu,1e11):
    R=9/8*2*G*m*Ms/c**2;rho=m*Ms/(4/3*np.pi*R**3)
    print(f"   {m:.2e} Msun: R > {R/ly:.2e} ly, mean density < {rho:.1e} kg/m3; if all of it were light, {(rho*c*c/aR)**.25:.1e} K")
print("   today's mean density of the universe is 8.5e-27 kg/m3")
R0=9/8*2*G*Mu*Ms/c**2;rho0=Mu*Ms/(4/3*np.pi*R0**3)
rhoh=4.5e8
print("2. from there to 1e10 K (4.5e8 kg/m3) it has to be squeezed; unevenness grows on the way (standard growing mode of a shrinking even space)")
for nm,p,q in (("cold matter",3,1.5),("light",4,1.0)):
    x=(rhoh/rho0)**(1/p);g=x**q;print(f"   {nm}: {x:.1e} times smaller, unevenness x{g:.1e}; must start below {1e-5/g:.0e} to end at 1e-5")
N=Mu*Ms/1.6726e-27/1e4
print(f"   grain of the stuff itself, 1/sqrt(N) for one ten-thousandth of the ball counted as hydrogen: {1/np.sqrt(N):.0e}")
print("3. ball of one cold field, no self-force (Kaup 1968; Ruffini & Bonazzola 1969): heaviest M = 0.633 hbar c/(G m)")
Mmax=lambda mev:0.633*hbar*c/(G*(mev*eV/c**2))/Ms
print(f"   for {Mu:.2e} Msun the particle must weigh {Mmax(1.)/Mu:.1e} eV")
H0=67.4e3/3.0856775814913673e22
mA=0.803*hbar*H0/eV;print(f"   field A of the file, 0.803 H0 = {mA:.2e} eV: heaviest ball {Mmax(mA):.1e} Msun = {Mmax(mA)/Mu:.2f} of what we see")
print(f"   for 1e11 Msun: {Mmax(1.)/1e11:.1e} eV")
