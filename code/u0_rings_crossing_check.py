# Rings that cross in a still U0: can they close by themselves? (V3.33, author's picture of 2026-12-24)
# Needs numpy only. Every line says what goes in.
import numpy as np
G,c=6.674e-11,2.998e8; MSUN,LY,YR=1.989e30,9.461e15,3.156e7
rng=np.random.default_rng(1)

# 1. How strong must the summed ripple be before a patch closes?
#    energy density of a wave of amplitude H and angular frequency w: u = c^2 w^2 H^2 /(32 pi G) (Isaacson 1968, plane wave, time average)
#    patch of radius R closes when 2 G E /(R c^4) = 1, E = u 4/3 pi R^3. This gives w^2 H^2 R^2 /(12 c^2) = 1.
print("1. summed strain at which a patch closes (linear estimate, order of magnitude only)")
for name,x in (("quarter wavelength",0.25),("half wavelength",0.5)):
    print("   patch radius = %s: H = %.2f, whatever the wavelength"%(name,np.sqrt(12)/(2*np.pi*x)))

# 2. How many rings in step?
for h in (1e-6,1e-8): print("2. rings of strain %.0e, all in step: %.1e to %.1e of them"%(h,1.10/h,2.21/h))

# 3. How loud is a ring for the mass that makes it?  kappa = h r c^2 /(G M)
h0,d0,m0=1.0e-21,410*3.2616e6*LY,65*MSUN       # GW150914, LIGO-Virgo 2016
kap=h0*d0*c**2/(G*m0)
print("3. loudness of a merger ring, h = kappa G M/(c^2 r): kappa = %.2f from GW150914"%kap)

# 4. The bound. Each source i gives at most h_i = kappa G M_i/(c^2 r_i); its gravity there has depth Phi_i/c^2 = G M_i/(c^2 r_i).
#    So the sum in perfect step is H_max = kappa * Phi/c^2, for any arrangement. Closing (H ~ 1.1 to 2.2) needs Phi/c^2 of
print("4. depth of gravity needed at the crossing point: Phi/c^2 = %.0f to %.0f; a nearly flat U0 has far below 1"%(1.10/kap,2.21/kap))
#    check on random arrangements, all rings in step
for k in range(3):
    M=10**rng.uniform(1,11,100000)*MSUN; r=10**rng.uniform(6,9,100000)*LY
    H=np.sum(kap*G*M/(c**2*r)); P=np.sum(G*M/(c**2*r)); print("   random arrangement %d: H/depth = %.3f"%(k+1,H/P))
#    V3.32's own limit for a U0 that still looks still after 2.1e100 yr: mean density below 1e-207 kg/m3
R=2.1e100*YR*c; lg=np.log10(2*np.pi*G)+(-207)+2*np.log10(R)-2*np.log10(c)
print("   at V3.32's density limit, out to %.0e ly: depth %.2f, so H_max = %.3f, %.0f to %.0f times too small"%(R/LY,10**lg,kap*10**lg,1.10/(kap*10**lg),2.21/(kap*10**lg)))

# 5. A pile that is already there: a patch filled to the fraction C of closing needs only the rest from the rings
for C in (0.5,0.9,0.99,0.9999): print("5. pile at %.4g of closing: rings must supply strain %.3f to %.3f"%(C,1.10*np.sqrt(1-C),2.21*np.sqrt(1-C)))
H=kap*10**lg
print("   the most that rings can give at the density limit (H = %.3f) tips a pile that is within %.1e to %.1e of closing"%(H,(H/2.21)**2,(H/1.10)**2))

# 6. Out of step: crest heights of many random waves (Longuet-Higgins 1952): chance of a crest above H is exp(-H^2/(2 s^2))
for s in (1e-1,1e-2,1e-3): print("6. usual strain %.0e: chance that a crest passes 1.1 = 10^%.0f"%(s,-(1.10**2/(2*s**2))/np.log(10)))

# 7. What a sea of ripples does to space: pressure = +1/3 of the energy, so rho + 3p = 2 rho > 0: it brakes, it does not push
print("7. ripples: w = +1/3, rho + 3p = 2 rho > 0; a floor of dark energy has w = -1, rho + 3p = -2 rho")
