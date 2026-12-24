#!/usr/bin/env python3
# DR-Vmin addendum: the fourth runner -- spatial curvature Omega_k (a^-2)
# Race: matter a^-3 | curvature a^-2 | V_min a^0  (shear a^-6 dies first, expanding)
# Owners: FRW curvature (Friedmann 1922); growth freeze in curvature domination
# (Peebles 1980); flatness<->e-folds (Guth 1981). Editor pass for Pitarn, 2026-06-11.
import numpy as np
from scipy.integrate import solve_ivp

t_osc=2.561e18; a_osc=9.38; D=0.93*63          # late dust coefficient (code, a=1 anchor)
tau=6.618e107; yr=3.15576e7
# stage scale factors (V_min=0 branch)
a_pair=a_osc*(5.6e18/t_osc)**(2/3.0)
a_isl=a_osc*2.59e7*1.686/6.07e-11               # = a at island-hierarchy collapse
a_full=a_osc*(tau/t_osc)**(2/3.0)
print("Omega_k ceiling per stage (closed: turnaround; open: growth freeze) ~ D/(3a):")
for lab,a in [("first pair mergers ",a_pair),("island hierarchy   ",a_isl),
              ("full program (tau) ",a_full)]:
    print(f"  {lab}: a = {a:.2e}  ->  |Omega_k| < {D/(3*a):.2e}")
N_ef=0.5*np.log((D/(3*a_full))**-1)
print(f"  eternity-grade flatness from O(1): needs ~{N_ef:.0f} e-folds of flattening per aeon (Guth 1981 scaling)")
# numeric check: closed curvature at the observational bound crashes the interlude
Ok=-1e-3
def rhs(t,y):
    a,v=y
    rho=D/a**3
    return [v,-a*rho/6.0 + 0.0]                  # dust: addot/a = -rho/6 (curv. in IC)
a0=a_osc; H0sq=D/a0**3/3.0 + Ok/a0**2            # H^2 with curvature term
y0=[a0,a0*np.sqrt(H0sq)]
turn=lambda t,y:y[1]; turn.terminal=True; turn.direction=-1
s=solve_ivp(rhs,[0,1e7],y0,method='Radau',rtol=1e-10,atol=1e-13,events=[turn])
# NOTE: curvature enters Friedmann, not Raychaudhuri-for-dust; for dust+curvature,
# addot/a = -rho/6 exactly, curvature carried by the initial v. (FRW identity)
if len(s.t_events[0]):
    t_turn=(s.t_events[0][0])/  (1.0)            # code time from onset
    t_SI=t_turn*(t_osc/  ( (2/3.0)/np.sqrt(D/a_osc**3/3.0) ))  # calibrate code->s via t_osc
    a_turn=s.y_events[0][0][0]
    a_turn_an=D/(3*abs(Ok))
    print(f"\nclosed |Omega_k|=1e-3 (today's bound): turnaround a = {a_turn:.3e} "
          f"(analytic {a_turn_an:.3e})")
    t_yr=t_osc*( (a_turn/a_osc)**1.5 )/yr
    print(f"  crunch clock ~ {t_yr:.1e} yr  -- vs island hierarchy 5.0e37 yr, tau 2.1e100 yr")
print("\nbranch notes: +eps dS e-folds re-flatten curvature automatically (self-curing);")
print("-eps: closed adds to turnaround budget, open delays it (minor); V_min=0 branch")
print("must ASSERT per-aeon flatness -> new entry in B3' re-init list (item I).")
