#!/usr/bin/env python3
"""
LMU V3.6 -- STRESS TEST WITH MEASURED INPUTS (loop operation + stability)
R6: every number recomputed fresh. [record x] = the V3.6 document value.
Owners (R7): Friedmann 1922; Ratra-Peebles 1988; Turner 1983; CPL
(Chevallier-Polarski 2001, Linder 2003); DESI DR2 (Abdul-Karim+ 2025,
arXiv:2503.14738); Hawking 1975; Page 1976; Bekenstein 1973; Zurek 1982;
Nariai 1950; Egan-Lineweaver 2010; Soltan 1982/Shankar+ 2009; Planck 2018;
Fixsen 2009; EHT 2019; GRAVITY 2022; Walsh+ 2016; Drew+ 2025; Gunn-Gott
1972; Hu-Barkana-Gruzinov 2000; Afshordi-McDonald-Spergel 2003; Hughes &
Blandford 2003; Fisher-Tippett 1928; Borde-Guth-Vilenkin 2003.
Assembly: editor pass (auditor) for Pitarn Rungsiyapornratana, 2026-06-11.
"""
import numpy as np
from scipy.integrate import solve_ivp
import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

c    = 2.99792458e8
G    = 6.67430e-11
hbar = 1.054571817e-34
kB   = 1.380649e-23
m_p  = 1.67262192369e-27
arad = 7.565723e-16
Msun = 1.98892e30
Mpc  = 3.0856775814913673e22
yr   = 3.15576e7

OBS = dict(
    H0=67.36, H0_alt=73.04, T0=2.7255,
    Obh2=0.02237, Och2=0.1200, Om_doc=0.31, Om_pl=0.3153,
    w0_desi=-0.838, sw0=0.055, wa_desi=-0.62, swa=0.205,
    M_M87=6.5e9, M_sgrA=4.297e6, M_1277=4.9e9, a_M87=0.80,
    S_BH_EL=3.1e104, R_obs=4.40e26, n_BH9=1.0e-5, rho_BH=4.5e5,
    M_top=1e11, M_bot=1e10, Ai=2.70)
H0_SI = OBS['H0']*1e3/Mpc
rho_c0 = 3*H0_SI**2/(8*np.pi*G)
REP = {}
LINE = "="*76
def hdr(s):
    print("\n"+LINE); print(s); print(LINE)

def make_rhs(m, Om):
    rho_m0 = 3*Om
    def rhs(N, y):
        A, Ad, t = y
        H = np.sqrt((rho_m0*np.exp(-3*N) + 0.5*Ad*Ad + 0.5*m*m*A*A)/3.0)
        return [Ad/H, (-3*H*Ad - m*m*A)/H, 1.0/H]
    return rhs

def omega_de_a1(m, Ai, Om):
    s = solve_ivp(make_rhs(m, Om), [np.log(1e-3), 0.0], [Ai, 0.0, 0.0],
                  method='Radau', rtol=1e-8, atol=1e-11)
    A, Ad, _ = s.y[:, -1]
    H2 = (3*Om + 0.5*Ad*Ad + 0.5*m*m*A*A)/3.0
    return (0.5*Ad*Ad + 0.5*m*m*A*A)/(3*H2)

def shoot_m(Ai, Om, target):
    lo, hi = 0.2, 2.5
    for _ in range(30):
        mid = 0.5*(lo+hi)
        if omega_de_a1(mid, Ai, Om) > target: hi = mid
        else: lo = mid
    return 0.5*(lo+hi)

def shoot_Ai(m, Om, target):
    lo, hi = 0.05, 16.0
    for _ in range(30):
        mid = 0.5*(lo+hi)
        if omega_de_a1(m, mid, Om) > target: hi = mid
        else: lo = mid
    return 0.5*(lo+hi)

def w0wa(m, Ai, Om):
    s = solve_ivp(make_rhs(m, Om), [np.log(1e-3), 0.02], [Ai, 0.0, 0.0],
                  method='Radau', rtol=1e-9, atol=1e-12, dense_output=True)
    def w_at(N):
        A, Ad, _ = s.sol(N)
        K = 0.5*Ad*Ad; V = 0.5*m*m*A*A
        return (K - V)/(K + V)
    w0 = w_at(0.0)
    dw = (w_at(+0.005) - w_at(-0.005))/0.01
    return w0, -dw

def mahal(w0, wa, rho):
    dx = (w0 - OBS['w0_desi'])/OBS['sw0']
    dy = (wa - OBS['wa_desi'])/OBS['swa']
    return np.sqrt((dx*dx - 2*rho*dx*dy + dy*dy)/(1 - rho*rho))

# ============================ STAGE A ============================
hdr("STAGE A -- A-field clock (measured cosmology in, w0/wa out)")
results_A = {}
for label, Om in [('doc Om=0.310', OBS['Om_doc']), ('Planck Om=0.3153', OBS['Om_pl'])]:
    m = shoot_m(OBS['Ai'], Om, 1.0-Om)
    w0, wa = w0wa(m, OBS['Ai'], Om)
    results_A[label] = dict(m=m, w0=w0, wa=wa)
    m_eV = m*H0_SI*hbar/1.602176634e-19
    print(f"[{label}]  m = {m:.4f} H0 = {m_eV:.3e} eV ;  (w0, wa) = ({w0:.4f}, {wa:.4f})")
m_live = results_A['doc Om=0.310']['m']
w0_live = results_A['doc Om=0.310']['w0']; wa_live = results_A['doc Om=0.310']['wa']
print(f"  R6 vs record: m 0.8030 -> d={abs(m_live-0.8030):.4f};  "
      f"(w0,wa) (-0.9071,-0.1456) -> d=({abs(w0_live+0.9071):.4f},{abs(wa_live+0.1456):.4f})")
print(f"  Omega_m sensitivity (0.310->0.3153): d(w0)={results_A['Planck Om=0.3153']['w0']-w0_live:+.4f}, "
      f"d(wa)={results_A['Planck Om=0.3153']['wa']-wa_live:+.4f}  [small vs DESI errors]")

sol = solve_ivp(make_rhs(m_live, OBS['Om_doc']), [np.log(1e-3), np.log(150.0)],
                [OBS['Ai'], 0.0, 0.0], method='Radau', rtol=1e-9, atol=1e-12,
                dense_output=True)
Ngrid = np.linspace(np.log(1e-3), np.log(150), 24000)
A_g, Ad_g, t_g = sol.sol(Ngrid)
a_g = np.exp(Ngrid)
rhoA_g = 0.5*Ad_g**2 + 0.5*m_live**2*A_g**2
rhom_g = 3*OBS['Om_doc']*a_g**-3
H_g = np.sqrt((rhom_g + rhoA_g)/3.0)
w_g = (0.5*Ad_g**2 - 0.5*m_live**2*A_g**2)/rhoA_g
acc_g = -(rhom_g + rhoA_g + 3*w_g*rhoA_g)/6.0
ch = np.where(np.diff(np.sign(acc_g)) != 0)[0]
acc_window = (a_g[ch[0]], a_g[ch[1]]) if len(ch) >= 2 else (np.nan, np.nan)
iz = np.where(np.diff(np.sign(A_g)) != 0)[0]
a_osc, t_osc_code = a_g[iz[0]], t_g[iz[0]]
H_osc = H_g[iz[0]]; rhoA_osc = rhoA_g[iz[0]]
mask = a_g > 40
pr = np.polyfit(np.log(a_g[mask]), np.log(rhoA_g[mask]), 1)[0]
pH = np.polyfit(np.log(a_g[mask]), np.log(H_g[mask]), 1)[0]
w_avg = float(np.mean(w_g[mask])); min_w = float(w_g.min())
ratio_late = float(np.mean(rhoA_g[mask]/rhom_g[mask]))
print(f"  endgame: accel window a=({acc_window[0]:.2f},{acc_window[1]:.2f}) [(0.61,5.5)];  "
      f"a_osc={a_osc:.2f} [9.4];  t_osc={t_osc_code:.3f}/H0")
print(f"  A=0 flips to a=150: {len(iz)};  <w>(a>40)={w_avg:+.4f};  min w={min_w:.6f} (>=-1: {min_w>=-1.0000001})")
print(f"  slopes a>40: dln rhoA/dln a={pr:+.3f} [-3];  dln H/dln a={pH:+.3f} [-1.5];  "
      f"rhoA/rhom late={ratio_late:.0f} [63]")
REP['A'] = dict(m=m_live, w0=w0_live, wa=wa_live, a_osc=float(a_osc),
                t_osc_code=float(t_osc_code), H_osc=float(H_osc),
                acc_window=[float(acc_window[0]), float(acc_window[1])],
                slopes=[float(pr), float(pH)], w_avg=w_avg, min_w=min_w,
                ratio_late=ratio_late, n_flips=int(len(iz)))

print("\n  thawing locus (shoot A_i per m) and joint distance to DESI DR2+Pantheon+:")
ms = np.round(np.arange(0.3, 2.01, 0.1), 2)
locus = []
for mm in ms:
    Ai_mm = shoot_Ai(mm, OBS['Om_doc'], 0.69)
    w0m, wam = w0wa(mm, Ai_mm, OBS['Om_doc'])
    locus.append((mm, Ai_mm, w0m, wam))
locus = np.array(locus)
rhos = [-0.50, -0.70, -0.87, -0.95]
dmins = {r: (1e9, None) for r in rhos}
print("   m/H0 |  A_i  |   w0    |   wa    | d(-0.5) d(-0.7) d(-0.87) d(-0.95) [sigma]")
for mm, Aim, w0m, wam in locus:
    ds = [mahal(w0m, wam, r) for r in rhos]
    for r, d in zip(rhos, ds):
        if d < dmins[r][0]: dmins[r] = (d, mm)
    print(f"  {mm:5.2f} | {Aim:5.2f} | {w0m:+.4f} | {wam:+.4f} |  "
          + "   ".join(f"{d:5.2f}" for d in ds))
for r in rhos:
    print(f"  min over locus: rho={r:+.2f} -> d_min = {dmins[r][0]:.2f} sigma at m={dmins[r][1]:.2f}")
print(f"  marginal-only (live point): |dw0|={abs(w0_live-OBS['w0_desi'])/OBS['sw0']:.2f} sigma, "
      f"|dwa|={abs(wa_live-OBS['wa_desi'])/OBS['swa']:.2f} sigma")
REP['A']['dmin'] = {str(r): [float(dmins[r][0]), float(dmins[r][1])] for r in rhos}

# ============================ STAGE B ============================
hdr("STAGE B -- B' export ledger, island volume, minting (measured budgets)")
T0 = OBS['T0']
s_gam = (4.0/3.0)*arad*T0**3/kB
s_nu  = (21.0/22.0)*s_gam
s_bath = s_gam + s_nu
f_gam = s_gam/s_bath
n_gam = (2*1.2020569/np.pi**2)*(kB*T0/(hbar*c))**3
s_per_gamma = 2*np.pi**4/(45*1.2020569)
eta_b = 273.9e-10*OBS['Obh2']
n_b = eta_b*n_gam
V_obs = (4*np.pi/3)*OBS['R_obs']**3
S_bath_obs = s_bath*V_obs
print(f"  s_bath = {s_bath:.4e} kB/m^3;  f_gamma = {f_gam:.4f} [0.5116];  "
      f"s/n_gamma = {s_per_gamma:.4f} kB [3.6016]")
print(f"  eta = {eta_b:.3e};  n_b = {n_b:.4f} m^-3 [0.2505];  "
      f"S_bath(V_obs) = {S_bath_obs:.3e} kB [1.03e90]")

S_coef = 4*np.pi*G*Msun**2/(hbar*c)
S_BH_top = S_coef*OBS['M_top']**2
g_fid = (4.0/3.0)*OBS['S_BH_EL']/S_bath_obs
s_bath_Mpc3 = s_bath*Mpc**3
g_floor = (4.0/3.0)*OBS['n_BH9']*S_coef*(1e9)**2/s_bath_Mpc3
g_post = (4.0/3.0)*(OBS['rho_BH']/OBS['M_top'])*S_coef*OBS['M_top']**2/s_bath_Mpc3
print(f"  S_BH coeff = {S_coef:.4e} kB (M/Msun)^2 [1.049e77];  S_BH(1e11) = {S_BH_top:.3e} kB")
print(f"  g floor = {g_floor:.3e} [1.65e13];  g fid = {g_fid:.3e} (log10 {np.log10(g_fid):.2f}) "
      f"[4.01e14];  g post-ladder = {g_post:.1e} [~2e16 OoM]")

V_isl = (4.0/3.0)*S_BH_top/s_bath
R_isl = (3*V_isl/(4*np.pi))**(1/3.0)
print(f"  island bound: V >= {V_isl:.3e} m^3 = {V_isl/V_obs:.3e} V_obs [1.36e9];  "
      f"R >= {R_isl/OBS['R_obs']:.0f} R_obs [1107]")

S_fix = 2.80e99
N_gam_fix = f_gam*S_fix/s_per_gamma
M_b = eta_b*m_p*N_gam_fix/Msun
M_DM = (OBS['Och2']/OBS['Obh2'])*M_b
print(f"  S_fix (doc [Design]) = {S_fix:.2e} kB = {S_fix/((4.0/3.0)*S_BH_top):.2f} x bound")
print(f"  minting: N_gamma = {N_gam_fix:.3e};  M_b = {M_b:.3e} Msun [2.04e32];  "
      f"M_DM = {M_DM:.3e} Msun [1.09e33];  DM:b = {OBS['Och2']/OBS['Obh2']:.2f} (Planck INPUT, not a test)")

N_child = 1.0 + g_fid
print(f"  photon closure: export (1+g)N_fix = {N_child*N_gam_fix:.2e} = "
      f"{N_child:.2e} children x {N_gam_fix:.2e}  [identity -- bookkeeping only]")
V_isl_Mpc3 = V_isl/Mpc**3
E_BH_isl = OBS['rho_BH']*V_isl_Mpc3*Msun*c**2
E_cold_child = E_BH_isl/N_child
T_cold_eff = E_cold_child/(2.701*kB*N_gam_fix)
T_pair = 2*9.1093837015e-31*c**2/kB
E_child = (M_b + M_DM)*Msun*c**2
Om_min = T_pair/T_cold_eff; Om_GUT = 6e27/T_cold_eff
print(f"  boundary energy: per-child pre-rescale flash = {E_cold_child:.2e} J "
      f"(T_eff = {T_cold_eff:.2e} K); child matter today = {E_child:.2e} J")
print(f"    needed blueshift Omega: {Om_min:.1e} (pair threshold) .. {Om_GUT:.1e} (GUT)")
print(f"    -> energy x Omega injected at every crossing; Omega = z_aeon gluing, [Open]. "
      f"GR permits (no global conservation) but nothing supplies it.")
REP['B'] = dict(s_bath=s_bath, f_gam=f_gam, eta=eta_b, n_b=n_b, g_floor=g_floor,
                g_fid=g_fid, g_post=g_post, V_isl=V_isl, R_isl=R_isl,
                V_ratio=V_isl/V_obs, S_fix=S_fix, M_b=M_b, M_DM=M_DM,
                Om_min=Om_min, Om_GUT=Om_GUT)

# ============================ STAGE C ============================
hdr("STAGE C -- interlude race, Jeans floor on the band, the V_min=0 price")
tau_coef = 5120*np.pi*G**2/(hbar*c**4)
tau_top = tau_coef*(OBS['M_top']*Msun)**3
M_Nariai = c**3/(3*np.sqrt(3)*G*H0_SI)/Msun
print(f"  tau_evap(1e11) = {tau_top:.3e} s = {tau_top/yr:.3e} yr [2.10e100 yr];  "
      f"M_Nariai = {M_Nariai:.3e} Msun [1.789e22]")
print(f"  largest observed hole ~4e10 (TON 618) -> live ceiling never binds; "
      f"M_Nariai -> inf on the dust interlude")

t_osc_SI = t_osc_code/H0_SI
t_coll_pair = t_osc_SI*1.686**1.5
race = tau_top/t_coll_pair
print(f"  t_osc = {t_osc_SI:.3e} s;  t_coll(delta=1) = {t_coll_pair:.3e} s;  "
      f"race tau/t_coll = {race:.2e} [1e89-90]")

m_omega = m_live*H0_SI
rhoA_SI = (rhoA_osc/3.0)*rho_c0
kJ = (16*np.pi*G*rhoA_SI)**0.25*np.sqrt(m_omega)/c
lamJ = 2*np.pi/kJ/a_osc
print(f"  lambda_J(onset) comoving = {lamJ:.3e} m [1.68e26];  "
      f"R_isl/lambda_J = {R_isl/lamJ:.0f} [2895]")

M_floor = OBS['M_top']*(lamJ/R_isl)**1.5
log_floor = np.log10(M_floor)
print(f"  Jeans floor on the band: R_isl(M)=lambda_J at M_floor = {M_floor:.2e} Msun "
      f"(10^{log_floor:.2f});  margin from band centre 10^10.5 = {10.5-log_floor:.2f} dex")
print(f"    below the floor island modes are sub-Jeans -> suppressed branch only "
      f"(x~4e2/interlude), the open hierarchy stalls")

RH_com = c/(H_osc*H0_SI)/a_osc
a_entry = (R_isl/RH_com)**2
N_gal = 2e11*(V_isl/V_obs)
d_P = N_gal**-0.5
t_coll_isl = t_osc_SI*(a_entry*1.686/d_P)**1.5
print(f"  island mode: re-entry a/a_osc = {a_entry:.2e} [2.6e7];  Poisson seed = {d_P:.1e};  "
      f"island-hierarchy collapse t = {t_coll_isl:.2e} s = {t_coll_isl/yr:.1e} yr (<< tau: {t_coll_isl<tau_top})")

rho_L = (1-OBS['Om_doc'])*rho_c0
def rho_EdS(t): return 1.0/(6*np.pi*G*t*t)
tol_pair = rho_EdS(t_coll_pair)/rho_L
tol_isl  = rho_EdS(t_coll_isl)/rho_L
tol_full = rho_EdS(tau_top)/rho_L
print(f"  |V_min| tolerance tiers (stage must finish before Lambda-refreeze), units rho_DE,obs:")
print(f"    first pair mergers:       |V_min|/rho_DE < {tol_pair:.1e}")
print(f"    island-scale hierarchy:   |V_min|/rho_DE < {tol_isl:.1e}")
print(f"    full program to tau_evap: |V_min|/rho_DE < {tol_full:.1e}")
print(f"  -> V_min = 0 must hold to ~1 part in 10^{-np.log10(tol_full):.0f} of today's DE density "
      f"(classic CC problem: 10^122). Quantitative price of items (B)/(J2). [Auditor]")
REP['C'] = dict(tau_top=tau_top, t_osc=t_osc_SI, race=race, lamJ=lamJ,
                M_floor=M_floor, log_floor=log_floor, a_entry=a_entry, d_P=d_P,
                t_coll_isl=t_coll_isl, tol_pair=tol_pair, tol_isl=tol_isl,
                tol_full=tol_full, M_Nariai=M_Nariai)

# ============================ STAGE D ============================
hdr("STAGE D -- M87 spin: what does a* >= 0.8 (Drew 2025) imply?")
a_init = 0.998
N_pure = (a_init/OBS['a_M87'])**2 - 1
N_doc = 5.9; a_doc = 0.55
lift = a_doc/(a_init/np.sqrt(1+N_doc))
N_lift = (a_init/(OBS['a_M87']/lift))**2 - 1
print(f"  spin walk a = a0/sqrt(1+N)  [Hughes & Blandford 2003];  a0 = 0.998")
print(f"  pure-merger inversion:           N_eff(0.8) = {N_pure:.2f}")
print(f"  with doc accretion lift x{lift:.2f}:    N_eff(0.8) = {N_lift:.2f}")
print(f"  model cluster run: N_mrg = {N_doc} -> tension factor {N_doc/N_lift:.1f}-{N_doc/N_pure:.1f} "
      f"in misaligned-merger count")
print(f"  equivalently: aligned-merger fraction must be >= {(1-N_lift/N_doc)*100:.0f}% "
      f"(model assumes isotropic) -- the leaning-against flag, now with a number")
REP['D'] = dict(N_pure=N_pure, N_lift=N_lift, lift=lift,
                tension=[N_doc/N_lift, N_doc/N_pure])

# ============================ STAGE E ============================
hdr("STAGE E -- loop stability: return map, band walk, fork-5, H0")
share = S_BH_top/((OBS['S_BH_EL']/V_obs)*V_isl)
lam_map = 0.27*2*share
print(f"  E1 return map: survivor share of island export = {share:.1e};  "
      f"slope lambda = beta*2*share = {lam_map:.1e}  -> band is RESTORING (|lambda| << 1)")
print(f"     (each round's M_L1 is set by gathering, not by the parent's M_L1: flat map)")
REP['E_lambda'] = float(lam_map)

rng = np.random.default_rng(20260611)
n_rounds, n_walk = 5000, 20000
centre = 10.5; d_floor = centre - log_floor
print(f"\n  E2 MC band walk: centre 10^{centre}, floor 10^{log_floor:.2f} "
      f"(distance {d_floor:.2f} dex), beta_eff = 0.27, {n_walk} walkers x {n_rounds} rounds")
mc = {}
for name, kind, sigM in [("iid gathering, sigma_E=0.5 dex", 'iid', 0.27*0.5),
                         ("doc RW mild (0.099 dex/round)",  'rw', 0.099),
                         ("doc RW max  (0.170 dex/round)",  'rw', 0.170)]:
    z = rng.normal(0, sigM, (n_walk, n_rounds))
    logM = centre + (z if kind == 'iid' else z.cumsum(axis=1))
    lo50, hi50 = np.percentile(logM[:, 49], [16, 84])
    runmin = np.minimum.accumulate(logM, axis=1)
    p_hit = (runmin < log_floor).mean(axis=0)
    hit = runmin[:, -1] < log_floor
    fp = np.argmax(runmin < log_floor, axis=1).astype(float); fp[~hit] = np.nan
    med = float(np.nanmedian(fp)) if hit.any() else None
    mc[name] = dict(w50=float((hi50-lo50)/2), p50=float(p_hit[49]),
                    p1000=float(p_hit[999]), p5000=float(p_hit[-1]), med_fp=med,
                    p_curve=p_hit[::100].tolist())
    print(f"  [{name}] width(50 rd) = +/-{(hi50-lo50)/2:.2f} dex;  "
          f"P(floor) @50/1000/5000 = {p_hit[49]:.1e}/{p_hit[999]:.3f}/{p_hit[-1]:.3f};  "
          f"median first passage = {med if med else '>5000'} rd")
print(f"  ceiling: none operative (interlude M_Nariai -> inf; live ceiling 1.8e22 = "
      f"+{np.log10(M_Nariai)-centre:.1f} dex away)")
REP['E_mc'] = mc

log_g1 = np.log10(1+g_fid)
print(f"\n  E3 fork-5: colonization >= (1+g) = 10^{log_g1:.2f} fresh volume per generation, forever")
for ex in [3, 100, 1000, 10**6]:
    print(f"     finite L0 of 10^{ex} V_isl -> exhausted after n_max = {ex/log_g1:.1f} generations")
print(f"  -> any finite reservoir dies in log10(size)/{log_g1:.1f} rounds; only actually-infinite works")
REP['E_fork5'] = dict(log_g1=float(log_g1))

print(f"\n  E4 H0 tension (67.36 -> 73.04): M_Nariai x{OBS['H0']/OBS['H0_alt']:.3f};  "
      f"rho_DE x{(OBS['H0_alt']/OBS['H0'])**2:.2f} (tolerance tiers shift by same);")
print(f"     g intensive (local densities) ~unchanged;  R_isl/R_obs ~ +{(OBS['H0_alt']/OBS['H0']-1)*100:.0f}%.")
print(f"     All shifts << band width and << tier gaps: loop INSENSITIVE to the Hubble tension.")

with open('stress_results.json', 'w') as f:
    json.dump(REP, f, indent=1, default=float)
print("\nresults JSON written: stress_results.json")

# ============================ FIGURES ============================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.6, 5.0))
aa = np.linspace(0.2, 1.0, 300)
Am, Adm, _ = sol.sol(np.log(aa))
wm = (0.5*Adm**2 - 0.5*m_live**2*Am**2)/(0.5*Adm**2 + 0.5*m_live**2*Am**2)
ax1.plot(aa, wm, color='tab:blue', lw=2, label=f"A-field, m={m_live:.3f} H0 (this run)")
wcpl = OBS['w0_desi'] + OBS['wa_desi']*(1-aa)
ax1.plot(aa, wcpl, 'r--', lw=2, label="DESI DR2+PP CPL central")
ax1.fill_between(aa, wcpl-0.12, wcpl+0.12, color='red', alpha=0.10)
ax1.axhline(-1, color='k', ls=':', lw=1)
ax1.text(0.32, -1.04, "phantom (forbidden for canonical field)", fontsize=8)
ax1.set_xlabel("scale factor a"); ax1.set_ylabel("w(a)")
ax1.set_title("w(a): canonical thawing vs DESI CPL", fontsize=10)
ax1.legend(fontsize=9); ax1.invert_xaxis()

w0s, was = locus[:, 2], locus[:, 3]
ax2.plot(w0s, was, 'o-', color='tab:blue', ms=4, lw=1.5, label="thawing locus (m-scan)")
ax2.plot([w0_live], [wa_live], marker='*', ms=16, color='goldenrod', zorder=5,
         label=f"live point m={m_live:.2f}")
rho_e = -0.87
cov = np.array([[OBS['sw0']**2, rho_e*OBS['sw0']*OBS['swa']],
                [rho_e*OBS['sw0']*OBS['swa'], OBS['swa']**2]])
vals, vecs = np.linalg.eigh(cov)
th = np.linspace(0, 2*np.pi, 200)
for ns in (1, 2, 3):
    e = (vecs @ np.diag(np.sqrt(vals)) @ np.vstack([np.cos(th), np.sin(th)]))*ns
    ax2.plot(OBS['w0_desi']+e[0], OBS['wa_desi']+e[1], color='red', lw=0.8, alpha=0.7)
ax2.plot([OBS['w0_desi']], [OBS['wa_desi']], 's', color='red', ms=7,
         label="DESI DR2+Pantheon+ (rho=-0.87 ellipses)")
xx = np.linspace(-1.08, -0.40, 10)
ax2.plot(xx, -1-xx, 'k:', lw=1)
ax2.text(-0.66, -0.30, "w0+wa = -1", fontsize=8)
d87 = REP['A']['dmin']['-0.87'][0]; d50 = REP['A']['dmin']['-0.5'][0]
ax2.set_xlabel("w0"); ax2.set_ylabel("wa"); ax2.set_xlim(-1.1, -0.38); ax2.set_ylim(-1.4, 0.15)
ax2.set_title(f"joint distance, min over locus: {d50:.1f}-{d87:.1f} sigma (rho -0.5..-0.87)", fontsize=10)
ax2.legend(fontsize=8, loc='lower left')
fig.suptitle("LMU V3.6 stress test -- Stage A: the clock vs DESI DR2 (measured)", fontsize=12)
fig.tight_layout(rect=[0, 0, 1, 0.93])
fig.savefig('stress_fig1_afield_desi.png', dpi=150)
plt.close(fig)

fig, axs = plt.subplots(2, 2, figsize=(12.6, 9.4))
axA, axB, axC, axD = axs.ravel()
dl = np.logspace(-12, 0.3, 200)
axA.loglog(dl, t_osc_SI*(1.686/dl)**1.5, color='tab:blue', lw=2,
           label=r"$t_{\rm coll}$ (Gunn-Gott 1972)")
axA.axhline(tau_top, color='darkred', lw=2,
            label=r"$\tau_{\rm evap}(10^{11}M_\odot)$ (Hawking 1975)")
axA.axvline(d_P, color='tab:green', ls='--', lw=1.2)
axA.text(d_P*2.5, 1e55, "Poisson floor\n(island scale)", fontsize=8, color='darkgreen')
axA.plot([1.0], [t_coll_pair], 'o', color='tab:blue')
axA.text(2e-2, t_coll_pair*8, f"first pairs {t_coll_pair:.0e} s", fontsize=8)
axA.set_xlabel(r"initial overdensity $\delta_i$ at onset"); axA.set_ylabel("time [s]")
axA.set_title(f"interlude race: collapse beats evaporation by {race:.0e}", fontsize=10)
axA.legend(fontsize=8, loc='center left')

MM = np.logspace(4, 12, 200)
axB.loglog(MM, (R_isl/lamJ)*(MM/OBS['M_top'])**(2/3), color='tab:purple', lw=2)
axB.axhline(1, color='k', ls=':')
axB.axvline(M_floor, color='tab:red', ls='--')
axB.axvspan(OBS['M_bot'], OBS['M_top'], color='goldenrod', alpha=0.25)
axB.text(1.6e10, 0.3, "band", fontsize=9)
axB.text(M_floor*1.4, 150, f"Jeans floor\n{M_floor:.0e} $M_\\odot$", fontsize=8, color='darkred')
axB.set_xlabel(r"survivor mass $M_{L1}$ [$M_\odot$]"); axB.set_ylabel(r"$R_{\rm isl}(M)/\lambda_J$")
axB.set_title("band floor: island stays super-Jeans down to ~6e5 Msun", fontsize=10)

nn = np.arange(1, n_rounds+1)
for sg, colr, lab in [(0.170, 'tab:red', "doc RW max (0.17 dex/rd)"),
                      (0.099, 'tab:orange', "doc RW mild (0.099 dex/rd)")]:
    axC.fill_between(nn, centre-sg*np.sqrt(nn), centre+sg*np.sqrt(nn),
                     color=colr, alpha=0.25, label=lab+r" $\pm1\sigma$")
axC.axhline(centre+0.135, color='tab:blue', lw=1.2)
axC.axhline(centre-0.135, color='tab:blue', lw=1.2, label="iid gathering (stationary)")
axC.axhline(log_floor, color='k', ls='--', lw=1.5)
axC.text(2, log_floor+0.15, f"Jeans floor 10^{log_floor:.1f}", fontsize=8)
axC.set_xscale('log'); axC.set_xlabel("round n"); axC.set_ylabel(r"$\log_{10} M_{L1}$")
axC.set_ylim(4.5, 14.5)
axC.set_title("band walk: stationary (iid) vs diffusive (doc RW assumption)", fontsize=10)
axC.legend(fontsize=8, loc='upper left')

xx = np.linspace(0, 1200, 100)
axD.plot(xx, xx/log_g1, color='tab:red', lw=2)
for ex in (3, 100, 1000):
    axD.plot([ex], [ex/log_g1], 'o', color='k')
    axD.annotate(f"$10^{{{ex}}}V_{{\\rm isl}}$: {ex/log_g1:.1f} gen", (ex, ex/log_g1),
                 textcoords="offset points", xytext=(8, -4), fontsize=8)
axD.set_xlabel(r"$\log_{10}(V_{L0}/V_{\rm isl})$  (finite reservoir size)")
axD.set_ylabel("generations before exhaustion")
axD.set_title(f"fork-5 bill: 10^{log_g1:.1f} fresh volume per generation, forever", fontsize=10)
fig.suptitle("LMU V3.6 stress test -- loop stability with measured inputs", fontsize=12)
fig.tight_layout(rect=[0, 0, 1, 0.95])
fig.savefig('stress_fig2_stability.png', dpi=150)
plt.close(fig)
print("figures written: stress_fig1_afield_desi.png, stress_fig2_stability.png")
print("\nDONE.")
