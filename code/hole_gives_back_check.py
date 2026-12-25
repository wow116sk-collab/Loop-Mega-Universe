#!/usr/bin/env python3
"""If great holes eat the grains psi, does it matter (topic 85)?  Author: a hole that stores it must in the end give it back in the most basic form there is.
Part 1  what comes out, and when psi (5.03 GeV) and Phi (1.6e13 GeV) come out.   Part 2  how much dark matter never lies in a big halo (where the great holes sit), today and later, field A as in topic 84.
Part 3, 4  the books of ten dead and one born, and how little has to be left for one birth.
Sources: Hawking 1974, 1975; Page 1976 (shares and power); Press & Schechter 1974; Sheth & Tormen 1999; Eisenstein & Hu 1998; Planck 2018.  Orders of magnitude.  Needs numpy only."""
import numpy as np,math
G=6.674e-11;c=2.998e8;hb=1.0546e-34;kB=1.3807e-23;Ms=1.989e30;yr=3.156e7;eV=1.602e-19;ly=9.4607e15
T=lambda M:hb*c**3/(8*np.pi*G*M*kB)
print('1. WHAT A HOLE GIVES BACK')
alpha=3.8e-5                                                             # power = alpha hbar c^6/(G M)^2: photons 3.4e-5 + gravitons 0.4e-5 (Page 1976)
for m in (4.3e6,1.44e8,1e11):
    M=m*Ms;t=M**3*G*G/(3*alpha*hb*c**4)/yr;kT=kB*T(M)/eV
    print(f'   {m:.1e} Suns: {T(M):.0e} K, one photon ~{2.8*kT:.0e} eV, wave {2.898e-3/T(M)/ly:.0e} light-years; gone after {t:.0e} yr; lightest known massive neutrino (0.05 eV) shut out by {0.05/kT:.0e} times')
for n,mg in (('psi',5.03),('Phi',1.6e13)):
    M=hb*c**3/(8*np.pi*G)/(mg*1e9*eV)                                    # kT = m c^2
    life=M**3*G*G/(3*4e-3*hb*c**4)
    print(f'   {n} ({mg:.3g} GeV) comes out freely only when the hole is down to {M:.1e} kg, its last {life:.0e} s; share of a 1.44e8-Sun hole given off after that: {M/(1.44e8*Ms):.0e}, of a 4.3e6-Sun hole {M/(4.3e6*Ms):.0e}')
print('   of that last bit about 1 part in 100 is psi (about a hundred kinds of particles share it), if psi feels gravity as all else does')
print('2. DARK MATTER OUTSIDE BIG HALOS')
h=.674;Om=.315;Ob=.0493;ns=.965;s8=.811
def Tk(k):
    om=Om*h*h;ob=Ob*h*h;s=44.5*np.log(9.83/om)/np.sqrt(1+10*ob**.75);al=1-.328*np.log(431*om)*Ob/Om+.38*np.log(22.3*om)*(Ob/Om)**2
    g=Om*h*(al+(1-al)/(1+(.43*k*h*s)**4));q=k*(2.7255/2.7)**2/g;L0=np.log(2*np.e+1.8*q);return L0/(L0+(14.2+731/(1+62.5*q))*q*q)
lk=np.linspace(np.log(1e-5),np.log(1e7),60000);k=np.exp(lk);P=k**ns*Tk(k)**2
W=lambda x:np.where(x<1e-2,1-x*x/10,3*(np.sin(x)-x*np.cos(x))/np.maximum(x,1e-30)**3)
tz=lambda y:float(np.sum((y[1:]+y[:-1])/2*np.diff(lk)));var=lambda R:tz(P*k**3*W(k*R)**2)
A8=s8**2/var(8.);sg=lambda M:math.sqrt(A8*var((3*M*h/(4*np.pi*2.775e11*Om))**(1/3)))
PS=lambda nu:math.erf(nu/math.sqrt(2))                                   # mass share in halos lighter than M
def ST(nu,a=.707,p=.3,A=.3222):
    x=np.linspace(0,1,40001)[1:]**3*nu;f=A*np.sqrt(2*a/np.pi)*(1+(a*x*x)**-p)*np.exp(-a*x*x/2);return float(np.sum((f[1:]+f[:-1])/2*np.diff(x))+f[0]*x[0]/(1-2*p))
D={'today':1.,'+1e11 yr':1.53,'+1e24 yr':3.84,'+1e30 yr':5.79,'+1e37 yr':9.35,'push never ends':1.41}   # clumping against today, from clumps_meet_how_often_check.py
for M in (1e9,1e10,1e11):
    s=sg(M);print(f'   lies in something lighter than {M:.0e} Suns (ripple size {s:.2f}): '+' | '.join(f'{n}: {100*PS(1.686/s/d):.0f} to {100*ST(1.686/s/d):.0f}%' for n,d in D.items()))
s=sg(1e10);print('3. BOOKS OF TEN DEAD, ONE BORN (author): slow remains of ten, counted in zones, if every big halo went into its hole: '+' | '.join(f'{n}: {10*PS(1.686/s/d):.1f} to {10*ST(1.686/s/d):.1f}' for n,d in D.items()))
print('4. HOW MUCH HAS TO BE LEFT FOR ONE BIRTH')
rho=.265*1.878e-26*h*h;V=4/3*np.pi*(46.5e9*ly)**3;Mz=rho*V                    # dark matter in the part of the zone that we see
print(f'   dark matter in the part that we see: {Mz:.0e} kg')
for n,m in (('greatest ball, lam 3e-09',4e23),('greatest ball, lam 0.01',8e26),('biggest opaque middle, 1e12 Suns, lam 0.01',1e33)): print(f'   {n}: {m:.0e} kg = 1 part in {Mz/m:.0e}; so the holes may eat all but that')
