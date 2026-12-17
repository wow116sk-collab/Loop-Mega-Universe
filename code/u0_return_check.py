# u0_return_check.py (numpy) - numbers for KEYWORD_LOG topic 37: everything comes back to U0, in another form
import numpy as np
h=6.62607e-34; hb=h/(2*np.pi); c=2.99792e8; G=6.6743e-11; kB=1.380649e-23; MS=1.989e30; LY=9.4607e15; YR=3.15576e7
T=lambda M:hb*c**3/(8*np.pi*G*M*kB)
# 1. the form it comes back in: light from an evaporating hole, so cold that no instrument could find it
for m in (10,1e11): t=T(m*MS); lam=2.898e-3/t; print("1. hole of %g Suns: light at %.1e K, typical wave %.1e m = %.2g light-years"%(m,t,lam,lam/LY))
# 2. colder (bigger) holes swallow the light of warmer (smaller) ones: temperature goes as 1/mass
print("2. a hole of 1e11 Suns is %.0e times colder than one of 10 Suns, so it gains mass from that light"%(T(10*MS)/T(1e11*MS)))
# 3. seen from a still U0: what went in is what can come out
m=8.2e-3; print("3. start ~8.2 g; seen from outside it can give back 8.2 g = %.1e J, not the ~1e54 kg inside"%(m*c**2))
# 4. light in an expanding space loses energy to nobody; in a still space it does not: stretch of 1101 since first light
print("4. the first light has kept 1/%d of its energy per photon in our expanding space; in a still one all of it"%1101)
