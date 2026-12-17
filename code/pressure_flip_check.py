# pressure_flip_check.py (numpy, scipy) - the June 2026 pressure flip, rerun and applied to a pile in U0
# Loop quantum cosmology, effective form: H^2 = (8 pi G/3) rho (1 - rho/rho_c), rho_c = 0.41 Planck densities
# (Ashtekar, Pawlowski & Singh 2006; Taveras 2008). Units: G = c = hbar = 1.
import numpy as np
from scipy.optimize import minimize_scalar
mP=2.176434e-5; rhoP=5.155e96; rc=0.41           # g ; kg/m3
rinf=1.1e84/rhoP                                 # LMU's inflation density (V^1/4 ~ 1e16 GeV)
w8=lambda x,w:(1-4*x)+3*w*(1-2*x)                # (rho+3p)_eff / rho, x = rho/rho_c
print("1. light: weight rho+3p, in rho_c: "+", ".join("%.3g at %.3g"%(x*w8(x,1/3.),x) for x in (.2,1/3.,.5,1.)))
for w,n in ((1/3.,"light"),(0.,"dust")):
    xf=(1+3*w)/(4+6*w)                           # where the weight changes sign
    # a horizon closes round the pile when (R H)^2 = 1 ; R H peaks exactly at the flip
    k=3*(1+w); xm=minimize_scalar(lambda x:-(x**(1-2./k)*(1-x)),bounds=(1e-4,.999),method="bounded",options={"xatol":1e-9}).x
    rho=xf*rc; H=np.sqrt(8*np.pi/3*rho*(1-xf)); R=1/H; M=4*np.pi/3*rho*R**3
    print("2. %-5s flips at %.3f rho_c = %.1e kg/m3; R*H peaks at %.3f; heaviest pile that flips with no horizon: %.2f Planck masses = %.1e g, radius %.2f Planck lengths"%(n,xf,rho*rhoP,xm,M,M*mP,R))
    if w: Mf,Rf,rf=M,R,rho
g=0.2375; print("   check: Lewandowski et al. 2023 dust bound, (4/(3 sqrt3)) sqrt(16 sqrt3 pi g^3) = %.2f Planck masses"%(4/(3*3**.5)*np.sqrt(16*3**.5*np.pi*g**3)))
patch=np.sqrt(3/(32*np.pi*rinf))
print("3. patch that can inflate at LMU's scale: %.1f g, %.1e times the heaviest pile that flips in the open"%(patch*mP,patch/Mf))
print("   it fills its horizon at 1.1e84 kg/m3; the flip needs %.1e times more: the hole closes first, the flip comes inside"%(rf/rinf))
hub=1/np.sqrt(8*np.pi/3*rinf)
for p,n in ((4,"as light"),(6,"as a fast-rolling field")):
    size=Rf*(rf/rinf)**(1./p); print("4. small pile after the flip, thinning %-24s: %.0f Planck lengths when the density has fallen to 1.1e84; needed %.1e: %.0f times too small"%(n,size,hub,hub/size))
tau=5120*np.pi*(patch)**3*5.391e-44; print("5. seen from U0, an %.1f g hole is gone in %.0e s"%(patch*mP,tau))
# 6. which pressure pushes? weight = rho + 3p: zero at p = -rho/3, so pressure just below zero still pulls
print("6. weight rho+3p per unit of energy: p=0: %g, p=-0.1: %g, p=-1/3: %g, p=-1: %g"%tuple(round(1+3*q,3) for q in (0,-.1,-1/3.,-1)))
x5=1/5.; print("   in the quantum flip of light the pressure itself goes below zero at %.2f rho_c, the weight at %.2f rho_c"%(x5,1/3.))
# 7. seen from outside: a patch that inflates must reach at least its own Hubble radius, and there 2GM/R = (R H)^2 = 1
for f in (.5,.9,1.,2.): M=4*np.pi/3*rinf*(f*hub)**3; print("7. patch of %.1f Hubble radii, %.1f g: 2GM/R = %.2f %s"%(f,M*mP,2*M/(f*hub),"-> a black hole from outside" if 2*M/(f*hub)>=.9999 else "-> no horizon, but too small to inflate"))
