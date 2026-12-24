#!/usr/bin/env python3
"""Which values could change with the age of the universe, how much are they allowed to, and does any of them close the gap to the local expansion rate?   (author's question, 2026-12-25)
Part 1  gravity and the atom: Dirac's G ~ 1/age against the Moon and against Earth's seas; clocks carried over the whole age.
Part 2  temperature of the first light: T = T0 (1+z)^(1-b). With y = (1+z*)^b the early plasma is the usual one seen with a' = y a, omega' = y^3 omega (Ivanov, Ali-Haimoud & Lesgourgues 2020).
Part 3  mass of dark matter, tied to LMU's push field A (V = m^2 A^2/2, floor zero): both equations solved together, energy conserved.
        mass ~ exp(k (A - Ai)), so that a change of A by one Planck mass changes it by a share k. The pull of the matter moves A as well, so the mass falls for either sign of k.
        Distances only. Growth of structure and lensing are not in here; La Penna et al. 2026 (arXiv:2612.17194) have them.
Part 4  brightness of exploding stars drifting with age: slope in magnitudes per billion years, on top of flat space with a constant push.
Usage: values_that_change_with_age_check.py DATA   (as for push_fit.py; needs push_fit.py and common_value_check.py beside it)."""
import sys,os,numpy as np
from math import exp,sqrt
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import push_fit as P, common_value_check as C
from scipy.optimize import minimize
from scipy.integrate import cumulative_simpson
c=299792.458;p=lambda *a:print(*a,flush=True);HL,HS=C.HL,C.HS
gap=lambda h,s:(HL-100*h)/np.hypot(HS,100*s)
def nm(f,v,st,n=4):
    for _ in range(n): s=[v]+[[a+(b if i==j else 0) for j,(a,b) in enumerate(zip(v,st))] for i in range(len(v))];r=minimize(f,v,method='Nelder-Mead',options=dict(xatol=1e-7,fatol=1e-5,maxiter=4000,initial_simplex=s));v=list(r.x)
    return r.fun,v
def bao(E,I,h,rd):
    DM=c/(100*h)*np.interp(P.bz,P.zf,I);DH=c/(100*h)/np.interp(P.bz,P.zf,E)
    d=np.array([{'DM_over_rs':M,'DH_over_rs':H,'DV_over_rs':(z*M*M*H)**(1/3)}[k]/rd for k,M,H,z in zip(P.bk,DM,DH,P.bz)])-P.bv;return d@P.BI@d
p('1. GRAVITY AND THE ATOM')
t0=13.8e9;p(f'   Dirac 1937, G ~ 1/age: today it would fall by {1/t0:.1e} a year. Moon: (-5.0 +- 9.6)e-15 (Biskupek, Mueller & Torre 2021): {1/t0/(5e-15+2*9.6e-15):.0f} times more than allowed (2 sigma)')
for ago in (.5,2.,3.5):
    g=13.8/(13.8-ago);p(f'      {ago} billion years ago G x {g:.3f}, sunlight on Earth x {g**9:.2f} (Sun ~G^7, orbit ~1/G: Teller 1948), bare temperature {255*g**2.25-273:+.0f} C against -18 today, {33+255*g**2.25-273:+.0f} C with today\'s greenhouse warming')
p(f'   steady drift over the whole age, 2 sigma: G {100*(5e-15+2*9.6e-15)*t0:.3f}%; fine-structure constant {100*(1.8e-19+5e-19)*t0:.1e}% (clocks, Filzinger 2026: 1.8 +- 2.5 e-19 a year); proton/electron mass {100*(8e-18+72e-18)*t0:.1e}% (Lange 2021: -8 +- 36 e-18)')
p(f'   what the gap wants: every early length shorter by {100*(1-68.17/HL):.1f}%')
p('2. TEMPERATURE OF THE FIRST LIGHT')
Z=P.zf
def modT(v):
    Om,h,wb,y=v;b=np.log(y)/np.log(1091.);Or=4.184e-5/h**2;E=np.sqrt(Om*(1+Z)**3+Or*(1+Z)**(4*(1-b))+1-Om-Or);I=cumulative_simpson(1/E,x=Z,initial=0);wm=Om*h*h
    zs,rs,rd=C.early(wb*y**3,wm*y**3);zs=y*(1+zs)-1;return E,I,P.CAL*rs*y/(c/(100*h)*np.interp(zs,Z,I)),rd*y,wm-.00064
def chiT(v,B=True,loc=False,direct=False,parts=False):
    if not(.15<v[0]<.5 and .5<v[1]<.95 and .9<v[3]<1.15 and .015<v[2]<.03): return 1e6
    E,I,th,rd,wbc=modT(v);y=v[3];q=np.array([th,v[2]*y**3,wbc*y**3])-P.MU;b=np.log(y)/np.log(1091.)
    t=[q@P.IC@q,bao(E,I,v[1],rd) if B else 0.,((100*v[1]-HL)/HS)**2 if loc else 0.,((b-.0039)/.0078)**2 if direct else 0.];return t if parts else sum(t)
r,v=nm(lambda u:chiT((u[0],HL/100,u[1],u[2]),B=False),[.27,.021,1.02],[.01,2e-4,.01]);b=np.log(v[2])/np.log(1091.)
p(f'   first light alone, H0 held at {HL}: T of the light scaled back is {2.7255/v[2]:.3f} K instead of 2.7255, b = {b:.4f}, chi2 {r:.2f}; measured directly b = 0.0039 +0.0074 -0.0082: allowed   [Ivanov et al. 2020: 2.56 +- 0.05 K]')
r0,_=nm(lambda u:chiT((*u,1.)),[.30,.68,.0223],[.006,.006,1e-4]);r,v=nm(chiT,[.30,.68,.0223,1.004],[.006,.006,1e-4,.004])
s=C.width(lambda y:nm(lambda u:chiT((*u,y)),v[:3],[.004,.004,1e-4],2)[0],v[3],r,.003);sh=C.width(lambda h:nm(lambda u:chiT((u[0],h,u[1],u[2])),[v[0],v[2],v[3]],[.004,1e-4,.003],2)[0],v[1],r,.006);b=np.log(v[3])/np.log(1091.)
p(f'   with DESI: y = {v[3]:.4f} +- {s:.4f}, b = {b:+.5f} +- {s/v[3]/np.log(1091.):.5f}, H0 {100*v[1]:.2f} +- {100*sh:.2f}, chi2 {r0:.2f} -> {r:.2f}, gap {gap(v[1],sh):.1f} sigma')
r1,v1=nm(lambda u:chiT((u[0],HL/100,u[1],u[2])),[.27,.021,1.02],[.01,2e-4,.01]);p(f'   DESI with H0 held at {HL}: chi2 worse by {r1-r:.1f}')
p('3. MASS OF DARK MATTER, CARRIED BY THE PUSH FIELD A')
N=900;x0=-9.;hx=-x0/N;XX=np.linspace(x0,0,N+1);wr=4.184e-5;wn=.00064
def field(Ai,m,wb,wc,k):
    g=lambda A:exp(k*(A-Ai));dl=lambda A:k
    AA=np.empty(N+1);HH=np.empty(N+1);PP=np.empty(N+1);A,q=Ai,0.
    def f(e3,e4,A,q):
        rd=wc*g(A)*e3;H=((wb+wn)*e3+rd+wr*e4+m*m*A*A/6)/(1-q*q/6);dH=-.5*(3*((wb+wn)*e3+rd)+4*wr*e4)/H-.5*q*q
        return q,-(3+dH)*q-(m*m*A+3*dl(A)*rd)/H,H
    for i in range(N+1):
        x=x0+i*hx;a3,a4=exp(-3*x),exp(-4*x);k1=f(a3,a4,A,q);AA[i],PP[i],HH[i]=A,q,k1[2]
        if i<N:
            b3,b4=a3*exp(-1.5*hx),a4*exp(-2*hx);c3,c4=a3*exp(-3*hx),a4*exp(-4*hx)
            k2=f(b3,b4,A+hx/2*k1[0],q+hx/2*k1[1]);k3=f(b3,b4,A+hx/2*k2[0],q+hx/2*k2[1]);k4=f(c3,c4,A+hx*k3[0],q+hx*k3[1])
            A+=hx/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]);q+=hx/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1])
    G=np.array([g(a) for a in AA]);return AA,PP,HH,G
XZ=-np.log1p(Z)
def chiD(v,k=0.,m=.54,S=None,full=False,x=1.,loc=False):
    Ai,wb,wc=v
    if not(.5<Ai<9 and .018*x<wb<.027*x and .08<wc<.17 and abs(k)<.3 and .9<x<1.2): return 1e6
    A,q,H2,G=field(Ai,m,wb,wc,k)
    if not np.all(np.isfinite(H2)) or H2.min()<=0: return 1e6
    h=sqrt(H2[-1]);E=np.exp(.5*np.interp(XZ,XX,np.log(H2)))/h;I=cumulative_simpson(1/E,x=Z,initial=0)
    ge=float(np.interp(-np.log(1091.),XX,G));wbc=wb+wc*ge;zs,rs,rd=C.early(wb/x,(wbc+wn)/x);th=P.CAL*rs/x/(c/(100*h)*np.interp(x*(1+zs)-1,Z,I));u=np.array([th,wb/x,wbc/x])-P.MU   # x = mass of the electron then/now
    t=bao(E,I,h,rd/x)+u@P.IC@u+(P.chi_sn(S,I) if S else 0.)+(((100*h-HL)/HS)**2 if loc else 0.);return (t,h,G[-1]/ge,(A,q,H2,G)) if full else t
def look(v,k,m,S):
    t,h,mr,(A,q,H2,G)=chiD(v,k,m,S,True);w=(H2*q*q/2-m*m*A*A/2)/(H2*q*q/2+m*m*A*A/2)
    app=H2-(v[1]+wn+v[2]*G[-1])*np.exp(-3*XX)-wr*np.exp(-4*XX);wa=-1-np.gradient(np.log(np.where(app>0,app,np.nan)),XX)/3   # what one reads who takes today's dark matter mass as constant
    at=lambda s:np.interp(-np.log1p(s),XX,wa);return h,mr,w[-1],at(.5),at(1.)
from scipy.interpolate import CubicSpline
KS=np.array([-.11,-.08,-.06,-.045,-.03,-.015,0.,.015,.03,.045,.06,.08,.11])
for n in (None,'Pantheon+','Union3','DES re-analysis (Dovekie)'):
    S=P.sn(n) if n else None;L=nm(lambda u:(lambda a:a[0]+a[1]+(P.chi_sn(S,a[2]) if S else 0))(P.chi_bc(u,0)) if .2<u[0]<.4 and .5<u[1]<.9 and .02<u[2]<.025 else 1e6,[.30,.68,.0223],[.006,.006,1e-4])[0]
    p(f'   {n or "no supernovae"}: constant push {L:.2f}')
    for m in ((.54,) if n!='DES re-analysis (Dovekie)' else (.40,.54,.68)):
        F=[];v=[2.7*.54/m,.0223,.1185]
        for k in KS: f,v=nm(lambda u:chiD(u,k,m,S),v,[.1,1e-4,.001],2);F.append((f,*look(v,k,m,S)))
        F=np.array(F);sp=CubicSpline(KS,F[:,0]);kk=np.linspace(-.11,.11,4401);y=sp(kk);o=[]
        for lo,hi in ((-.11,0),(0,.11)):
            t=(kk>=lo)&(kk<=hi);b=kk[t][y[t].argmin()];ok=kk[t][y[t]<y[t].min()+1];e=lambda c,q:float(CubicSpline(KS,F[:,c])(q));o.append(f'k = {b:+.3f} ({ok[0]:+.3f} to {ok[-1]:+.3f}): {y[t].min():.2f}, lower by {F[6,0]-y[t].min():.1f}, dark matter lighter now by {100*(1-e(2,b)):.1f}% ({", ".join(f"{100*(1-e(2,q)):.1f}" for q in sorted((ok[0],ok[-1]),key=abs))}), H0 {100*e(1,b):.2f}, w0 of A {e(3,b):.3f}, read with constant mass w(0.5) {e(4,b):.2f}, w(1) {e(5,b):.2f}')
        p(f'      m = {m/F[6,1]:.2f} H0. mass constant: {F[6,0]:.2f}, H0 {100*F[6,1]:.2f}, w0 {F[6,3]:.3f}');[p('         mass moves, '+q) for q in o]
        if 100*F[:,1].max()<HL: p(f'         highest H0 at any k tried: {100*F[:,1].max():.2f} (chi2 there {F[F[:,1].argmax(),0]:.1f})')
p('   [La Penna et al. 2026: about 6% lighter, 3.1 sigma, H0 67.4 +- 0.5; Sapone & Arratia 2026: 4.6 to 6.9% by z = 0.8, |k| below 0.073 from the first light]')
p('   both at once: dark matter (k) and the electron at the first light (x)')
for n in (None,'DES re-analysis (Dovekie)'):
    S=P.sn(n) if n else None
    for loc in (False,True):
        o=[]
        for k0 in (-.045,.05):
            f,v=nm(lambda u:chiD((u[0],u[1]*u[4],u[2],),u[3],.54,S,False,u[4],loc),[2.7,.0223,.1195,k0,1.01],[.1,1e-4,.001,.01,.005],4);t,h,mr,_=chiD((v[0],v[1]*v[4],v[2]),v[3],.54,S,True,v[4],loc);o.append(f'k = {v[3]:+.3f}, dark matter lighter now by {100*(1-mr):.1f}%, electron heavier then by {100*(v[4]-1):.1f}%, H0 {100*h:.2f}, chi2 {f:.2f}')
        p(f'      {n or "no supernovae"}{", local rate put in" if loc else ""}: '+' | '.join(o))
p('4. EXPLODING STARS DIMMER OR BRIGHTER WITH AGE')
for n in ('Pantheon+','Union3','DES re-analysis (Dovekie)'):
    z,zh,mu,Ci,one,ss=P.sn(n)
    def ch(u,free,o=False):
        if not(.2<u[0]<.4 and .5<u[1]<.9 and .02<u[2]<.025): return 1e6
        a,b,I=P.chi_bc(u,0);E=np.sqrt(P.E2(Z,u[0],4.184e-5/u[1]**2,0));t=cumulative_simpson(1/E/(1+Z),x=Z,initial=0)*977.8/(100*u[1]);w=np.interp(z,Z,t);d=mu-5*np.log10((1+zh)*np.interp(z,Z,I))
        W=lambda x,y:x@Ci@y-(x@one)*(y@one)/ss;s=W(w,d)/W(w,w) if free else 0.;return (s,W(w,w)**-.5) if o else a+b+W(d,d)-(W(w,d)**2/W(w,w) if free else 0.)
    r0,_=nm(lambda u:ch(u,0),[.30,.68,.0223],[.006,.006,1e-4]);r,v=nm(lambda u:ch(u,1),[.30,.68,.0223],[.006,.006,1e-4]);s,e=ch(v,1,True)
    p(f'   {n}: {s:+.4f} +- {e:.4f} mag per billion years of look-back, chi2 {r0:.1f} -> {r:.1f}, H0 {100*v[1]:.2f}. The local gap is {5*np.log10(HL/(100*v[1])):.3f} mag: at that slope {5*np.log10(HL/(100*v[1]))/abs(s):.0f} billion years between two sets of near stars')
