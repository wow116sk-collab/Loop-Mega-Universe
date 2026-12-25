#!/usr/bin/env python3
"""From 0.974 to 0.968 to 0.962: which part of the sums makes each step?   (author's question, 2026-12-25)
Part 1  the measured side, 0.968 -> 0.974. The first light fixes n_s together with the amounts of matter. Distances (DESI) move the amounts, and n_s is dragged along: d n_s = B (q - q_first light),
        q = (theta*, omega_b, omega_bc), B from Fisher sums with camb. The effect is known: Ferreira, McDonough, Balkenhol, Kallosh, Knox & Linde 2025. Here it is done for LMU's own late universe:
        the push field A, dark matter that grows lighter with A (topic 72), curvature, a heavier electron at the first light (topic 69).
        First order, distances only. Whole fits in print of dark matter whose mass follows a field: Gomez-Valent, Zheng & Amendola 2026 (arXiv:2604.12032), n_s 0.968 -> 0.963 to 0.964 (Planck, DESI, supernovae).
Part 2  LMU's side, 0.962 -> 0.968: the formula for the number of e-folds N taken apart, and the N that each tilt needs with the T-model.
Part 3  the shape of the hill: how fast it becomes flat. T: exponentially, n_s = 1 - 2/N. A hill phi^2/(phi^2+mu^2) (Kallosh & Linde 2022, polynomial attractors; first as D-brane inflation) becomes flat more slowly:
        n_s = 1 - 3/(2N). Does it keep links C3 and C6?
Usage: tilt_from_974_to_962_check.py DATA   (needs camb, push_fit.py, common_value_check.py, cold_ball_and_flip.py, lmu_chain.py)"""
import sys,os,io,contextlib,numpy as np
from math import exp,sqrt
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import camb,push_fit as P,common_value_check as C,cold_ball_and_flip as cb
with contextlib.redirect_stdout(io.StringIO()): import lmu_chain as L
from scipy.optimize import minimize,brentq
from scipy.integrate import cumulative_simpson
say=lambda *a:print(*a,flush=True)
say('1. THE MEASURED SIDE')
p0=dict(ombh2=.02237,omch2=.1200,th=1.04110e-2,tau=.0544,lA=np.log(21.),ns=.9649);lm=3000
def spec(**k):
    q={**p0,**k};c=camb.CAMBparams();c.set_cosmology(H0=None,thetastar=q['th'],ombh2=q['ombh2'],omch2=q['omch2'],tau=q['tau'],mnu=.06);c.InitPower.set_params(As=np.exp(q['lA'])*1e-10,ns=q['ns']);c.set_for_lmax(lm+300,lens_potential_accuracy=1)
    return camb.get_results(c).get_cmb_power_spectra(c,CMB_unit='muK',raw_cl=True,lmax=lm)['total']
C0=spec();nm=['th','ombh2','omch2','ns','tau','lA'];st=dict(th=2e-5,ombh2=2e-4,omch2=2e-3,ns=.01,tau=.004,lA=.02);D=[(spec(**{n:p0[n]+st[n]})-spec(**{n:p0[n]-st[n]}))/2/st[n] for n in nm]
ell=np.arange(lm+1);Nn=lambda w,b:np.radians(w/60)**2*np.exp(np.minimum(ell*(ell+1)*np.radians(b/60)**2/(8*np.log(2)),60))
F=np.zeros((6,6));F[4,4]=1/.0073**2
for w,b,fs,lo,hi in ((33.,7.,.6,30,2000),(12.,1.5,.4,600,3000)):
    n=Nn(w,b)
    for l in range(lo,hi+1):
        I=np.linalg.inv(np.array([[C0[l,0]+n[l],C0[l,3]],[C0[l,3],C0[l,1]+2*n[l]]]));m=[I@np.array([[d[l,0],d[l,3]],[d[l,3],d[l,1]]]) for d in D];g=fs*(2*l+1)/2
        for i in range(6):
            for j in range(i,6): F[i,j]+=g*np.trace(m[i]@m[j]);F[j,i]=F[i,j]
V=np.linalg.inv(F);q3=V[:3,:3].copy();T=np.array([[1,0,0],[0,1,0],[0,1,1.]]);Cq=T@V[:3,:3]@T.T;Cn=T@V[:3,3];B=np.linalg.solve(Cq,Cn);left=sqrt(V[3,3]-Cn@B)
say(f'   first light alone (Planck and ACT together, noise as published): error of n_s {sqrt(V[3,3]):.4f}; d n_s / d omega_matter = {B[2]:.2f}: one per cent less matter lifts n_s by {-.01*.1423*B[2]:.4f}; d n_s / d omega_b = {B[1]:+.1f}')
base=.9682;Q0=P.MU
tl=lambda q:base+B@(np.array(q)-Q0)
def line(name,chi,q,extra=''): n=tl(q);say(f'   {name}: chi2 {chi:.2f}, matter at the first light {q[2]:.5f} ({100*(q[2]/Q0[2]-1):+.2f}%), n_s = {n:.4f}; T-model 0.9621 off by {(n-.9621)/.0033:.1f} sigma{extra}');return n
def qq(v,mA): E,I,th,rd,wbc=C.model(v[:3],mA,v[3],v[4]);return [th,v[2]/v[3],wbc/v[3]]
say(f'   start: {base} (Planck, ACT, SPT, BICEP without DESI). Then DESI DR2 is added, with ...')
r,v=C.fit(0,0);n0=line('a constant push',r,qq(v,0),'   [published 0.9728 +- 0.0029 to 0.9752 +- 0.0030]')
r,v=C.fit(0,1);line('a constant push and curvature',r,qq(v,0),f', Omega_k {v[4]:+.4f}   [published 0.9692 +- 0.0035]')
r,v=C.fit(1,0);line('a constant push, electron heavier at the first light',r,qq(v,0),f', x = {v[3]:.4f}')
r,v=C.fit(0,0,mA=.8);line('field A at m = 0.8 H0',r,qq(v,.8))
# field A with dark matter whose mass goes as exp(k (A-Ai)); equations of values_that_change_with_age_check.py
N=900;x0=-9.;hx=-x0/N;XX=np.linspace(x0,0,N+1);wr=4.184e-5;wn=.00064;Z=P.zf;XZ=-np.log1p(Z)
def field(Ai,m,wb,wc,k):
    AA=np.empty(N+1);HH=np.empty(N+1);A,q=Ai,0.
    def f(e3,e4,A,q): rd=wc*exp(k*(A-Ai))*e3;H=((wb+wn)*e3+rd+wr*e4+m*m*A*A/6)/(1-q*q/6);dH=-.5*(3*((wb+wn)*e3+rd)+4*wr*e4)/H-.5*q*q;return q,-(3+dH)*q-(m*m*A+3*k*rd)/H,H
    for i in range(N+1):
        x=x0+i*hx;a3,a4=exp(-3*x),exp(-4*x);k1=f(a3,a4,A,q);AA[i],HH[i]=A,k1[2]
        if i<N:
            b3,b4=a3*exp(-1.5*hx),a4*exp(-2*hx);c3,c4=a3*exp(-3*hx),a4*exp(-4*hx);k2=f(b3,b4,A+hx/2*k1[0],q+hx/2*k1[1]);k3=f(b3,b4,A+hx/2*k2[0],q+hx/2*k2[1]);k4=f(c3,c4,A+hx*k3[0],q+hx*k3[1])
            A+=hx/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]);q+=hx/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1])
    return AA,HH,np.exp(k*(AA-Ai))
def chiD(v,m,S=None,full=False):
    Ai,wb,wc,k=v
    if not(.5<Ai<9 and .018<wb<.027 and .08<wc<.17 and abs(k)<.3): return 1e6
    A,H2,G=field(Ai,m,wb,wc,k)
    if not np.all(np.isfinite(H2)) or H2.min()<=0: return 1e6
    h=sqrt(H2[-1]);E=np.exp(.5*np.interp(XZ,XX,np.log(H2)))/h;I=cumulative_simpson(1/E,x=Z,initial=0);ge=float(np.interp(-np.log(1091.),XX,G));wbc=wb+wc*ge;zs,rs,rd=C.early(wb,wbc+wn);th=P.CAL*rs/(C.c/(100*h)*np.interp(zs,Z,I));u=np.array([th,wb,wbc])-P.MU
    DM=C.c/(100*h)*np.interp(P.bz,Z,I);DH=C.c/(100*h)/np.interp(P.bz,Z,E);d=np.array([{'DM_over_rs':M,'DH_over_rs':Hh,'DV_over_rs':(z*M*M*Hh)**(1/3)}[kk]/rd for kk,M,Hh,z in zip(P.bk,DM,DH,P.bz)])-P.bv
    t=d@P.BI@d+u@P.IC@u+(P.chi_sn(S,I) if S else 0.);return (t,[th,wb,wbc],h,G[-1]/ge) if full else t
def nmin(f,v,s,n=3):
    for _ in range(n): r=minimize(f,v,method='Nelder-Mead',options=dict(xatol=1e-7,fatol=1e-4,maxiter=1500,initial_simplex=[v]+[[a+(b if i==j else 0) for j,(a,b) in enumerate(zip(v,s))] for i in range(len(v))]));v=list(r.x)
    return v
res=[]
for k0 in (-.047,.056): v=nmin(lambda u:chiD(u,.54),[2.7,.0223,.1195,k0],[.1,1e-4,.001,.01]);t,q,h,mr=chiD(v,.54,full=True);res.append(line(f'field A at m = {.54/h:.2f} H0, dark matter tied to it, lighter now by {100*(1-mr):.1f}%',t,q,f', H0 {100*h:.1f}'))
say('2. THE SIDE OF LMU: N TAKEN APART (T-model)')
def parts(Tb):
    N,V0,m,H,Tb,re=L.Nstar(Tb);g=106.75;k=.05/L.Mpc*L.hb*L.c/L.GeV;rb=np.pi**2/30*g*Tb**4;return N,np.log(H*L.MPg/k),np.log(rb/re)/3,np.log((3.91/g)**(1/3)*L.kB*L.T0/L.GeV/Tb)
a=parts(1e11);i=L.Nstar(None);say(f'   burst at 1e11 GeV: N = {a[0]:.1f} = {a[1]:.1f} (pace of the widening against the size of our ripples) {a[2]:+.1f} (cold matter between plateau and burst) {a[3]:+.1f} (cooling since the burst); n_s = {L.tilt(a[0])[0]:.4f}')
say(f'   burst at once, no waiting: N = {i[0]:.1f}, n_s = {L.tilt(i[0])[0]:.4f}. The waiting that lets lumps form costs {i[0]-a[0]:.1f} e-folds, {L.tilt(i[0])[0]-L.tilt(a[0])[0]:.4f} in n_s')
for n in (.9682,.9743): Nn_=brentq(lambda x:L.tilt(x)[0]-n,30,400);say(f'   n_s = {n} needs N = {Nn_:.1f}: {Nn_-a[0]:.0f} e-folds more than the chain has, {Nn_-i[0]:.0f} more than a burst at once gives')
say('3. THE SHAPE OF THE HILL: V = V0 phi^2/(phi^2+mu^2), flat field space, charge kept')
def hill(mu,Tb=1e11):
    V=lambda p:p*p/(p*p+mu*mu);d=lambda p:2*mu*mu/(p*(p*p+mu*mu));ep=lambda p:.5*d(p)**2;et=lambda p:(V(p+1e-3)-2*V(p)+V(p-1e-3))/1e-6/V(p);Nf=lambda p:p**4/(8*mu*mu)+p*p/4;pe=brentq(lambda p:ep(p)-1,.05,5)
    def out(N): p=brentq(lambda p:Nf(p)-Nf(pe)-N,pe,200);V0=L.As*24*np.pi**2*ep(p)/V(p);return V0,sqrt(V0*V(p)/3),1-6*ep(p)+2*et(p),16*ep(p)
    def f(N): V0,H,_,_=out(N);re=V0*V(pe)*1.5*L.MPg**4;rb=np.pi**2/30*106.75*Tb**4;k=.05/L.Mpc*L.hb*L.c/L.GeV;return N-(np.log(H*L.MPg/k)+np.log(rb/re)/3+np.log((3.91/106.75)**(1/3)*L.kB*L.T0/L.GeV/Tb))
    N=brentq(f,20,80);V0,H,n,r=out(N);return N,sqrt(2*V0)/mu,H,n,r,Nf,pe
class Hill: pass
for mu in (1.,1.5,2.,2.5,3.,4.):
    class H_(Hill):
        V=staticmethod(lambda p,mu=mu:.5*mu*mu*p*p/(p*p+mu*mu));dV=staticmethod(lambda p,mu=mu:mu**4*p/(p*p+mu*mu)**2);K=cb.free.K;dK=cb.free.dK
    c=max(cb.star(H_,p)[0]/(8*np.pi) for p in np.linspace(.22,.46,9));N_,m,H,n,r,Nf,pe=hill(mu);x=2*c*H/m;gram=L.MPl*1e3;s=f'   mu = {mu}: N = {N_:.1f}, n_s = {n:.4f} ({(n-.9682)/.0032:+.1f} sigma without DESI, {(n-.9743)/.0034:+.1f} with), r = {r:.4f}; c = {c:.3f}, ball {c*sqrt(8*np.pi)/m*gram:.1f} g against {4*np.pi/H/sqrt(8*np.pi)*gram:.1f} g: {x:.2f} {"passes" if x>=1 else "FAILS"}'
    if mu in (2.,2.5,3.):
        keep=(cb.plateau,cb.roll);cb.plateau=H_;cb.roll=lambda p:Nf(p)-Nf(pe);o=[g for g in (cb.flip(e,ph,m,.41*(8*np.pi)**2) for e in (0.,.5,.9,.99,1.) for ph in (np.arange(4)+.5)/4*np.pi) if g];cb.plateau,cb.roll=keep
        s+=f'; flip: {sum(g[2]>81 for g in o)} of {len(o)} runs give more than 81 e-folds ({min(g[2] for g in o):.0f} to {max(g[2] for g in o):.0f})'
    say(s)
