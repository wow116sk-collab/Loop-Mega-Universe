#!/usr/bin/env python3
"""
LMU -- L1 ZOO: ten zones unlike ours; does each one end in V=0 at L0?
R6 fresh. Draw per zone: {A_i, m(shot), V_min, Omega_k, M_L1}.
Owners: KG+Friedmann (Friedmann 1922; Ratra-Peebles 1988); Turner 1983
(oscillation->dust reduction, used for curvature zones); Hawking 1975
(tau ~ M^3); CDL 1980 + Witten 1981 + Ooguri-Vafa 2017 (cascade clock, 4b);
APS 2006 (bounce). Zoo design + execution: editor pass for Pitarn, 2026-06-11.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.integrate import quad
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt

OM=0.31; RHO_M0=3*OM; RDE=3*(1-OM); H0_SI=67.36e3/3.0856775814913673e22
yr=3.15576e7; D=RHO_M0*63.0
def rhsN(m,Vm):
    def f(N,y):
        A,Ad,t=y
        rho=RHO_M0*np.exp(-3*N)+0.5*Ad*Ad+0.5*m*m*A*A+Vm
        H=np.sqrt(rho/3.0)
        return [Ad/H,(-3*H*Ad-m*m*A)/H,1.0/H]
    return f
def om1(m,Ai,Vm):
    s=solve_ivp(rhsN(m,Vm),[np.log(1e-3),0],[Ai,0,0],method='Radau',rtol=1e-8,atol=1e-11)
    A,Ad,_=s.y[:,-1]; r=0.5*Ad*Ad+0.5*m*m*A*A+Vm
    return r/(RHO_M0+r)
def shoot(Ai,Vm):
    lo,hi=0.1,3.5
    for _ in range(28):
        mid=0.5*(lo+hi)
        if om1(mid,Ai,Vm)>0.69: hi=mid
        else: lo=mid
    return 0.5*(lo+hi)
def runN(m,Ai,Vm,aend=60.0):
    s=solve_ivp(rhsN(m,Vm),[np.log(1e-3),np.log(aend)],[Ai,0,0],
                method='Radau',rtol=1e-9,atol=1e-12,dense_output=True)
    Ng=np.linspace(np.log(0.5),np.log(aend),4000)
    A,Ad,t=s.sol(Ng); a=np.exp(Ng)
    rho=RHO_M0/a**3+0.5*Ad**2+0.5*m**2*A**2+Vm
    return a,np.sqrt(rho/3.0)
def run_t(m,Ai,Vm):
    a0=1e-3; r0=RHO_M0/a0**3+0.5*m*m*Ai*Ai+Vm
    y0=[a0,a0*np.sqrt(r0/3.0),Ai,0.0]
    def f(t,y):
        a,v,A,Ad=y; H=v/a
        K=0.5*Ad*Ad; V=0.5*m*m*A*A+Vm
        rho=RHO_M0/a**3+K+V
        return [v,-a*(rho+3*(K-V))/6.0,Ad,-3*H*Ad-m*m*A]
    ev=lambda t,y:y[1]; ev.terminal=True; ev.direction=-1
    s=solve_ivp(f,[0,300],y0,method='Radau',rtol=1e-9,atol=1e-12,events=[ev],dense_output=True)
    tg=np.linspace(0.05,s.t_events[0][0],2500); a,v,_,_=s.sol(tg)
    return a,v/a,s.y_events[0][0][0]
def H_dustcurv(a,Ok):                 # field->dust reduction (Turner 1983)
    h2=D/(3*a**3)+Ok/a**2
    return np.sqrt(np.maximum(h2,0.0))

m_us=0.805
zones=[]   # (name, class, enters L0?, clock note, curve)
a1,H1=runN(m_us,2.70,0.0);            zones.append(("Z1 ours: Ai=2.70, M=1e11",   "MERGE L0","YES","tau=2.1e100 yr",(a1,H1,'k','-')))
zones.append(("Z2 heavy survivor M=1e12",                 "MERGE L0","YES","tau=2.1e103 yr (M^3)",None))
zones.append(("Z3 light survivor M=1e9",                  "MERGE L0","YES","tau=2.1e94 yr",None))
m4=shoot(1.5,0.0); a4,H4=runN(m4,1.5,0.0); zones.append((f"Z4 small thaw Ai=1.5 (m={m4:.2f})","MERGE L0","YES","same endpoint, other path",(a4,H4,'gray','--')))
m5=shoot(4.0,0.0); a5,H5=runN(m5,4.0,0.0); zones.append((f"Z5 big thaw Ai=4.0 (m={m5:.2f})","MERGE L0","YES","same endpoint, other path",(a5,H5,'gray',':')))
a6,H6=runN(m_us,2.70,+1e-3*RDE);      zones.append(("Z6 Vmin=+1e-3 rho_DE",       "REFREEZE dS","only via cascade","pull at ~e^(10^166) [4b]",(a6,H6,'tab:green','-')))
zones.append(("Z7 Vmin=+1e-26 (k=2 edge)",                "REFREEZE dS","only via cascade","refreeze 3.7e30 s; pull e^B",None))
a8,H8,at8=run_t(m_us,2.70,-1e-3*RDE); zones.append((f"Z8 Vmin=-1e-3 (turn a={at8:.0f})","CRUNCH->BOUNCE","NO -- recycles itself","APS 2006 bounce",(a8,H8,'tab:red','-')))
ag=np.logspace(np.log10(0.5),np.log10(3e4),3000)
H9=H_dustcurv(ag,-1e-3); m9=H9>0;     zones.append(("Z9 Vmin=0, CLOSED Ok=-1e-3", "CRUNCH (4th runner)","NO","turn a=1.95e4, 7.7e15 yr",(ag[m9],H9[m9],'darkred','-.')))
ag2=np.logspace(np.log10(0.5),6,3000)
H10=H_dustcurv(ag2,+1e-3);            zones.append(("Z10 Vmin=0, OPEN Ok=+1e-3",  "COAST (Milne)","YES (hierarchy frozen)","H->0 as 1/a",(ag2,H10,'tab:blue','-.')))

print(f"{'zone':38s} | {'endgame':19s} | {'enters V=0 at L0?':22s} | clock")
print("-"*110)
for n,cl,ok,ck,_ in zones:
    print(f"{n:38s} | {cl:19s} | {ok:22s} | {ck}")
sl=np.polyfit(np.log(a1[a1>30]),np.log(H1[a1>30]),1)[0]
sl10=np.polyfit(np.log(ag2[ag2>1e5]),np.log(H10[ag2>1e5]),1)[0]
print(f"\nchecks: Z1 late slope dlnH/dlna = {sl:.3f} [-1.5 dust];  Z10 = {sl10:.3f} [-1.0 Milne]")
print("verdict: WHETHER a zone enters V=0 at L0 depends ONLY on its (V_min, Omega_k)")
print("draw -- never on M_L1 or A_i (those set WHEN, via tau~M^3 and the path).")

fig,ax=plt.subplots(figsize=(11.5,6.4))
for n,cl,ok,ck,c in zones:
    if c is None: continue
    a,H,colr,ls=c
    ax.loglog(a,np.maximum(H,1e-12),color=colr,ls=ls,lw=1.8,label=n+f"  [{cl}]")
ax.plot([at8],[8e-3],'x',color='tab:red',ms=10,mew=2)
ax.plot([1.95e4],[8e-3],'x',color='darkred',ms=10,mew=2)
ax.axhline(np.sqrt(1e-3*RDE/3),color='tab:green',ls=':',lw=1)
ax.text(1.5e3,np.sqrt(1e-3*RDE/3)*1.3,"dS floor (enters L0 only via 4b cascade)",fontsize=8,color='darkgreen')
ax.set_ylim(5e-3,30); ax.set_xlim(0.5,3e5)
ax.set_xlabel("scale factor a"); ax.set_ylabel("H(a)")
ax.set_title("L1 zoo -- ten unlike zones: the L0 merge is decided by the (V_min, Omega_k) draw alone\n"
             "(M_L1 and A_i change WHEN, never WHETHER; x = turnaround)",fontsize=10)
ax.legend(fontsize=7.5,loc='upper right')
fig.tight_layout(); fig.savefig('l1_zoo_fates.png',dpi=150)
print("figure: l1_zoo_fates.png")
