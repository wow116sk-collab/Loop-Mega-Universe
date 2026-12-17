# unselected_outcome_energy_check.py (stdlib) - numbers for KEYWORD_LOG topic 29
# Question: if the outcome that is not selected turned into energy, how much could there be?
from math import pi, log
hb=1.054571817e-34; c=299792458.0; G=6.67430e-11; kB=1.380649e-23; eV=1.602176634e-19; mp=1.67262192369e-27
yr=3.15576e7; age=13.787e9*yr
H0=67.66e3/3.0856775814913673e22; OL=0.6889; Ob=0.04897      # Planck 2018 (TT,TE,EE+lowE+lensing+BAO)
rc=3*H0**2/(8*pi*G)
rde=OL*rc*c**2; nb=Ob*rc/mp
# 1. heat for erasing one bit (Landauer 1961; measured by Berut 2012)
for T in (300.0,2.7255): print("1. kT ln2 at %.4g K = %.2e J = %.2e eV"%(T,kB*T*log(2),kB*T*log(2)/eV))
# 2. the one family of theories in which selecting an outcome does make energy: GRW / CSL collapse
lam=1e-16; rC=1e-7
P=3*lam*hb**2/(4*mp*rC**2)                                     # W per nucleon, GRW 1986 values
E=P*age
print("2. GRW heating: %.1e W per nucleon (%.1e eV/s); in %.1f Gyr %.1e eV per nucleon"%(P,P/eV,age/yr/1e9,E/eV))
print("   ordinary matter: %.3f nucleons per m^3; dark energy %.2e J/m^3 = %.2e eV per nucleon"%(nb,rde,rde/nb/eV))
print("   GRW energy made so far / dark energy = %.1e"%(E*nb/rde))
print("   collapse rate needed to make today's dark energy this way: lambda = %.1e per s (at r_C = 1e-7 m)"%(lam*rde/(E*nb)))
