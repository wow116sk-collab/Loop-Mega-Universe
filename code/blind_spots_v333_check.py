#!/usr/bin/env python3
"""Numbers behind the blind-spot review of LMU V3.33 (2026-12-24).
1 books of a zone; 2 fork-5 box in a still U0; 3 same stock through holes again and again;
4 A-field: turn of old light, H0; 5 how long the vacuum must hold; 6 supernova age correction."""
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq
G=6.67430e-11;c=2.99792458e8;hbar=1.054571817e-34;Ms=1.98847e30;yr=3.15576e7;ly=c*yr;Mpc=3.0856775814913673e22
tau=lambda M:5120*np.pi*G**2*M**3/(hbar*c**4)/yr
# 1 -------------------------------------------------------------
H0=67.4e3/Mpc; rm=0.315*3*H0**2/(8*np.pi*G); Mobs=rm*4/3*np.pi*(46.5e9*ly)**3
print(f"1. matter in sight {Mobs/Ms:.2e} Msun; smallest island (1107 times as wide) {Mobs/Ms*1107**3:.2e} Msun")
print(f"   seed of 8 g = {8e-3*c*c:.2e} J; one survivor of 1e11 Msun = {1e11*Ms*c*c:.2e} J, ratio {1e11*Ms/8e-3:.2e}")
print(f"   matter in sight / pile of 1e11 Msun = {Mobs/Ms/1e11:.2e}")
# 2 -------------------------------------------------------------
t=tau(1e11*Ms); need=np.log10(1+4.0e14); d=(Mobs*1107**3/1e-207)**(1/3)/ly
cap=lambda n:3*np.log10(n*t/d)+np.log10(4*np.pi/3)
print(f"2. one round {t:.2e} yr; islands {d:.1e} ly apart at 1e-207 kg/m3; box fails after round {brentq(lambda n:n*need-cap(n),1,500):.1f}")
print("   largest growth of what light can reach, round n to n+1:",{n:round(((n+1)/n)**3,2) for n in (1,2,5,10)},"needed 4.0e14")
# 3 -------------------------------------------------------------
print(f"3. all light back into holes: each round >= 4/3 heavier; 50 rounds = {50*np.log10(4/3):.1f} dex (file: 0.7 to 1.2)")
# 4 -------------------------------------------------------------
def field(m,Om,Or,Ai):
    def rhs(N,y):
        A,p=y;a=np.exp(N);H2=(3*Om*a**-3+3*Or*a**-4+0.5*m*m*A*A)/(3-0.5*p*p)
        return [p,-(3-0.5*p*p-(3*Om*a**-3+4*Or*a**-4)/(2*H2))*p-m*m*A/H2]
    return solve_ivp(rhs,(-9,0),[Ai,0],rtol=1e-9,atol=1e-11,dense_output=True)
def H2(s,m,Om,Or,N):
    A,p=s.sol(N);a=np.exp(N);return (3*Om*a**-3+3*Or*a**-4+0.5*m*m*A*A)/(3-0.5*p*p)
def shoot(m,Om,Or): return brentq(lambda x:H2(field(m,Om,Or,x),m,Om,Or,0.)-1,0.5,60/m)
Om,Or=0.31,4.15e-5/0.674**2
Ai=shoot(0.8,Om,Or);A0=field(0.8,Om,Or,Ai).sol(0)[0]
print(f"4. m=0.8: A_i={Ai:.3f}, today {A0:.3f}, moved {Ai-A0:.3f} Mpl; turn = g*dA/2")
for b in (0.277,0.200): print(f"   {b} deg needs g*Mpl = {2*np.radians(b)/(Ai-A0):.3f}")
om,orad=0.1430,4.15e-5
dist=lambda h,f:quad(lambda N:np.exp(-N)/np.sqrt(f(N)),-np.log(1090.),0,limit=400)[0]*2997.92458/h
h=0.6736;D0=dist(h,lambda N:om/h**2*np.exp(-3*N)+orad/h**2*np.exp(-4*N)+1-(om+orad)/h**2)
def Q(h,m):
    a,b=om/h**2,orad/h**2;s=field(m,a,b,shoot(m,a,b));return dist(h,lambda N:H2(s,m,a,b,N))
for m in (0.3,0.5,0.8): 
    h=100*brentq(lambda h:Q(h,m)-D0,0.55,0.70,xtol=1e-5);print(f"   m={m}: H0 {h:.2f}, LCDM 67.36; gap to 73.50: {73.50-h:.2f}, LCDM {73.50-67.36:.2f}")
# 5 -------------------------------------------------------------
def life(lg): return (np.log10(3/np.pi)-lg+3*np.log10(3.2616))/4+9
up=np.sqrt(40**2+184**2+144**2+2**2)
print(f"5. still arena, (pi/3) gamma c^3 t^4 = 1: 2018 value 10^{life(-582):.0f} yr, fast edge 10^{life(-582+up):.0f}; 2024 value 10^{life(-871):.0f}; one round 10^{np.log10(t):.1f}")
# 6 -------------------------------------------------------------
def cpl(m):
    s=field(m,Om,Or,shoot(m,Om,Or))
    def w(a):
        N=np.log(a);A,p=s.sol(N);K=0.5*p*p*H2(s,m,Om,Or,N);V=0.5*m*m*A*A;return (K-V)/(K+V)
    return w(1.),-(w(1.)-w(.999))/.001
ms=np.round(np.arange(0.1,2.01,0.05),2);loc=[(-1.,0.)]+[cpl(m) for m in ms]
D=lambda d,a,b,r:np.sqrt(((d[0]/a)**2+(d[1]/b)**2-2*r*d[0]*d[1]/a/b)/(1-r*r))
print("6. check m=0.8:",np.round(cpl(0.8),4))
for nm,w0,wa,a,b,sg in (("Pantheon+ as published",-.838,-.612,.054,.201,3.1),("Pantheon+ age-corrected",-.447,-1.585,.059,.227,9.8),("DES5Y as published",-.754,-.848,.056,.217,4.4),("DES5Y age-corrected",-.337,-1.902,.062,.246,11.7)):
    rs=np.linspace(-.99,-.2,2000);v=np.array([D((-1-w0,-wa),a,b,r)-sg for r in rs]);i=np.where(v[:-1]*v[1:]<0)[0]
    if len(i)==0: print("  ",nm,"no correlation fits the quoted sigma");continue
    for k in i:
        r=rs[k];ds=[D((p[0]-w0,p[1]-wa),a,b,r) for p in loc];j=int(np.argmin(ds))
        print(f"   {nm}: rho {r:.2f}; LCDM {sg}; best of the thawing family {ds[j]:.1f} at m={0 if j==0 else ms[j-1]}; m=0.8 {ds[1+list(ms).index(0.8)]:.1f}")
