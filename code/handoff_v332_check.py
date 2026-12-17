# handoff_v332_check.py (numpy, scipy) - numbers used when checking the V3.32 handoff
import numpy as np
from scipy.integrate import quad
G=6.674e-11; c=2.998e8; YR=3.15576e7; MSUN=1.989e30; LY=9.4607e15; PC=3.0857e16
H0=67.66; Om=0.3111; Or=9.1e-5; OL=1-Om-Or; tH=977.8/H0
age=lambda z:tH*quad(lambda x:x/np.sqrt(Or+Om*x+OL*x**4),0,1/(1+z))[0]
print("1. 175 pc = %.0f light-years; age of the universe at z=3.273: %.2f, z=8: %.2f, z=10.361: %.2f Gyr"%(175*PC/LY,age(3.273),age(8),age(10.361)))
print("2. tries for an even chance at p=1e-6: %.0f"%(np.log(.5)/np.log1p(-1e-6)))
# 3. How thin must U0 be, on average, to look still while one survivor of 1e11 Suns evaporates?
T=2.1e100*YR; rho=1/(6*np.pi*G*T**2)              # density whose own gravity or expansion acts on the time T
today=0.3111*3*(H0*1e3/(1e6*PC))**2/(8*np.pi*G)   # matter density now
M=1e11*MSUN; lr=np.log10(rho); lgap=(np.log10(M)-lr)/3; lN=np.log10(4/3*np.pi)+3*np.log10(c*T)+lr-np.log10(M)   # in logs: the numbers overflow
print("3. log10 density %.1f kg/m3 = 10^%.0f times thinner than the universe today; one 1e11-Sun hole per cube of 10^%.0f ly; holes within light reach 10^%.0f"%(np.log10(rho),np.log10(today/rho),lgap-np.log10(LY),lN))
print("   at that density a 2/(3t) expansion stretches lengths by 10^%.0f per year"%np.log10(2/3/2.1e100))
# 4. Same lump, same density: growth to collapse in a still medium against a 2/(3t) dust background
for d in (1e-1,1e-3,1e-5):
    still=np.log(1.686/d)*np.sqrt(6/4); dust=(1.686/d)**1.5     # in units of the start time t0 (6 pi G rho t0^2 = 1)
    print("4. lump of 1 in %.0f: still %.1f t0, dust %.2g t0, still is %.2g times faster"%(1/d,still,dust,dust/still))
