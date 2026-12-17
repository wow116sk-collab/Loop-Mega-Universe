# unselected_to_dark_energy_check.py (numpy, scipy) - numbers for KEYWORD_LOG topic 31
# Question: if the quantum outcome that is not selected turned into dark energy, would the universe expand as observed?
# Vacuum-like energy does not thin out, so rho_X(t) = integral of the production rate per unit physical volume.
import numpy as np
from scipy.integrate import quad, cumulative_trapezoid
Om,Or=0.3111,9.1e-5; OL=1-Om-Or; Ob=0.04897; H0=67.66
E=lambda z:np.sqrt(Om*(1+z)**3+Or*(1+z)**4+OL)
# --- 1. share of everything present at redshift z that had to be converted, if all dark energy was made then
print("1. share of all matter+radiation to convert")
for z in (0,1,5,1100,1e9,7e11): print("   z=%-8.3g %.2e of everything there, %.2e of ordinary matter"%(z,OL/(Om*(1+z)**3+Or*(1+z)**4),OL/(Ob*(1+z)**3)))
# --- 2. when is the dark energy made, if production follows something physical?
psi=lambda z:0.015*(1+z)**2.7/(1+((1+z)/2.9)**5.6)           # star formation, Madau & Dickinson 2014, per comoving volume
def made(rate,z1,z2): return quad(lambda u:rate(np.exp(u)-1)/E(np.exp(u)-1),np.log(1+z1),np.log(1+z2),limit=400,epsrel=1e-9)[0]
matter=lambda z:(1+z)**3                                      # events per atom at a steady rate
light =lambda z:(1+z)**6                                      # photon hits on free charges (z>1100 only)
stars =lambda z:psi(z)*(1+z)**3
for name,r,zs in (("steady rate per atom, from first light (z=1100)",matter,1100),("steady rate per atom, from z=7e11",matter,7e11),("with the stars (from z=20)",stars,20)):
    tot=made(r,0,zs) if zs<1e4 else made(r,0,1e3)+made(r,1e3,1e6)+made(r,1e6,1e9)+made(r,1e9,zs)
    print("2. %-50s made after z=1: %.2e ; after z=0.5: %.2e of the total"%(name,made(r,0,1)/tot,made(r,0,.5)/tot))
# --- 3. equation of state if it is made with the stars: w = -1 - (dln rho/dln a)/3
z=np.linspace(0,20,40001); u=np.log(1+z); y=stars(z)/E(z)
cum=cumulative_trapezoid(y,u,initial=0); rho=(cum[-1]-cum)
for zz in (0,0.5,1,2):
    i=np.argmin(abs(z-zz)); print("3. with the stars: z=%.1f  rho/rho_today=%.3f  w=%.2f"%(zz,rho[i]/rho[0],-1-y[i]/rho[i]/3))
