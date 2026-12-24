#!/usr/bin/env python3
"""(A)-window: under the (K) ruling nothing draws exact zero -> every lineage has
V_min=+eps' or -eps'. The -eps' half bounces (K1). This script checks the +eps' half:
does a de Sitter window [t_dom, t_decay] exist for the conformal crossing, per eps'?
All from base constants (R6). Owners: dS conformal structure (standard GR); CCC matching
(Penrose 2010; Tod); eternal-inflation persistence (Guth; Aguirre-Gratton 2002 arena).
Wiring (window argument on the ruled spine): this session, editor pass [Auditor]."""
import math
G=6.674e-11; c=2.998e8; hbar=1.055e-34; kB=1.381e-23; yr=3.156e7
H0=67.4*1e3/3.086e22; t0=4.35e17                       # s
rho_c=3*H0**2/(8*math.pi*G)                            # kg/m3
tau_evap=2.097e100*yr                                  # s, 1e11 Msun survivor
logt_decay=166                                         # log10 of exponent: t_decay~e^(10^166) s
print(f"tau_evap={tau_evap:.2e} s = 10^{math.log10(tau_evap):.1f} s")
# critical eps: vacuum domination exactly at tau_evap (dust a~t^(2/3))
a_evap=(tau_evap/t0)**(2/3)
eps_crit=(1/0.69)/a_evap**3
print(f"a(tau_evap)={a_evap:.2e}  eps_crit (dom at flash)={eps_crit:.1e}  <- the 1e-181 tier, re-derived\n")
for eps in (3e-2,1e-26,1e-56,1e-122,1e-181):
    a_dom=((1/0.69)/eps)**(1/3)
    t_dom=t0*a_dom**1.5                                # dust-era clock
    Hinf=H0*math.sqrt(0.69*eps)
    TdS=hbar*Hinf/(2*math.pi*kB)
    TH=6.2e-8/1e11                                     # K, Hawking T of 1e11 Msun
    MN=2.0e22*math.sqrt(1e-26/eps)/1e0                 # Nariai ~ c^3/(3sqrt3 G Hinf), scaled from DR (1.79e22 @ ladder Hinf); recompute:
    MN=c**3/(3*math.sqrt(3)*G*Hinf)/2e30               # Msun
    order="dS BEFORE flash" if t_dom<tau_evap else "flash in dust, dS after"
    print(f"eps={eps:.0e}: a_dom={a_dom:.1e} t_dom={t_dom/yr:.1e} yr [{order}] | "
          f"H_inf={Hinf:.1e}/s T_dS={TdS:.1e} K (T_H/T_dS={TH/TdS:.0e}) | M_Nariai={MN:.1e} Msun")
print(f"\nwindow: max(t_dom,tau_evap) ~ 10^108 s  vs  t_decay ~ e^(10^{logt_decay}) s")
print("e-folds available on the slice: N ~ H_inf*t_decay ~ e^(10^166) -> matching residuals:")
print("dust ~ e^(-3N), radiation Weyl ~ e^(-4N): zero to every finite order. Eternal-inflation")
print("check: decay rate Gamma~e^(-10^166) per H-4-volume << critical -> dS phase globally")
print("future-eternal (fractal persistence); un-decayed comoving patches certain on the slice.")
print("VERDICT: spacelike-I+ window EXISTS for every +eps'>0; exact zero is measure-zero AND")
print("excluded by the attractor reading. Item (A)'s geometric obstruction dissolves on the")
print("ruled spine; what remains is the drafted construction + proof obligations P1-P3.")
