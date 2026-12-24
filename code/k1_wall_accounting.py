#!/usr/bin/env python3
"""K1 — wall accounting: classical-born -eps zones vs L0 (R6: all from base constants).
Question: can a zone BORN with V_min=-eps*rho_DE convert/eat the V=0 reservoir?
Channels: (Q) quantum nucleation [done: sigma_crit fortress]; (C) classical wall expansion;
(G) wall self-gravity regime. Owners: Coleman-De Luccia 1980; Zel'dovich-Kobzarev-Okun 1974;
Vilenkin 1981 / Ipser-Sikivie 1984; Blau-Guendelman-Guth 1987; Berezin-Kuzmin-Tkachev 1987;
Farhi-Guth 1987; Smolin 1992 (bounce behind horizon). Wiring question: Pitarn. Run: editor."""
import math
G=6.674e-11; c=2.998e8; hbar=1.055e-34; yr=3.156e7
H0=67.4*1e3/3.086e22
rho_c=3*H0**2/(8*math.pi*G); rho_DE=0.69*rho_c*c**2          # J/m3
R_obs=4.40e26; R_isl=1107*R_obs
MeV=1.602e-13; hbarc=hbar*c
cube=lambda E: (E*MeV)**3/hbarc**2                            # (E)^3 -> J/m2
sQCD,sEW,sGUT=cube(150),cube(246e3),cube(1e19)
print(f"rho_DE={rho_DE:.3e} J/m3  R_isl={R_isl:.3e} m")
print(f"sigma: QCD(150MeV)^3={sQCD:.2e}  EW(246GeV)^3={sEW:.2e}  GUT={sGUT:.2e} J/m2")
sc1=math.sqrt(3*rho_DE/(8*math.pi*G))*c**2                    # dimensional CDL scale, eps=1
print(f"sigma_crit(eps=1) dimensional={sc1:.2e} (doc anchor 5.8e16; O(1) convention)")
print("\n--- per-eps account ---")
for eps in (1.0,3e-2,1e-3,1e-26):
    dV=eps*rho_DE
    Rstar=2*sEW/dV                                            # flat-space growth radius, EW wall
    s_exp=dV*R_isl/2                                          # tension below which island-scale wall expands
    E_exp=(s_exp*hbarc**2)**(1/3)/MeV
    scrit=sc1*math.sqrt(eps)
    t_crunch=2*1.9e19*math.sqrt(1e-3/eps)                     # scaled from DR -eps integration
    print(f"eps={eps:.0e}: R*/R_isl={Rstar/R_isl:.1e} (EW wall: crush if >1) | "
          f"sigma_exp={s_exp:.2e} J/m2 = ({E_exp:.3g} MeV)^3 | sigma_crit={scrit:.1e} | "
          f"QCD/sigma_exp={sQCD/s_exp:.1e} EW/sigma_exp={sEW/s_exp:.1e} | t_crunch={t_crunch/yr:.1e} yr")
print("\n--- gravity leg (ZKO dominance) ---")
for name,s in(("QCD",sQCD),("EW",sEW)):
    Rg=c**4/(8*math.pi*G*s)                                   # wall BH-dominance radius
    Mw=4*math.pi*R_isl**2*s/c**2; Rs=2*G*Mw/c**2
    print(f"{name}: R_grav={Rg:.2e} m  R_isl/R_grav={R_isl/Rg:.1e}  "
          f"M_wall(isl)={Mw/2e30:.1e} Msun  R_s/R_isl={Rs/R_isl:.1e}")
print(f"\nlight-crossing of island = {R_isl/c/yr:.1e} yr  (<< 1e100 yr by ~86 orders)")
print("VERDICT: no channel converts L0 — (Q) blocked by sigma_crit; (C) R*>>R_isl for every")
print("wall >= QCD at eps<=eps_DESI (worst margin x3.6 QCD@ceiling, 1.6e10 EW); (G) every such")
print("wall at island scale is BH-dominant (R_isl/R_grav>=1.4e6) -> VIS repulsion / BGG-FG")
print("pinch-off: implosion behind a horizon, never invasion. Outside: -eps zone deposits as a")
print("BH corpse (ordinary L0 ledger, tau~M^3). Inside: crunch -> LQC bounce -> re-roll (item L")
print("gets its geometric home: inside the collapse horizon, Smolin-CNS native).")
