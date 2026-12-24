#!/usr/bin/env python3
# Same wave, three floors: identical field, V_min = {0, +eps, -eps}, eps=1e-2
# Owners: KG+Friedmann (Friedmann 1922; Ratra-Peebles 1988); oscillation->dust
# damped by Hubble friction (Turner 1983). Editor pass for Pitarn, 2026-06-11.
import numpy as np
from scipy.integrate import solve_ivp
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt

OM=0.31; RHO_M0=3*OM; RDE=3*(1-OM); AI=2.70; m=0.805   # same field for all three
eps=1e-2
def rhs(t,y,Vmin):
    a,v,A,Ad=y; H=v/a
    K=0.5*Ad*Ad; V=0.5*m*m*A*A+Vmin
    rho=RHO_M0/a**3+K+V; p=K-V
    return [v,-a*(rho+3*p)/6.0,Ad,-3*H*Ad-m*m*A]
def run(Vmin):
    a0=1e-3; rho0=RHO_M0/a0**3+0.5*m*m*AI*AI+Vmin
    y0=[a0,a0*np.sqrt(rho0/3.0),AI,0.0]
    turn=lambda t,y,V=Vmin:y[1]; turn.terminal=True; turn.direction=-1
    s=solve_ivp(lambda t,y:rhs(t,y,Vmin),[0,80],y0,method='Radau',
                rtol=1e-9,atol=1e-12,events=[turn],dense_output=True)
    tend=s.t_events[0][0] if len(s.t_events[0]) else s.t[-1]
    tg=np.linspace(0.05,tend,6000)
    a,v,A,Ad=s.sol(tg)
    return dict(a=a,H=v/a,A=A,rhoA=0.5*Ad**2+0.5*m*m*A**2+Vmin,
                turn=(len(s.t_events[0])>0),aturn=(s.y_events[0][0][0] if len(s.t_events[0]) else None))

r0=run(0.0); rp=run(+eps*RDE); rm=run(-eps*RDE)
fig,(ax1,ax2)=plt.subplots(2,1,figsize=(10.5,8.0),sharex=True)
for r,colr,lab in [(r0,'k','V_min = 0  (merge L0 / Minkowski)'),
                   (rp,'tab:green','V_min = +1e-2 rho_DE (faint dS)'),
                   (rm,'tab:red','V_min = -1e-2 rho_DE (turnaround)')]:
    ax1.plot(r['a'],r['A'],color=colr,lw=1.4,alpha=0.85,label=lab)
ax1.set_xscale('log'); ax1.set_xlim(0.5,40); ax1.set_ylabel("A(a)  (the wave)")
ax1.set_title("top: the same damped wave while the floor is buried (field equation has no V_min);\n"
              "curves dephase only once V_min's budget share grows -- damping = Hubble friction (Turner 1983), not the BH (clock 1e100 yr)",fontsize=9)
ax1.legend(fontsize=8); ax1.axhline(0,color='gray',lw=0.5)

for r,colr in [(r0,'k'),(rp,'tab:green'),(rm,'tab:red')]:
    ax2.plot(r['a'],r['H'],color=colr,lw=1.6)
ax2.axhline(np.sqrt(eps*RDE/3.0),color='tab:green',ls=':',lw=1)
ax2.text(0.6,np.sqrt(eps*RDE/3.0)*1.25,"floor: H -> sqrt(V_min/3) = faint de Sitter",fontsize=8,color='darkgreen')
ax2.plot([rm['aturn']],[0],'x',color='tab:red',ms=9,mew=2)
ax2.text(rm['aturn']*0.55,0.03,f"turnaround a={rm['aturn']:.1f}\n(H hits 0, flips)",fontsize=8,color='darkred')
ax2.text(22,0.012,"H -> 0 (the L0 merge)",fontsize=8)
ax2.set_xscale('log'); ax2.set_yscale('log'); ax2.set_ylim(8e-3,30)
ax2.set_xlabel("scale factor a"); ax2.set_ylabel("H(a)  (the floor)")
ax2.set_title("bottom: only the FLOOR differs -- V_min enters Friedmann alone; the wave cannot certify the floor",fontsize=9)
fig.tight_layout()
fig.savefig('endgame_three_floors.png',dpi=150)
def dev_at(alo,ahi):
    msk=(r0['a']>alo)&(r0['a']<ahi)
    return np.max(np.abs(np.interp(r0['a'][msk],rp['a'],rp['A'])-r0['A'][msk]))
print(f"|A_plus - A_zero|: a<2: {dev_at(0.5,2):.1e}; a<5: {dev_at(0.5,5):.1e}; a<12: {dev_at(0.5,12):.1e}")
print("  -> identical while the floor is buried; dephasing appears only as V_min's")
print("     budget share grows (H-feedback) -- i.e. the wave reveals the floor only")
print("     when the endgame has already arrived.")
print(f"turnaround (minus): a = {rm['aturn']:.2f}; dS floor (plus): H_inf = {np.sqrt(eps*RDE/3.0):.4f} H0")
print("figure: endgame_three_floors.png")
