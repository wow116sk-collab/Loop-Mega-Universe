#!/usr/bin/env python3
"""Author, 2026-12-24 22:05 (first 2026-06-24 and 2026-12-17): in U0 a pile is pressed with no shell until it passes the ceiling of the sums,
and flips all at once; if not, we should by now have met the edge of our own black hole.
Does the hole that U0 sees stop the flip inside? Can it flip all at once? Would we see an edge?
Flip: loop quantum cosmology, H^2=(8 pi G/3) rho (1-rho/rho_c), rho_c=0.41 Planck (Ashtekar, Pawlowski & Singh 2006). A model, not measured."""
import numpy as np
G=6.67430e-11;c=2.99792458e8;hbar=1.054571817e-34;Ms=1.98847e30;yr=3.15576e7;ly=c*yr
rP=c**5/(hbar*G**2);tP=np.sqrt(hbar*G/c**5);mP=np.sqrt(hbar*c/G);rc=0.41*rP
M=4.82e23*Ms;rs=2*G*M/c**2
rh=3*M/(4*np.pi*rs**3)
print(f"1. our food, 4.8e23 Msun: U0 sees a hole close at {rs/ly:.2e} ly, density {rh:.1e} kg/m3; ceiling {rc:.1e}, {rc/rh:.0e} times denser")
print(f"   inside, nothing marks that moment; an even ball goes on to the ceiling {4*G*M/(3*c**3)/yr:.1e} yr later (dust, own time)")
for n,x in (("dust, flip at 1/4 of the ceiling",.25),("light, flip at 1/3",1/3.),("at the ceiling",1.)):
    R=(3*M/(4*np.pi*x*rc))**(1/3);print(f"   {n}: the whole of it is {R:.1e} m across the radius")
tf=1/np.sqrt(6*np.pi*G*rc);R=(3*M/(4*np.pi*rc))**(1/3)
print(f"2. the flip itself takes ~{tf:.0e} s; light goes {c*tf:.0e} m in that time, so {(R/(c*tf))**3:.0e} parts cannot tell each other: they flip together only if they were even before")
print("3. how unevenness grows on the way in, wider than the horizon: as a^-(3/2)(1-w)")
r0=5.6e-29;g=4e-39
def grow(w,a,b): return (b/a)**(.5*(1-w)/(1+w))
for n,k in (("cold matter all the way",grow(0,r0,rc)),("light all the way",grow(1/3.,r0,rc)),("cold to 1e18 kg/m3, then light",grow(0,r0,1e18)*grow(1/3.,1e18,rc)),("one field rolling fast, w=1",grow(1,r0,rc))):
    print(f"   {n}: x{k:.0e}; has to start below {1/k:.0e}; the grain of the one-state body, {g:.0e}, becomes {g*k:.0e}")
print("4. coming out again in U0")
m=M/mP
print(f"   opening time as M^2 (8 pi/3 in Planck units): {8*np.pi/3*m**2*tP/yr:.1e} yr; by Hawking light alone, M^3: {5120*np.pi*m**3*tP/yr:.1e} yr; a 1e11 Msun hole's Hawking life: {5120*np.pi*(1e11*Ms/mP)**3*tP/yr:.1e} yr; its M^2 time: {8*np.pi/3*(1e11*Ms/mP)**2*tP/yr:.1e} yr; a 10 Msun hole: {8*np.pi/3*(10*Ms/mP)**2*tP/yr:.1e} yr")
print("5. would we see an edge?")
print(f"   we see out to {4.65e10:.2e} ly; the horizon of what we see lies at {rs/ly:.2e} ly, {rs/ly/4.65e10:.1f} times farther")
