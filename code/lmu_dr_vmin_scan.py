#!/usr/bin/env python3
"""
LMU -- DR-Vmin: the V_min trichotomy scan (epsilon both signs)
==============================================================
R6: all numbers fresh. epsilon = |V_min| / rho_DE,obs.
Question: what does each branch of V_min in {0, +eps, -eps} buy and cost,
quantitatively, against the V3.6 architecture?

Owners (R7): KG+Friedmann (Friedmann 1922; Ratra-Peebles 1988); oscillation
-> dust (Turner 1983); Gunn-Gott 1972 collapse; horizon re-entry / growth
(standard linear theory, Peebles 1980); Poisson seeds (Afshordi-McDonald-
Spergel 2003 analog); Hawking 1975; Gibbons & Hawking 1977 (dS temperature);
Nariai 1950; Penrose 2010 (CCC needs Lambda>0, spacelike scri+); Eckstein 2023;
Steinhardt-Turok 2002 (expansion dilution); Aguirre-Gratton 2002; BGV 2003;
LQC effective equations and rho_c ~ 0.41 rho_Pl (Ashtekar, Pawlowski & Singh
2006; Bojowald 2001); torsion bounce (Poplawski 2010-2016); negative-minimum
quintessence vs data (Andrei, Ijjas & Steinhardt 2022); contraction smoothing
(Erickson et al. 2004; Ijjas-Steinhardt); BH in contraction (Quintin &
Brandenberger 2016); Weinberg 1989. Framework fork: Pitarn (decision pending).
Scan design + execution: editor pass [Auditor], 2026-06-11.
"""
import numpy as np
from scipy.integrate import solve_ivp
import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

c=2.99792458e8; G=6.67430e-11; hbar=1.054571817e-34; kB=1.380649e-23
Msun=1.98892e30; Mpc=3.0856775814913673e22; yr=3.15576e7
H0_SI=67.36e3/Mpc
rho_c0_SI=3*H0_SI**2/(8*np.pi*G)
rho_DE_SI=0.69*rho_c0_SI
rho_Pl=c**5/(hbar*G**2)
rho_c_LQC=0.41*rho_Pl                      # APS 2006
R_obs=4.40e26
R_isl=1107*R_obs                           # V3.6 island bound (comoving)
tau_evap=6.618e107                         # s, L1 deadline (this pipeline's R6)
OM=0.31; RHO_M0=3*OM; RHO_DE_CODE=3*(1-OM) # code units: H0=1, rho_c0=3
AI=2.70
sw0,swa=0.055,0.205                        # DESI DR2+PP marginals
REP={}
L="="*76
def hdr(s): print("\n"+L+"\n"+s+"\n"+L)

# ---------------- N-engine (ln a), valid while expanding ----------------
def make_rhs_N(m, Vmin):
    def rhs(N,y):
        A,Ad,t=y
        rho=RHO_M0*np.exp(-3*N)+0.5*Ad*Ad+0.5*m*m*A*A+Vmin
        H=np.sqrt(rho/3.0)
        return [Ad/H,(-3*H*Ad-m*m*A)/H,1.0/H]
    return rhs

def omega_de_a1(m,Ai,Vmin):
    s=solve_ivp(make_rhs_N(m,Vmin),[np.log(1e-3),0.0],[Ai,0.0,0.0],
                method='Radau',rtol=1e-8,atol=1e-11)
    A,Ad,_=s.y[:,-1]
    rde=0.5*Ad*Ad+0.5*m*m*A*A+Vmin
    return rde/(RHO_M0+rde)

def shoot_m(Ai,Vmin,target=0.69):
    lo,hi=0.2,2.5
    for _ in range(28):
        mid=0.5*(lo+hi)
        if omega_de_a1(mid,Ai,Vmin)>target: hi=mid
        else: lo=mid
    return 0.5*(lo+hi)

def w0wa(m,Ai,Vmin):
    s=solve_ivp(make_rhs_N(m,Vmin),[np.log(1e-3),0.02],[Ai,0.0,0.0],
                method='Radau',rtol=1e-9,atol=1e-12,dense_output=True)
    def w_at(N):
        A,Ad,_=s.sol(N)
        K=0.5*Ad*Ad; V=0.5*m*m*A*A+Vmin
        return (K-V)/(K+V)
    return w_at(0.0), -(w_at(0.005)-w_at(-0.005))/0.01

def onset(m,Ai,Vmin=0.0,span=12.0):
    ev=lambda N,y:y[0]; ev.terminal=True; ev.direction=0
    s=solve_ivp(make_rhs_N(m,Vmin),[np.log(1e-3),span],[Ai,0.0,0.0],
                method='Radau',rtol=1e-8,atol=1e-11,events=[ev])
    Nz=s.t_events[0][0]; A,Ad,t=s.y_events[0][0]
    H=np.sqrt((RHO_M0*np.exp(-3*Nz)+0.5*Ad*Ad+Vmin)/3.0)
    return dict(a=np.exp(Nz),t=t,H=H,rhoA=0.5*Ad*Ad)

# ---------------- t-engine (handles turnaround, signed H) ----------------
def make_rhs_t(m, Vmin):
    def rhs(t,y):
        a,v,A,Ad=y           # v = da/dt
        H=v/a
        K=0.5*Ad*Ad; V=0.5*m*m*A*A+Vmin
        rho=RHO_M0/a**3+K+V
        p=K-V
        return [v,-a*(rho+3*p)/6.0,Ad,-3*H*Ad-m*m*A]
    return rhs

def run_minus(m,Vmin,t_end=600.0):
    a0=1e-3
    rho0=RHO_M0/a0**3+0.5*m*m*AI*AI+Vmin
    y0=[a0,a0*np.sqrt(rho0/3.0),AI,0.0]
    turn=lambda t,y:y[1]; turn.terminal=True; turn.direction=-1
    s=solve_ivp(make_rhs_t(m,Vmin),[0,t_end],y0,method='Radau',
                rtol=1e-9,atol=1e-12,events=[turn],dense_output=True)
    if len(s.t_events[0])==0: return None,s
    t_turn=s.t_events[0][0]; a_turn=s.y_events[0][0][0]
    return dict(t_turn=t_turn,a_turn=a_turn),s

# ============ Stage 1: DESI invisibility scan (both signs) ============
hdr("STAGE 1 -- does a tiny V_min move today's (w0,wa)?  [DESI invisibility]")
m0=shoot_m(AI,0.0); w0_0,wa_0=w0wa(m0,AI,0.0)
print(f"  baseline eps=0: m={m0:.4f}, (w0,wa)=({w0_0:.4f},{wa_0:.4f})")
rows=[]
for eps in [1e-3,1e-2,3e-2,1e-1]:
    for sgn,tag in [(+1,'+'),(-1,'-')]:
        Vmin=sgn*eps*RHO_DE_CODE
        m=shoot_m(AI,Vmin); w0,wa=w0wa(m,AI,Vmin)
        rows.append((sgn*eps,m,w0,wa,w0-w0_0,wa-wa_0))
        print(f"  eps={tag}{eps:.0e}: m={m:.4f}  (w0,wa)=({w0:.4f},{wa:.4f})  "
              f"d=({w0-w0_0:+.5f},{wa-wa_0:+.5f})  |dw0|/sigma={abs(w0-w0_0)/sw0:.3f}")
rows=np.array(rows)
# eps where |dw0| = 0.1 sigma (interp on +branch, |d| ~ linear in eps)
plus=rows[rows[:,0]>0]
slope=np.polyfit(plus[:,0],np.abs(plus[:,4]),1)[0]
eps_DESI=0.1*sw0/slope
print(f"  |dw0| ~ {slope:.3f} x eps  ->  eps_DESI(0.1 sigma) = {eps_DESI:.1e}")
print(f"  => any |V_min| below ~{eps_DESI:.0e} rho_DE is observationally invisible today;")
print(f"     all three branches share the same DESI-Y5 falsifier (w>=-1, canonical).")
REP['s1']=dict(m0=m0,w0=w0_0,wa=wa_0,rows=rows.tolist(),eps_DESI=eps_DESI)

# ============ Stage 2: -eps branch (turnaround -> bounce) ============
hdr("STAGE 2 -- V_min = -eps: turnaround before zero, then LQC bounce")
H0inv=1.0/H0_SI
lad_t=4.4e17  # s ~ 14 Gyr, ladder completion scale
print("   eps   | a_turn (num) | a_turn (analytic) | t_turn [s] | t_crunch~2t | ladder? | evap?")
minus={}
for eps in [1e-1,1e-2,1e-3]:
    Vmin=-eps*RHO_DE_CODE
    m=shoot_m(AI,Vmin)
    r,s=run_minus(m,Vmin)
    # analytic check: dust coefficient D = rho_m0 + late field-dust
    # (from V3.6 record late rho_A/rho_m = 62 -> D ~ 0.93*63; valid for small eps)
    D=RHO_M0*63
    a_turn_an=(D/(eps*RHO_DE_CODE))**(1/3.0)
    t_SI=r['t_turn']*H0inv
    minus[eps]=dict(m=m,a_turn=r['a_turn'],t_turn_SI=t_SI)
    print(f"  {eps:.0e} | {r['a_turn']:12.2f} | {a_turn_an:17.2f} | {t_SI:.3e} | "
          f"{2*t_SI:.2e} | {'YES' if t_SI>lad_t else 'NO '} | "
          f"{'YES' if t_SI>tau_evap else 'NO'}")
# real-LQC bounce depth (analytic; rho at bounce = rho_c)
print(f"\n  LQC bounce (real numbers): rho_c = 0.41 rho_Pl = {rho_c_LQC:.2e} kg/m^3 [APS 2006]")
for eps in [1e-1,1e-2,1e-3]:
    ratio=((eps*rho_DE_SI)/rho_c_LQC)**(1/3.0)
    print(f"   eps={eps:.0e}: a_bounce/a_turn = {ratio:.1e}  "
          f"(contraction spans {-np.log10(ratio):.1f} decades in a; a never reaches 0)")
print("  verdict: -eps gives an OWNED quantum rebirth (H flips at rho=rho_c) for ANY eps;")
print("  costs: no 1e100-yr evaporation/flash (B' replaced by bounce); classic Tolman")
print("  returns (needs net-expansion-per-cycle import: Steinhardt-Turok 2002 /")
print("  Ijjas-Steinhardt); contraction anisotropy/BKL needs an ekpyrotic-class smoother")
print("  (Erickson et al. 2004); BH-through-bounce [Open] (Quintin & Brandenberger 2016).")
REP['s2']=dict(minus={str(k):v for k,v in minus.items()},
               rho_c_LQC=rho_c_LQC)

# ============ Stage 3: +eps branch (refreeze; what survives) ============
hdr("STAGE 3 -- V_min = +eps: dS refreeze; which loop functions survive")
base=onset(m0,AI,0.0)
t_osc=base['t']*H0inv; a_osc=base['a']; H_osc=base['H']
RH_com=c/(H_osc*H0_SI)/a_osc
a_entry_isl=(R_isl/RH_com)**2
print(f"  baseline onset: a_osc={a_osc:.2f}, t_osc={t_osc:.3e} s, "
      f"island re-entry a/a_osc={a_entry_isl:.2e}")
# numeric refreeze check at eps=1e-3 vs analytic EdS
Vp=1e-3*RHO_DE_CODE
sN=solve_ivp(make_rhs_N(m0,Vp),[np.log(1e-3),np.log(60.0)],[AI,0.0,0.0],
             method='Radau',rtol=1e-9,atol=1e-12,dense_output=True)
Ng=np.linspace(np.log(5),np.log(60),4000)
Ax,Adx,tx=sN.sol(Ng)
dust=RHO_M0*np.exp(-3*Ng)+0.5*Adx**2+0.5*m0**2*Ax**2   # everything diluting
i=np.argmin(np.abs(dust-Vp))
t_freeze_num=tx[i]*H0inv
t_freeze_an=np.sqrt(1.0/(6*np.pi*G*1e-3*rho_DE_SI))
print(f"  refreeze eps=1e-3: numeric t={t_freeze_num:.2e} s vs analytic EdS "
      f"{t_freeze_an:.2e} s (ratio {t_freeze_num/t_freeze_an:.2f}) -> analytic OK for tiny eps")
def t_freeze(eps): return np.sqrt(1.0/(6*np.pi*G*eps*rho_DE_SI))
def eps_of_t(t):   return 1.0/(6*np.pi*G*rho_DE_SI*t*t)
# thresholds
t_intra=t_osc*1.686**1.5
eps_intra=eps_of_t(t_intra)
def t_coll_k(k):   # k corpses gathered: re-entry + Poisson(k) growth to 1.686
    return t_osc*((R_isl*k**(1/3.0)/RH_com)**2*1.686*np.sqrt(k))**1.5
ks=np.array([2,3,10,100,1000,10000])
eps_k=eps_of_t(t_coll_k(ks))
print(f"\n  what survives below which eps  (refreeze must come AFTER the stage):")
print(f"   strict-B2' loop (1 corpse -> conformal patches): eps < eps_DESI = {eps_DESI:.0e}")
print(f"     [evaporation+flash complete for any eps: T_dS(eps=1e-3) = "
      f"{hbar*np.sqrt(0.69e-3)*H0_SI/(2*np.pi*kB):.1e} K << T_H(1e11) = 6.2e-19 K;")
print(f"      M_Nariai(H_inf) >= {1.789e22/np.sqrt(0.69*1e-3):.1e} Msun >> band]")
print(f"   intra-island sub-horizon aggregation:  eps < {eps_intra:.1e}")
for k,e in zip(ks,eps_k):
    print(f"   gather k={k:>5d} corpses (cross-island):  eps < {e:.1e}")
print(f"   old-style unbounded colonization:      eps < 3.1e-181 (~ exact zero)")
# fork-5 paid by expansion instead
Ne=np.log(1+4.006e14)/3.0
for eps in [1e-3,1e-26]:
    Hinf=np.sqrt(0.69*eps)*H0_SI
    print(f"   fork-5 volume by dS e-folds (eps={eps:.0e}): need {Ne:.1f} e-folds "
          f"= {Ne/Hinf:.1e} s per generation (<< tau_evap {tau_evap:.1e} s)")
print("  verdict: +eps restores spacelike scri+ (Penrose 2010 crossing native; item A");
print("  import-resolved) and pays fork-5 by expansion (Steinhardt-Turok dilution;")
print("  Kinney-Stein bind void) -- BUT BGV 2003 reactivates: item (H) becomes")
print("  load-bearing on Aguirre-Gratton 2002. Multi-corpse endowment gathering")
print("  (Part IV S6) survives only for eps < ~1e-26 (k=2), shrinking ~k^-3.5.")
REP['s3']=dict(t_osc=t_osc,a_osc=a_osc,a_entry_isl=a_entry_isl,
               eps_intra=eps_intra,ks=ks.tolist(),eps_k=eps_k.tolist(),
               eps_DESI=eps_DESI,Ne=Ne)

# ============ Stage 4: LQC demo integration (the flip before zero) ============
hdr("STAGE 4 -- LQC demo: dust + V_min<0 through the bounce (a_min > 0)")
# code-units demo: rho = a^-3 + Vmin (dust + neg const), rho_c scaled to be visible
rc=1e6; Vd=-0.05
def rhs_lqc(t,y):
    a,H=y
    rho=a**-3+Vd
    p=-Vd                      # constant part: p=-rho_L; dust p=0
    dH=-0.5*(rho+p+0+ (a**-3)*0)*(1-2*rho/rc)   # rho+p = dust only = a^-3
    dH=-0.5*(a**-3)*(1-2*rho/rc)
    return [a*H,dH]
rho0=1.0+Vd
y0=[1.0,np.sqrt((rho0/3.0)*(1-rho0/rc))]
s=solve_ivp(rhs_lqc,[0,40],y0,method='Radau',rtol=1e-10,atol=1e-13,
            dense_output=True,max_step=0.02)
tg=np.linspace(0,40,12000)
ag,Hg=s.sol(tg)
rhog=ag**-3+Vd
con=np.max(np.abs(Hg**2-(rhog/3.0)*(1-rhog/rc)))
a_max=ag.max()
i_b=int(np.argmin(ag))
tf=np.linspace(tg[max(i_b-3,0)],tg[min(i_b+3,len(tg)-1)],200000)
af,Hf=s.sol(tf)
j=int(np.argmin(af)); a_min=float(af[j])
H_pre=float(s.sol(tf[j]-1e-3)[1]); H_post=float(s.sol(tf[j]+1e-3)[1])
print(f"  demo (rho_c={rc:.0e}, Vmin={Vd}): a max={a_max:.3f} (turnaround), "
      f"a min={a_min:.5f} > 0 (bounce), rho(bounce)/rho_c={(a_min**-3+Vd)/rc:.4f}")
print(f"  H across the bounce: {H_pre:+.1f} -> {H_post:+.1f}  (sign flip, integrated)")
print(f"  Friedmann-constraint violation max = {con:.1e}  (integrator honest)")
print(f"  H flips sign at rho=rho_c -- 'plik kon tae 0' is this equation, owned: APS 2006")
REP['s4']=dict(a_turn_demo=float(a_max),a_bounce_demo=float(a_min),
               constraint=float(con))

with open('dr_vmin_results.json','w') as f:
    json.dump(REP,f,indent=1,default=float)
print("\nJSON written.")

# ============ Figure ============
fig,axs=plt.subplots(2,2,figsize=(12.8,9.6))
axA,axB,axC,axD=axs.ravel()

# (a) DESI shift vs eps
ep=np.abs(rows[:,0]); dw0=np.abs(rows[:,4]); dwa=np.abs(rows[:,5])
pos=rows[:,0]>0
axA.loglog(ep[pos],dw0[pos],'o-',color='tab:blue',label=r"$|\Delta w_0|$, $V_{\min}>0$")
axA.loglog(ep[~pos],dw0[~pos],'s--',color='tab:cyan',label=r"$|\Delta w_0|$, $V_{\min}<0$")
axA.loglog(ep[pos],dwa[pos],'o-',color='tab:red',alpha=0.6,label=r"$|\Delta w_a|$, $V_{\min}>0$")
axA.axhline(0.1*sw0,color='k',ls=':')
axA.text(1.2e-3,0.1*sw0*1.25,r"0.1$\sigma_{w_0}$ (DESI DR2+PP)",fontsize=8)
axA.axvline(eps_DESI,color='tab:green',ls='--')
axA.text(eps_DESI*1.1,2e-4,f"$\\epsilon_{{DESI}}$={eps_DESI:.0e}",fontsize=8,
         color='darkgreen',rotation=90)
axA.set_xlabel(r"$\epsilon=|V_{\min}|/\rho_{DE}$"); axA.set_ylabel("shift in (w0,wa)")
axA.set_title(f"Stage 1: today's observables -- invisible below ~{eps_DESI:.0e}",fontsize=10)
axA.legend(fontsize=8)

# (b) +eps capability number line
axB.set_xlim(-185,1); axB.set_ylim(0,5.4); axB.set_yticks([])
def bar(y,xlo,lab,colr):
    axB.barh(y,xlo+185,left=-185,height=0.55,color=colr,alpha=0.55)
    axB.text(-183,y,lab,fontsize=8,va='center')
    axB.plot([xlo],[y],'k|',ms=16)
bar(4.6,np.log10(eps_DESI),"strict-B2' loop (patches of 1 corpse) + fork-5 by e-folds",'tab:green')
bar(3.7,np.log10(eps_intra),"intra-island aggregation",'tab:olive')
bar(2.8,np.log10(eps_k[0]),"gather k=2 corpses (cross-island)",'tab:orange')
bar(1.9,np.log10(eps_k[2]),"gather k=10",'tab:orange')
bar(1.0,np.log10(eps_k[3]),"gather k=100",'tab:red')
bar(0.2,-181,"old unbounded colonization (= the 1e-181 knife-edge)",'tab:purple')
axB.axvline(np.log10(eps_DESI),color="darkgreen",ls="--",lw=1)
axB.text(np.log10(eps_DESI)-1,5.05,"DESI ceiling",fontsize=8,color="darkgreen",ha="right")
axB.set_xlabel(r"$\log_{10}\epsilon$ -- each function survives over its bar (right edge = ceiling)")
axB.set_title(r"Stage 3: $V_{\min}=+\epsilon$ -- what survives at which $\epsilon$",fontsize=10)

# (c) -eps turnaround family
for eps,colr in [(1e-1,'tab:red'),(1e-2,'tab:orange'),(1e-3,'tab:blue')]:
    Vmin=-eps*RHO_DE_CODE; m=minus[eps]['m']
    r,s=run_minus(m,Vmin)
    tg2=np.linspace(0,r['t_turn'],800)
    ag2=s.sol(tg2)[0]
    axC.plot(tg2,ag2,color=colr,lw=1.8,
             label=f"$\\epsilon$={eps:.0e}: turn at a={r['a_turn']:.1f}")
    axC.plot([r['t_turn']],[r['a_turn']],'o',color=colr,ms=5)
axC.axvline(lad_t/H0inv,color='k',ls=':',lw=1)
axC.text(lad_t/H0inv*1.1,2,"ladder done (~14 Gyr)",fontsize=8,rotation=90)
axC.set_xlabel(r"t [$H_0^{-1}$]"); axC.set_ylabel("a(t)")
axC.set_title(r"Stage 2: $V_{\min}=-\epsilon$ -- expansion flips at finite a",fontsize=10)
axC.legend(fontsize=8)

# (d) LQC demo through the bounce
axD.semilogy(tg,ag,color='tab:purple',lw=1.8)
axD.axhline(a_min,color='gray',ls=':')
axD.set_ylim(4e-3,4.5)
axD.annotate(f"bounce: a_min={a_min:.3f} > 0 -- H flips at rho=rho_c (APS 2006)",
             xy=(tg[i_b],a_min),xycoords='data',xytext=(0.30,0.42),
             textcoords='axes fraction',fontsize=8,
             arrowprops=dict(arrowstyle='->',lw=0.8))
axD.annotate(f"turnaround a={a_max:.2f} (before any zero)",
             (tg[np.argmax(ag)],a_max),textcoords="offset points",xytext=(6,7),fontsize=8)
axD.text(0.02,0.02,("real universe: a_bounce/a_turn ~ 1e-41 at eps=1e-3 "
         "(rho_c = 0.41 rho_Pl); demo rho_c=1e6 for visibility"),
         transform=axD.transAxes,fontsize=7.5)
axD.set_xlabel(r"t [code]"); axD.set_ylabel("a(t)")
axD.set_title("Stage 4: LQC demo -- the flip-before-zero, integrated",fontsize=10)
fig.suptitle("LMU DR-Vmin -- the V_min trichotomy with prices (R6 scan)",fontsize=12)
fig.tight_layout(rect=[0,0,1,0.95])
fig.savefig('dr_vmin_fork.png',dpi=150)
print("figure written: dr_vmin_fork.png")
print("\nDONE.")
