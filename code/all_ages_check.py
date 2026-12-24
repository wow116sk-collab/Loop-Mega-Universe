#!/usr/bin/env python3
"""Author, 2026-12-24 21:41: U0 is endless; pick any place at random and there are U1s being born, some that U0 sees as black holes
(inside they grow as usual), some about to die, some dying right now. No front, no common age.
What a random pick would show, which ones look like holes, and whether such a U0 can go on for ever."""
import numpy as np
G=6.67430e-11;c=2.99792458e8;hbar=1.054571817e-34;kB=1.380649e-23;Ms=1.98847e30;yr=3.15576e7;ly=c*yr;aR=7.565733e-16
life=lambda m:5120*np.pi*G**2*(m*Ms)**3/(hbar*c**4)/yr      # evaporation, Hawking 1974 / Page 1976 (the simple form used all evening)
S=lambda m:4*np.pi*G*(m*Ms)**2/(hbar*c)                      # Bekenstein-Hawking, in k
M=4.82e23; rho=1e-207; R0=6.5e70                              # our U1 at least; average the file allows; ball that holds the food of one
tau=life(1e11); gather=np.sqrt(3*np.pi/(32*G*rho))/yr
out=4*G*M*Ms/(3*c**3)/yr; rs=2*G*M*Ms/c**2/ly
print(f"1. one U1 our size: gathering {gather:.1e} yr, living {tau:.1e} yr (last hole 1e11 Msun)")
tot=gather+tau
st=[("food still gathering",gather),("lives, seen from U0 as a hole",out),("stars shine (1e14 yr, Adams & Laughlin 1997)",1e14),("only cold holes left",tau-1e14),("as young as ours, 1.38e10 yr",1.38e10),("last second",1/yr)]
for n,t in st:
    N=tot/t; print(f"   {n}: {t:.1e} yr = {t/tot:.1e} of a random pick; one in {N:.1e} places, a ball of {R0*N**(1/3):.1e} ly")
print(f"2. ours seen from U0 now: horizon {rs:.2e} ly, radius {4.65e10:.2e} ly, {rs/4.65e10:.1f} times inside; comes out after {out:.1e} yr if nothing pushes; larger if our U1 is larger than what we see")
print("3. a U1 that stays shut (the inside grows behind the hole)")
shut=life(M); print(f"   from U0 it is one hole of {M:.1e} Msun: lasts {shut:.1e} yr, {shut/tau:.0e} times an open one; so if only one birth in {shut/tau:.0e} stays shut, half of the U1s met at random are shut holes")
s1=4/3*S(M); s2=4/3*S(1e11)*M/1e11
print(f"   disorder it leaves in U0 when it evaporates: {s1:.1e} k, against {s2:.1e} k for an open one: {s1/s2:.0e} times more")
print("4. how long the same everywhere can last in a still U0")
V=4/3*np.pi*(R0*ly)**3;T=(rho*c**2/aR)**.25;Smax=4/3*aR*T**3/kB*V
n=Smax/s2; print(f"   what flows out to the neighbours flows in from them, so each place keeps its own share: full after {n:.0e} rounds, {n*tot:.0e} yr with the gathering, {n*tau:.0e} yr without; shut ones: {Smax/s1:.0e} rounds")
print("5. places that ripen late: gathering time goes as 1/sqrt(density)")
for k in (2,10,50): print(f"   10^-{k} of the average: first gathers after {gather*10**(k/2):.0e} yr")
x=(n*tot/gather)**2; print(f"   still at its first round when the early places are full: thinner by {x:.0e} times")
print("6. how large an even filling can be before it closes on itself")
RH=np.sqrt(3*c**2/(8*np.pi*G*rho))/ly; Ns=(RH/R0)**3
print(f"   at 1e-207 kg/m3: radius {RH:.1e} ly, {Ns:.1e} places; U1s in it as young as ours: {Ns*1.38e10/tot:.2f}; U1s alive: {Ns*tau/tot:.1e}; beyond it the average must fall at least as 1/r^2")
print("7. author, 21:42: disorder keeps being added, so U0's time goes on without end. Is there a ceiling?")
print(f"   evenly spread light is a ceiling only while piles stay apart: {Smax:.1e} k per place, against {S(M):.1e} k if the food of that place sits in one hole")
k=(Smax/S(M))**(1/3); print(f"   light grows as volume, a hole as mass squared: beyond {R0*k:.1e} ly ({M*k**3:.0e} Msun) one hole holds more than the light, and the larger the pile the more per kg: no ceiling in an endless U0")
for f in (10,100):
    print(f"   piles {f} times heavier each round: disorder per kg x{f}, a round lasts x{f**3:.0e}, so the tick per kg and year falls to 1/{f**2:.0e}")
