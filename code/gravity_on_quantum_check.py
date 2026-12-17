# gravity_on_quantum_check.py  (stdlib + scipy) - numbers for KEYWORD_LOG topic 28
from math import pi, sqrt
from scipy.special import ai_zeros
h=6.62607015e-34; hb=h/(2*pi); c=299792458.0; G=6.67430e-11; kB=1.380649e-23; eV=1.602176634e-19
mn=1.67492749804e-27; mp=1.67262192369e-27; me=9.1093837015e-31; g=9.80665; e2=2.3070775e-28  # e^2/4pi eps0, J m
# 1. neutron bouncing on a mirror in Earth's gravity
z0=(hb**2/(2*mn**2*g))**(1/3)
a=-ai_zeros(3)[0]
print("1. neutron bouncer: z0 = %.3f um"%(z0*1e6))
for n,x in enumerate(a,1): print("   level %d: height %.1f um, energy %.2f peV"%(n,x*z0*1e6,mn*g*x*z0/eV*1e12))
# 2. frame dragging measured by Gravity Probe B
print("2. GP-B frame dragging: 37.2 +- 7.2 against 39.2 mas/yr -> off by %.2f sigma, measured to %.0f%%"%((39.2-37.2)/7.2,7.2/37.2*100))
# 3. LMU terminal flash: is it inside the range where gravity may be treated as classical?
mpl=sqrt(hb*c/G); Epl=mpl*c**2/eV/1e9
M=1.5e-3
T=hb*c**3/(8*pi*G*M)/eV/1e9   # GeV (kT)
rs=2*G*M/c**2; lpl=sqrt(hb*G/c**3)
print("3. flash 1.5 g: kT = %.2e GeV; M/m_Planck = %.2e; kT/E_Planck = %.2e; r_s/l_Planck = %.2e"%(T,M/mpl,T/Epl,rs/lpl))
print("   m_Planck = %.2e g, E_Planck = %.2e GeV; share of the 1.5 g left when the hole is down to 1 Planck mass = %.1e"%(mpl*1e3,Epl,mpl/M))
print("   lifetime of 1.5 g, photons-only formula 5120 pi G^2 M^3/(hbar c^4): %.1e s"%(5120*pi*G**2*M**3/(hb*c**4)))
# 4. how weak gravity is between two single particles
print("4. electric/gravity force: two protons %.1e ; electron-proton %.1e"%(e2/(G*mp**2), e2/(G*me*mp)))
