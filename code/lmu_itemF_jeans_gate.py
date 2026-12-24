#!/usr/bin/env python3
"""
LMU V3.5 -- Open item (F): the A-dust Jeans gate, p(m)
======================================================
R6 recomputation. Single reproducible pipeline:
  Part 1  live background run (m = 0.8030 H0, A_i = 2.70 M_p) + onset
  Part 2  Jeans scale at onset; island-scale verdict; interlude evolution
  Part 3  scan p(m) over m/H0 in [0.10, 2.0]
  Part 4  pin m_crit (two definitions) + Poisson seed floor + HBG-2000 validation
  Part 5  figure: interlude scales + gate map  -> lmu_itemF_jeans_gate.png

Physics owners (attribution, R7):
  - Oscillating scalar field averages to dust:  Turner 1983, PRD 28, 1243
  - Scalar-field Jeans scale:                   Khlopov, Malomed & Zeldovich 1985, MNRAS 215, 575
  - k_J = (16 pi G rho)^{1/4} sqrt(m)/c, comoving k_J ~ a^{1/4}:
                                                Hu, Barkana & Gruzinov 2000, PRL 85, 1158
  - Mixed-component growth exponent p(f):       standard linear theory (Peebles 1980)
  - Spherical-collapse threshold 1.686:         Gunn & Gott 1972, ApJ 176, 1
  - Slow-roll e-fold count N ~ A_i^2/4:         chaotic inflation (Linde 1983)
  - Poisson seeds from discrete sources:        Afshordi, McDonald & Spergel 2003 (analog)
Application of these owned results to the LMU interlude A-dust: hybrid
(framework question: Pitarn; execution on owned formulas).

Live inputs (LMU V3.5 Part II, Run 2): V = (1/2) m^2 A^2, m = 0.8030 H0,
A_i = 2.70 M_p, Omega_m0 = 0.31, Omega_DE0 = 0.69.
Units inside ODEs: 8*pi*G = 1, H0 = 1, M_p = reduced Planck mass.

ODE formulation (tooling lesson, R4 log): integrate y = [A, dA/dt, t] in
N = ln(a) with H from the explicit Friedmann constraint. The v = A'(N)
formulation has a 0/0 at kinetic domination (v^2 -> 6); the dA/dt form does
not. Zero-crossing events must be terminal=True or the integrator runs to
overflow during the deep oscillation phase.

Runtime: ~3-5 min total (Radau, rtol 1e-8).
Stages: run `python3 lmu_itemF_jeans_gate.py --stage all` (default) or
1..5 separately; stages cache state in .npz/.npy so they can be re-run
independently (1: live background, 2: Jeans gate live, 3: m-scan,
4: m_crit + Poisson + HBG validation, 5: figure).
"""
import argparse
import numpy as np
from scipy.integrate import solve_ivp

ap = argparse.ArgumentParser()
ap.add_argument('--stage', default='all', choices=['all','1','2','3','4','5'])
STAGE = ap.parse_args().stage
def want(s): return STAGE in ('all', s)

# ---------------- constants ----------------
H0_SI  = 67.4*1000/3.0857e22          # s^-1 (Planck 2018, h = 0.674, consistent with Omega_m = 0.31)
c_SI   = 2.998e8
G_SI   = 6.674e-11
rho_c0 = 3*H0_SI**2/(8*np.pi*G_SI)    # kg m^-3
R_obs  = 4.40e26                      # m, comoving observable radius today (record value)
R_isl  = 1107*R_obs                   # m, island comoving lower bound (V3.5, cross-boundary section)
tau_s  = 6.6e107                      # s, L1 evaporation deadline (= 2.1e100 yr)
OM, ODE_T = 0.31, 0.69
rho_m0 = 3*OM                         # rho_c0 = 3 in these units
M_LIVE, AI_LIVE = 0.8030, 2.70

def make_rhs(m):
    """KG + Friedmann in N = ln a; y = [A, dA/dt, t]."""
    def rhs(N, y):
        A, Ad, t = y
        H = np.sqrt((rho_m0*np.exp(-3*N) + 0.5*Ad*Ad + 0.5*m*m*A*A)/3.0)
        return [Ad/H, (-3*H*Ad - m*m*A)/H, 1.0/H]
    return rhs

def onset(m, Ai, span=3000):
    """First zero-crossing of A (oscillation onset)."""
    rhs = make_rhs(m)
    ev = lambda N, y: y[0]; ev.direction = 0; ev.terminal = True
    s = solve_ivp(rhs, [np.log(1e-3), np.log(1e-3)+span], [Ai, 0.0, 0.0],
                  method='Radau', rtol=1e-8, atol=1e-11, events=[ev])
    if len(s.t_events[0]) == 0:
        return None
    Nz = s.t_events[0][0]; A, Ad, t = s.y_events[0][0]
    H = np.sqrt((rho_m0*np.exp(-3*Nz) + 0.5*Ad*Ad)/3.0)   # A = 0 exactly
    return dict(a=np.exp(Nz), t=t, H=H, rhoA=0.5*Ad*Ad)

def omega_de_a1(m, Ai):
    rhs = make_rhs(m)
    s = solve_ivp(rhs, [np.log(1e-3), 0.0], [Ai, 0.0, 0.0],
                  method='Radau', rtol=1e-8, atol=1e-11)
    A, Ad, _ = s.y[:, -1]
    H2 = (rho_m0 + 0.5*Ad*Ad + 0.5*m*m*A*A)/3.0
    return (0.5*Ad*Ad + 0.5*m*m*A*A)/(3*H2)

def shoot(m):
    """A_i giving Omega_DE(a=1) = 0.69."""
    lo, hi = 0.05, 2.035/m*1.5
    for _ in range(38):
        mid = 0.5*(lo+hi)
        if omega_de_a1(m, mid) > ODE_T: hi = mid
        else: lo = mid
    return 0.5*(lo+hi)

def jeans_comoving(m, rhoA_units, a):
    """lambda_J comoving (a0 = 1), SI metres. HBG 2000 Eq.-level formula."""
    m_omega = m*H0_SI
    rhoA_SI = (rhoA_units/3.0)*rho_c0
    kJ = (16*np.pi*G_SI*rhoA_SI)**0.25*np.sqrt(m_omega)/c_SI
    return 2*np.pi/kJ/a

# ================= Part 1: live background =================
if want('1'):
  print("="*72)
  print("Part 1 -- live background, m = 0.8030 H0, A_i = 2.70 M_p")
  print("="*72)
  print(f"Omega_DE(a=1) = {omega_de_a1(M_LIVE, AI_LIVE):.3f}   [target 0.69]")
  r = onset(M_LIVE, AI_LIVE)
  t_osc_SI = r['t']/H0_SI
  print(f"onset: a_osc = {r['a']:.3f}, t_osc = {t_osc_SI:.3e} s, "
        f"H_osc = {r['H']:.4f} H0, m/H_osc = {M_LIVE/r['H']:.2f}, "
        f"rho_A(onset) = {r['rhoA']/3:.4f} rho_c0")

  # late-time cycle-averaged ratio and mixed-growth exponent
  rhs = make_rhs(M_LIVE)
  s = solve_ivp(rhs, [np.log(1e-3), np.log(150)], [AI_LIVE, 0.0, 0.0],
                method='Radau', rtol=1e-9, atol=1e-12, dense_output=True)
  Ng = np.linspace(np.log(40), np.log(150), 6000)
  A, Ad, _ = s.sol(Ng)
  rm = rho_m0*np.exp(-3*Ng)
  rhoA = 0.5*Ad*Ad + 0.5*M_LIVE**2*A*A
  ratio = np.mean(rhoA/rm)
  f = 1/(1+ratio); p = (-1+np.sqrt(1+24*f))/4
  print(f"late rho_A/rho_m (cycle-avg, a in 40-150) = {ratio:.1f}  [record 63]")
  print(f"f = {f:.4f}, p = {p:.4f}                      [record 0.016 / 0.044]")
  np.savez('s1_live.npz', a=r['a'], t=r['t'], H=r['H'], rhoA=r['rhoA'],
           ratio=ratio, f=f, p=p)

# ================= Part 2: Jeans gate, live model =================
if want('2') or want('4') or want('5'):
  d1 = np.load('s1_live.npz')
  r = dict(a=float(d1['a']), t=float(d1['t']), H=float(d1['H']), rhoA=float(d1['rhoA']))
  ratio, f, p = float(d1['ratio']), float(d1['f']), float(d1['p'])
  t_osc_SI = r['t']/H0_SI
  lamJ_com = jeans_comoving(M_LIVE, r['rhoA'], r['a'])
  RH_com = c_SI/(r['H']*H0_SI)/r['a']
  budget = (tau_s/t_osc_SI)**(2/3)            # a_tau/a_osc, EdS dust
  a_entry = (R_isl/RH_com)**2                  # island-mode horizon re-entry, in a/a_osc
  growth = budget/a_entry                      # delta ~ a after entry (super-Jeans, dust)
  dmin_live = 1.686/growth
if want('2'):
  print("\n" + "="*72)
  print("Part 2 -- Jeans scale at onset and over the interlude (live model)")
  print("="*72)
  print(f"lambda_J(onset) comoving = {lamJ_com:.3e} m  (= {lamJ_com/R_obs:.2f} R_obs)")
  print(f"R_H(onset)    comoving = {RH_com:.3e} m")
  print(f"R_isl / lambda_J = {R_isl/lamJ_com:.0f}   -> island scale is SUPER-Jeans at onset: A-dust CLUSTERS (p -> 1)")
  print(f"comoving lambda_J ~ a^-1/4: shrinks by /{budget**0.25:.2e} over the interlude "
        f"-> {lamJ_com/budget**0.25:.1e} m at tau")
  print(f"island mode: re-entry at a/a_osc = {a_entry:.2e}; interlude budget a_tau/a_osc = {budget:.2e}")
  print(f"growth after re-entry = x{growth:.2e}; minimum seed delta_min = {dmin_live:.1e}")
  print(f"[convention note: with the record t_osc = 1e18 s, budget = {(tau_s/1e18)**(2/3):.1e}, "
        f"growth = x{(tau_s/1e18)**(2/3)/a_entry:.1e} -- same order, same verdict]")
  print(f"scope correction: the recorded smooth-branch x4e2 (p = {p:.3f}) applies to SUB-Jeans scales,")
  print(f"  i.e. comoving lambda < {lamJ_com:.2e} m = {lamJ_com/R_obs:.2f} R_obs at onset (and shrinking).")

# ================= Part 3: scan over m =================
if want('3'):
  print("\n" + "="*72)
  print("Part 3 -- scan p(m): gate over the field mass")
  print("="*72)
  print(" m/H0 |  A_i  | N_sr(Ai^2/4) | a_osc     | t_osc[s] | lamJcom[m] | Risl/lamJ | re-entry | budget   | growth   | delta_min | GATE")
  rows = []
  for m in [0.10, 0.15, 0.20, 0.30, 0.50, M_LIVE, 1.0, 1.5, 2.0]:
    Ai = AI_LIVE if abs(m-M_LIVE) < 1e-6 else shoot(m)
    rr = onset(m, Ai)
    if rr is None:
        print(f"{m:5.3f} | no onset within span"); continue
    t_o = rr['t']/H0_SI
    ljc = jeans_comoving(m, rr['rhoA'], rr['a'])
    RHc = c_SI/(rr['H']*H0_SI)/rr['a']
    a_e = (R_isl/RHc)**2
    bud = (tau_s/t_o)**(2/3)
    gro = bud/a_e
    dmn = 1.686/gro
    gate = 'OPEN' if dmn < 1e-5 else ('MARGINAL' if dmn < 1.686 else 'CLOSED')
    rows.append((m, Ai, rr['a'], t_o, ljc, a_e, bud, gro, dmn))
    print(f"{m:5.3f} | {Ai:5.2f} | {Ai*Ai/4:8.1f}     | {rr['a']:.3e} | {t_o:.2e} | {ljc:.2e} | "
          f"{R_isl/ljc:.1e} | {a_e:.2e} | {bud:.2e} | x{gro:.1e} | {dmn:.0e} | {gate}")
  scan = np.array(rows)
  np.save('scan.npy', scan)

# ================= Part 4: pin m_crit; Poisson floor; HBG validation =================
if want('4'):
  print("\n" + "="*72)
  print("Part 4 -- critical mass, Poisson seed floor, formula validation")
  print("="*72)
  # HBG 2000 published check: k_J(a=1, m = 1e-22 eV, Omega_m h^2 = 0.12) = 66.5 /Mpc
  rho = 0.12*1.878e-26
  mw = 1e-22/6.582e-16
  kJ = (16*np.pi*G_SI*rho)**0.25*np.sqrt(mw)/c_SI*3.0857e22
  print(f"HBG-2000 check: k_J = {kJ:.1f} /Mpc   [published: 66.5 /Mpc]")

  def gate_growth(m):
      """Frozen-field A_i = 2.035/m (validated < 0.3% vs full shoot for m <= 0.2)."""
      rr = onset(m, 2.035/m)
      RHc = c_SI/(rr['H']*H0_SI)/rr['a']
      a_e = (R_isl/RHc)**2
      bud = (tau_s/(rr['t']/H0_SI))**(2/3)
      return bud/a_e

  lo, hi = 0.10, 0.15
  for _ in range(12):
      mid = 0.5*(lo+hi)
      if gate_growth(mid) > 1.0: hi = mid
      else: lo = mid
  m_reentry = 0.5*(lo+hi)
  print(f"m_crit (island modes re-enter at all, growth = 1):    {m_reentry:.3f} H0")

  Np = 1.36e9*2e11            # [estimate] galaxies per island volume
  dP = Np**-0.5
  print(f"Poisson seed floor on island scale [estimate]: delta ~ N^-1/2 = {dP:.1e}  (N ~ {Np:.0e})")
  lo, hi = m_reentry, 0.20
  for _ in range(12):
      mid = 0.5*(lo+hi)
      if gate_growth(mid) > 1.686/dP: hi = mid
      else: lo = mid
  m_poisson = 0.5*(lo+hi)
  print(f"m_crit (collapse from Poisson floor before tau):      {m_poisson:.3f} H0")
  print(f"live m = {M_LIVE}: growth x{growth:.1e} -> headroom above Poisson requirement x{growth*dP/1.686:.0e}")
  np.savez('s4_crit.npz', m_reentry=m_reentry, m_poisson=m_poisson, dP=dP)

# ================= Part 5: figure =================
if want('5'):
  scan = np.load('scan.npy')
  d4 = np.load('s4_crit.npz')
  m_reentry, m_poisson, dP = float(d4['m_reentry']), float(d4['m_poisson']), float(d4['dP'])
  import matplotlib
  matplotlib.use('Agg')
  import matplotlib.pyplot as plt

  fig, (axA, axB) = plt.subplots(1, 2, figsize=(13.2, 5.4))
  fig.suptitle("LMU V3.5 open item (F): the A-dust Jeans gate", fontsize=13)

  # --- Panel A: live interlude scales ---
  x = np.logspace(0, np.log10(budget), 400)        # a/a_osc
  lamJ = lamJ_com*x**-0.25
  RH   = RH_com*x**0.5
  axA.loglog(x, lamJ, color='tab:blue', lw=2, label=r"$\lambda_J^{\rm com}\propto a^{-1/4}$ (HBG 2000)")
  axA.loglog(x, RH,   color='tab:orange', lw=2, label=r"$R_H^{\rm com}\propto a^{1/2}$ (dust)")
  axA.axhline(R_isl, color='k', lw=1.4, ls='--')
  axA.axhline(R_obs, color='gray', lw=1.0, ls=':')
  axA.text(1e44, R_isl*2.5, r"$R_{\rm isl}=1107\,R_{\rm obs}$" + "\n" + r"$=2895\,\lambda_J$ at onset", fontsize=9)
  axA.text(1e51, R_obs*2.5, r"$R_{\rm obs}$", fontsize=9, color='gray')
  axA.fill_between(x, lamJ, R_isl*1e35, color='tab:green', alpha=0.08)
  axA.text(1e12, 1e33, "super-Jeans:\nA-dust clusters  (p → 1)", fontsize=9, color='darkgreen')
  axA.text(2.5e30, 3e12, "sub-Jeans: pressure-supported\n(smooth branch, p = 0.044)", fontsize=8, color='tab:blue')
  axA.axvline(a_entry, color='tab:red', lw=1.2, ls='-.')
  axA.text(a_entry*2.5, 3e18, f"island mode re-enters\n$a/a_{{\\rm osc}}=$ {a_entry:.1e}", fontsize=8, color='tab:red')
  a_coll = a_entry*1.686/dP
  axA.plot([a_coll], [R_isl], marker='*', ms=13, color='tab:red', zorder=5)
  axA.text(a_coll*3, R_isl*1e-3, "collapse from\nPoisson floor", fontsize=8, color='tab:red')
  axA.set_xlim(1, budget); axA.set_ylim(1e8, 1e36)
  axA.set_xlabel(r"$a/a_{\rm osc}$  (interlude, live model $m=0.803\,H_0$)")
  axA.set_ylabel("comoving length [m]")
  axA.legend(loc='lower right', fontsize=9)
  axA.set_title("Interlude scales: island is super-Jeans from onset", fontsize=10)

  # --- Panel B: gate map over m ---
  ms = scan[:, 0]; dmins = scan[:, 8]
  axB.loglog(ms, dmins, 'o-', color='tab:purple', lw=1.5, ms=5, label=r"$\delta_{\min}(m)$ required seed")
  axB.axhline(dP, color='tab:green', lw=1.4, ls='--')
  axB.text(0.9, dP*8, "Poisson seed floor [estimate]\n" + r"$\delta\sim N^{-1/2}=6.1\times10^{-11}$",
           fontsize=8, color='darkgreen')
  axB.axhline(1.686, color='k', lw=1.0, ls=':')
  axB.text(0.9, 4.5, r"$\delta_c=1.686$ (no seed suffices above)", fontsize=8)
  axB.axvspan(0.08, m_reentry, color='tab:red', alpha=0.18)
  axB.axvspan(m_reentry, m_poisson, color='tab:orange', alpha=0.18)
  axB.axvspan(m_poisson, 2.5, color='tab:green', alpha=0.10)
  axB.text(0.095, 1e10, "CLOSED\nhorizon exile\n(>100 e-folds of\nlate inflation;\ncontradicts the\nDESI-thaw fit)", fontsize=8, color='darkred')
  axB.text(0.32, 1e-25, "OPEN: island modes re-enter and collapse\nbefore the L1 evaporation deadline", fontsize=9, color='darkgreen')
  axB.plot([M_LIVE], [dmin_live], marker='*', ms=16, color='goldenrod', zorder=5)
  axB.text(M_LIVE*1.1, dmin_live*30, f"live model\n$m=0.803$, $\\delta_{{\\min}}=$ {dmin_live:.0e}", fontsize=8)
  axB.axvline(m_reentry, color='tab:red', lw=1.0, ls='-.')
  axB.axvline(m_poisson, color='tab:orange', lw=1.0, ls='-.')
  axB.text(m_reentry*0.98, 1e-48, f"$m_{{\\rm crit}}^{{\\rm re-entry}}=${m_reentry:.3f}", fontsize=8, rotation=90, ha='right')
  axB.text(m_poisson*1.02, 1e-48, f"$m_{{\\rm crit}}^{{\\rm Poisson}}=${m_poisson:.3f}", fontsize=8, rotation=90)
  axB.set_xlim(0.08, 2.5); axB.set_ylim(1e-56, 1e40)
  axB.set_xlabel(r"field mass $m/H_0$")
  axB.set_ylabel(r"minimum island-scale seed $\delta_{\min}$")
  axB.set_title("Gate map p(m): open for $m\\gtrsim0.14\\,H_0$", fontsize=10)
  axB.legend(loc='upper right', fontsize=8)

  fig.tight_layout(rect=[0, 0, 1, 0.95])
  fig.savefig('lmu_itemF_jeans_gate.png', dpi=160)
  print("\nfigure written: lmu_itemF_jeans_gate.png")
