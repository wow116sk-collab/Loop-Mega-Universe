#!/usr/bin/env python3
"""How photons meet, and how far that can even out the first light (question of 2026-12-24 21:21)."""
import numpy as np
from scipy.integrate import quad
c=2.99792458e8;hbar=1.054571817e-34;kB=1.380649e-23;eV=1.602176634e-19;yr=3.15576e7;ly=c*yr;Mpc=3.0856775814913673e22;G=6.6743e-11
al=1/137.035999;re=2.8179403e-15;sT=6.6524587e-29;me=510998.95
sig=lambda w:973/(10125*np.pi)*al**2*re**2*(w/me)**6     # light on light, both of energy w (eV), low-energy law
nph=lambda T:2*1.2020569/np.pi**2*(kB*T/(hbar*c))**3
print("1. light on light")
for nm,w in (("green light",2.3),("first light when set free, 3000 K",2.70*kB*2971/eV)):
    print(f"   {nm} {w:.2f} eV: cross-section {sig(w):.1e} m2, {sig(w)/sT:.0e} of light on a free electron")
T=2971.;w=2.70*kB*T/eV
l=1/(nph(T)*sig(w));print(f"   at 3000 K, {nph(T):.1e} photons/m3: one goes {l/ly:.1e} ly before it hits another")
print(f"   pairs of electron and positron need 511 keV each: kT=511 keV at {me*eV/kB:.1e} K")
print("2. light on free electrons just before it was set free (z=1090)")
z=1090;ob=0.02237;nb=ob*1.87834e-26/1.67262e-27*(1+z)**3;ne=nb*0.88
le=1/(ne*sT);print(f"   free electrons {ne:.1e}/m3: one goes {le/ly:.0f} ly between hits")
om,orr=0.1430,4.18e-5;H=lambda a:100e3/Mpc*np.sqrt(om*a**-3+orr*a**-4)
age=quad(lambda a:1/(a*H(a)),0,1/(1+z))[0]/yr
hor=quad(lambda a:c/(a*a*H(a)),0,1/(1+z))[0]/(1+z)/ly
h=0.6736;D=quad(lambda a:c/(a*a*100e3/Mpc*np.sqrt(om*a**-3+orr*a**-4+h*h-om-orr)),1/(1+z),1)[0]/(1+z)/ly
dif=np.sqrt(quad(lambda a:(1/(nb*0.88*(a*(1+z))**-3*sT))*c/(a*H(a))*((1/(1+z))/a)**2,1e-7,1/(1+z))[0]/3)/ly
print(f"   age {age:.2e} yr; light since the hot start could cross {hor:.2e} ly; wandering from hit to hit about {dif:.1e} ly")
print(f"   the shell that we see is {2*D:.2e} ly across; one side to the other = {2*D/hor:.0f} times that reach")
th=hor/D;print(f"   that reach is {np.degrees(th):.2f} deg on our sky; patches that never met: about {4/th**2:.0f}")
print("3. the same time counted from a fall before the birth: ball of 4.8e23 Msun")
M=4.82e23*1.98847e30;print(f"   horizon {2*G*M/c**2/ly:.1e} ly; fall of dust from there to the centre 4GM/3c3 = {4*G*M/(3*c**3)/yr:.1e} yr")
print("4. the burst itself (author, 21:26): pairs of electron and positron, and light that flies out")
def npair(T):   # electrons plus positrons per m3
    x=me*eV/(kB*T);f=quad(lambda q:q*q/(np.exp(np.sqrt(q*q+x*x))+1),0,60)[0]
    return 4/(2*np.pi**2)*(kB*T/(hbar*c))**3*f
def KN(k):      # Klein-Nishina over Thomson, photon energy k in electron masses
    return 0.75*((1+k)/k**3*(2*k*(1+k)/(1+2*k)-np.log(1+2*k))+np.log(1+2*k)/(2*k)-(1+3*k)/(1+2*k)**2)
rate=lambda T:np.sqrt(8*np.pi*G/3*aR(T)/c**2)
def aR(T): return 10.75/2*7.565733e-16*T**4
for T in (1e10,3e9):
    n=npair(T);k=2.7*kB*T/(me*eV);k*=max(1.,3.15*kB*T/(me*eV));l=1/(n*sT*KN(k))
    print(f"   {T:.0e} K: {n:.1e} electrons and positrons per m3; light goes ~{l:.0e} m between hits, ~{c/l/rate(T):.0e} hits while space grows by a factor of e")
eta=ob*1.87834e-26/1.67262e-27/nph(2.7255)
print(f"   left over after the pairs are gone: {eta:.2e} of matter per photon, one in {1/eta:.1e}")
print("5. does the heat come when the elements form? (author, 21:26)")
Y=0.245;gain=Y/4*28.296     # MeV per nucleon from binding a quarter of the mass into helium-4
T9=0.8e9;ephot=2.70*kB*T9/eV/1e6/eta
print(f"   fusion gives {gain:.2f} MeV per nucleon; at 8e8 K the light already holds {ephot:.1e} MeV per nucleon: share {gain/ephot:.0e}")
print(f"   pairs that vanish warm the light by (11/4)^(1/3) = {(11/4)**(1/3):.3f} against the neutrinos")
print(f"   at 1e10 K the light holds {2.70*kB*1e10/eV/1e6/eta/938.9:.0e} times the rest energy of the matter in it")
print("6. disorder (entropy) of the food against that of our start")
Ms=1.98847e30;SBH=4*np.pi*G*(1e11*Ms)**2/(hbar*c);N=4.82e23/1e11;Sf=4/3*SBH*N
V=4/3*np.pi*(D*(1+z)*ly)**3;Sn=3.6016*nph(2.7255)*V*(1+7/8*6/2*4/11)
print(f"   light of {N:.1e} holes of 1e11 Msun: {Sf:.1e} k; heat of the part that we see, light and neutrinos: {Sn:.1e} k; ratio {Sf/Sn:.0e}")
