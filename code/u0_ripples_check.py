# u0_ripples_check.py (numpy) - numbers for KEYWORD_LOG topic 34: a still U0 that drops keep falling into
import numpy as np
G=6.674e-11; c=2.998e8; MSUN=1.989e30; LY=9.4607e15; YR=3.15576e7
# 1. a real drop: GW150914, peak strain 1.0e-21 at 410 Mpc, total mass ~65 Suns, ~3 Suns radiated (LIGO-Virgo 2016)
h0,d0,m0=1.0e-21,410*3.2616e6,65.
print("1. GW150914: strain %.0e at %.2g ly; 4 km arm moves %.1e m = 1/%.0f of a proton (1.7e-15 m)"%(h0,d0,h0*4e3,1.7e-15/(h0*4e3)))
# 2. same kind of drop, two holes of 1e11 Suns in all: strain scales as mass / distance
h=lambda m,r:h0*(m/m0)*(d0/r)
for r,n in ((1e5,"1e5 ly"),(1e10,"1e10 ly"),):
    print("2. drop of 1e11 Suns seen from %s: strain %.1e"%(n,h(1e11,r)))
print("   from the mean spacing of such holes in a still U0, 1e67 ly: strain 10^%.0f"%(np.log10(h0*(1e11/m0)*d0)-67))
# 3. the ripples that our own space carries now: NANOGrav 15-yr, characteristic strain 2.4e-15 at one wave per year
print("3. strain 2.4e-15 over 1 light-year: %.0f m"%(2.4e-15*LY))
# 4. steady rain that falls evenly everywhere for ever: energy density grows as rate*t, and the space starts to move when it reaches 1/(6 pi G t^2)
M=1e11*MSUN
for gap,per in ((1e67,2.1e100),(1e70,2.1e100)):
    lrate=np.log10(M)-3*(np.log10(gap)+np.log10(LY))-np.log10(per*YR)         # kg per m3 per s, in logs
    t=(-np.log10(6*np.pi*G)-lrate)/3-np.log10(YR)
    print("4. one 1e11-Sun drop per cube of %.0e ly per %.1e yr: still for ~10^%.1f yr"%(gap,per,t))

# 5. Not every hole merges, and merging is not eating gas (the author, 2026-12-17)
print("5. GW150914: 36 + 29 Suns -> 62, so %.0f%% of the mass left as ripples; no gas and no Eddington limit involved"%(100*3/65))
for a,b,n in ((1e6,4.9e9,"a million-Sun seed to NGC 1277 (4.9e9)"),):
    e=np.log(b/a); print("   %s by gas at exactly the Eddington limit: %.1f e-folds x 45 Myr = %.0f Myr without a break"%(n,e,e*45))
print("   the six relic galaxies sit +0.22 +- 0.09 dex above the usual relation: %.2f times heavier (%.2f to %.2f)"%(10**.22,10**.13,10**.31))
for M in (10,1e6,1e9,1e11): print("   a lone hole of %.0e Suns flashes after %.1e yr"%(M,2.1e67*M**3))
