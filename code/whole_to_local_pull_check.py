#!/usr/bin/env python3
"""Is it the same principle as gravity on different stars? Was everything heaviest at the very start, and did local gravity take over later?   (author, 2026-12-25)
Part 1  weight against mass, star by star.
Part 2  pull of the whole zone, then and now, and how far the excess of mass of topic 70 may have grown toward the start.
Part 3  when the local pulls take over: share of all matter that sits in clumps (Sheth & Tormen 1999; transfer function Eisenstein & Hu 1998, no wiggles).
Part 4  if local gravity made things heavier in the same way: the limit from the Sun."""
import numpy as np
from scipy.integrate import quad
G=6.6743e-11;c=2.99792458e8;Ms=1.98847e30;h,Om,wb,ns,s8=.675,.3125,.02237,.965,.81;wm=Om*h*h;wr=4.184e-5;OL=1-Om
print('1. WEIGHT CHANGES, MASS DOES NOT: a person of 60 kg')
for n,M,R in (('Moon',7.342e22,1.7374e6),('Mars',6.417e23,3.3895e6),('Earth',5.972e24,6.371e6),('Jupiter',1.898e27,6.9911e7),('Sun',Ms,6.957e8),('white dwarf 0.6 Suns',.6*Ms,8.9e6),('neutron star 1.4 Suns',1.4*Ms,1.2e4)):
    g=G*M/R**2;print(f'   {n:22s} pull {g/9.81:9.3g} times ours, scale reads {60*g/9.81:9.3g} kg, mass 60 kg; depth GM/Rc2 {G*M/R/c**2:.1e}')
print('2. THE WHOLE ZONE')
f=1091.;r=wr*f/wm;print(f'   first light against today, pull per metre of distance: matter x {f**3:.2e}, light counts double: x {f**3*(1+2*r):.1e}. This is already in the expansion formula (Friedmann 1922)')
Y=lambda x:.2470*((3.044+12.3*x)/3.044)**.163
from scipy.optimize import brentq
xm=brentq(lambda x:Y(x)-(.2458+2*.0013),0,.2);print(f'   when helium was made (minutes, 1+z ~ 3e8) masses may have been at most {100*xm:.2f}% above today (2 sigma)')
for n in (1,1.5,3): print(f'   but 0.56% at the first light growing on as (1+z)^{n} would be x {.0056*(3e8/1091)**n:.1e} then: so it has to be level before the first light')
for z in (20,10): print(f'   left at z={z} if it falls as (1+z)^1.5: {.0056*((1+z)/1091)**1.5:.1e} ({100*((1+z)/1091)**1.5:.2f}% of the excess)')
Tew=159.5e9;gs=106.75;Mp=2.435e27;t=np.sqrt(90/(np.pi**2*gs))*Mp/(2*Tew**2)*6.582e-16;print(f'   above ~160 GeV (age below {t:.1e} s) the Higgs field is at zero and electrons and quarks have no mass of their own')
print('3. SHARE OF MATTER IN CLUMPS')
th=2.7255/2.7;s=44.5*np.log(9.83/wm)/np.sqrt(1+10*wb**.75);aG=1-.328*np.log(431*wm)*wb/wm+.38*np.log(22.3*wm)*(wb/wm)**2
def T(k): ge=Om*h*(aG+(1-aG)/(1+(.43*k*h*s)**4));q=k*th**2/ge;L=np.log(2*np.e+1.8*q);return L/(L+(14.2+731/(1+62.5*q))*q*q)
k=np.geomspace(1e-5,3e3,8000);P=k**ns*T(k)**2
def sig(R): x=k*R;W=3*(np.sin(x)-x*np.cos(x))/x**3;return np.sqrt(np.trapezoid(P*W*W*k**3,np.log(k))/(2*np.pi**2))
A=s8/sig(8.);rho=2.775e11*Om
E=lambda a:np.sqrt(Om/a**3+OL);D=lambda a:E(a)*quad(lambda y:(y*E(y))**-3 if y>0 else 0,1e-8,a)[0];D1=D(1.)
fst=lambda v:.3222*np.sqrt(2*.707/np.pi)*(1+(1/(.707*v*v))**.3)*np.exp(-.707*v*v/2)
age=lambda z:quad(lambda a:1/(a*np.sqrt(Om/a**3+OL+wr/h/h/a**4)),1e-9,1/(1+z))[0]*977.8/(100*h)
S={M:A*sig((3*M*h/(4*np.pi*rho))**(1/3)) for M in (1e8,1e10,1e12)}
for z in (30,20,15,10,6,3,2,1,.5,0):
    d=D(1/(1+z))/D1;F=[quad(fst,1.686/(S[M]*d),40)[0] for M in S];print(f'   z={z:<4} age {age(z):6.2f} billion years: in clumps above 1e8 Suns {100*F[0]:6.2f}%, above 1e10 {100*F[1]:6.2f}%, above 1e12 {100*F[2]:6.2f}%')
print('4. IF A STAR DID THE SAME BY ITSELF')
lim=(2.3+2*2.3)*1e-5/2;print(f'   radio signals past the Sun (Bertotti, Iess & Tortora 2003: gamma-1 = (2.1 +- 2.3)e-5) leave a companion field at most ~{lim:.0e} of the pull: mass up by at most {lim:.0e} x depth')
print(f'   the whole zone needed 0.0056 for a depth of 0.38: {.0056/.38:.3f} x depth, {.0056/.38/lim:.0f} times more. So the field has to be at rest by now, as in Damour & Nordtvedt 1993; near the Sun\'s surface the gain is below {lim*2.1e-6:.0e}')
