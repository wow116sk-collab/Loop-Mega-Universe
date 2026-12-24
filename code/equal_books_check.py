#!/usr/bin/env python3
"""Author, 2026-12-24 21:17: U0 is endless; what goes in must equal what comes out; a U1 may have any size,
set by whether it catches and by how much there is to eat at birth. What that costs and what it settles."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
G=6.67430e-11;c=2.99792458e8;hbar=1.054571817e-34;Ms=1.98847e30;yr=3.15576e7;ly=c*yr;Mpc=3.0856775814913673e22;aR=7.565733e-16
H0=67.4e3/Mpc; rm=0.315*3*H0**2/(8*np.pi*G); R=46.5e9*ly; M=rm*4/3*np.pi*R**3
print(f"1. least our U1 ate: {M/Ms:.2e} Msun = {M/Ms/1e11:.1e} holes of 1e11 Msun")
r=(3*M/(4*np.pi*1e-207))**(1/3)/ly
print(f"   gathered from a ball of radius {r:.1e} ly at 1e-207 kg/m3; light needs {r:.1e} yr, a 1e11 Msun hole lives 2e100")
tau=5120*np.pi*G**2*(1e11*Ms)**3/(hbar*c**4)/yr
ff=lambda rho:np.sqrt(3*np.pi/(32*G*rho))/yr
print(f"   falling together under its own weight from 1e-207 kg/m3 takes {ff(1e-207):.1e} yr, {ff(1e-207)/tau:.1f} lives of a 1e11 Msun hole ({tau:.1e} yr)")
print(f"   to gather within one such life a patch must be {(ff(1e-207)/tau)**2:.0f} times denser than that average")
print(f"2. in 10, out 20: stock after 50 rounds x{2.0**50:.1e}")
print("3. a flat zone that paid in full, no push: edge of a ball of dust, R=(9GM/2)^(1/3) t^(2/3), leaves its own horizon at t=4GM/3c^3")
for nm,m in (("what we see",M/Ms),("smallest island of the file",M/Ms*1107**3),("1e11 Msun",1e11),("1e15 Msun",1e15)):
    print(f"   {nm} {m:.1e} Msun: horizon {2*G*m*Ms/c**2/ly:.2e} ly, out after {4*G*m*Ms/(3*c**3)/yr:.2e} yr")
print(f"   what we see now: radius {R/ly:.2e} ly")
print("4. density when a pile closes, against a hot start")
for m in (1e11,M/Ms): print(f"   {m:.1e} Msun: {3*c**6/(32*np.pi*G**3*(m*Ms)**2):.1e} kg/m3")
for T in (1e10,1e15):
    g=10.75 if T==1e10 else 106.75; rho=g/2*aR*T**4/c**2
    print(f"   at {T:.0e} K density {rho:.1e} kg/m3: only piles below {np.sqrt(3*c**6/(32*np.pi*G**3*rho))/Ms:.1e} Msun get that hot before they close")
print("5. the push as an energy, m in H0: share of field and matter in one and the same piece of space")
Om,Or=0.31,4.15e-5/0.674**2
def run(m,Ai,N1):
    def rhs(N,y):
        A,p=y;a=np.exp(N);H2=(3*Om*a**-3+3*Or*a**-4+0.5*m*m*A*A)/(3-0.5*p*p)
        return [p,-(3-0.5*p*p-(3*Om*a**-3+4*Or*a**-4)/(2*H2))*p-m*m*A/H2]
    return solve_ivp(rhs,(-9,N1),[Ai,0],rtol=1e-9,atol=1e-12,dense_output=True)
def rhoA(s,m,N):
    A,p=s.sol(N);a=np.exp(N);H2=(3*Om*a**-3+3*Or*a**-4+0.5*m*m*A*A)/(3-0.5*p*p);return 0.5*p*p*H2+0.5*m*m*A*A,H2
for m in (0.5,0.8,1.0):
    Ai=brentq(lambda x:rhoA(run(m,x,0),m,0.)[1]-1,0.5,60/m); N1=np.log(200 if m==0.5 else 60); s=run(m,Ai,N1)
    out=[]
    for a in (0.1,1,5,20,60): 
        if np.log(a)<=N1: out.append((a,round(float(rhoA(s,m,np.log(a))[0]*a**3/(3*Om)),3)))
    print(f"   m={m}: field/matter at a = {out}", "" if m!=0.5 else f"and {float(rhoA(s,m,N1)[0]*200**3/(3*Om)):.0f} at 200")
