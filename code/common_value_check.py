#!/usr/bin/env python3
"""Is ONE missing value behind the numbers that do not agree (local expansion rate, tilt with DESI, curvature, lithium)?   (author's question, 2026-12-24)
Part 1  what each candidate would have to be, from scaling laws, against its own measured limit.
Part 2  the candidate that is left, the mass of the electron at the first light, x = m_e(then)/m_e(now), fitted to DESI DR2, the first light, supernovae and the local rate.
Part 3  lithium, helium and deuterium: what x they ask for if all particle masses shift together.
Part 4  can LMU's push field A carry it? Limits from molecules in front of quasars.
Scaling used in part 2 (Sekiguchi & Takahashi 2021): with a' = x a, omega' = omega/x the plasma before the first light is the same one, so
r(omega_b, omega_m, x) = r(omega_b/x, omega_m/x, 1)/x and 1+z* = x (1+z*'); the first light then fixes theta*, omega_b/x and omega_bc/x with their usual errors.
Usage: common_value_check.py DATA   (as for push_fit.py, which must lie beside it)."""
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import push_fit as P
from scipy.optimize import minimize
from scipy.integrate import cumulative_simpson
c=299792.458;HL,HS=73.50,.81
def early(wb,wm):
    zs=1048*(1+.00124*wb**-.738)*(1+.0783*wb**-.238/(1+39.5*wb**.763)*wm**(.56/(1+21.1*wb**1.81)))
    a=np.geomspace(1e-9,1/(1+zs),1500);R=31500*wb*(2.7255/2.7)**-4*a;cs=1/np.sqrt(3*(1+R));H=100*np.sqrt(wm*a**-3+4.184e-5*a**-4)
    rs=cumulative_simpson(cs*c/(a*H),x=np.log(a),initial=0)[-1]+cs[0]*c/(a[0]*H[0]);return zs,rs,147.05*(wb/.02236)**-.13*((wm-.00064)/.1432)**-.23
def model(p,mA,x,ok):
    Om,h,wb=p;Or=4.184e-5/h**2;z=P.zf;l=np.interp(-np.log1p(z),P.X,P.lnf(mA,Om)) if mA>0 else 0.
    E=np.sqrt(Om*(1+z)**3+Or*(1+z)**4+ok*(1+z)**2+(1-Om-Or-ok)*np.exp(l));I=cumulative_simpson(1/E,x=z,initial=0)
    if abs(ok)>1e-9: s=np.sqrt(abs(ok));I=np.sinh(s*I)/s if ok>0 else np.sin(s*I)/s
    wm=Om*h*h;zs,rs,rd=early(wb/x,wm/x);zs=x*(1+zs)-1;return E,I,P.CAL*rs/x/(c/(100*h)*np.interp(zs,z,I)),rd/x,wm-.00064
def chi(p,mA=0,x=1.,ok=0.,S=None,loc=False,parts=False):
    if not(.2<p[0]<.42 and .5<p[1]<.95 and .018*x<p[2]<.027*x and .9<x<1.2 and abs(ok)<.05): return 1e6
    E,I,th,rd,wbc=model(p,mA,x,ok);h=p[1];DM=c/(100*h)*np.interp(P.bz,P.zf,I);DH=c/(100*h)/np.interp(P.bz,P.zf,E)
    d=np.array([{'DM_over_rs':M,'DH_over_rs':Hh,'DV_over_rs':(zz*M*M*Hh)**(1/3)}[k]/rd for k,M,Hh,zz in zip(P.bk,DM,DH,P.bz)])-P.bv
    q=np.array([th,p[2]/x,wbc/x])-P.MU;t=[d@P.BI@d,q@P.IC@q,P.chi_sn(S,I) if S else 0.,((100*h-HL)/HS)**2 if loc else 0.];return t if parts else sum(t)
def fit(fx,fk,fixh=None,x0=1.,**k):
    """fx, fk: is x / the curvature free?  returns chi2 and (Om,h,wb,x,ok)"""
    def un(v): v=list(v);Om=v.pop(0);h=fixh if fixh else v.pop(0);wb=v.pop(0);x=v.pop(0) if fx else x0;ok=v.pop(0)/10 if fk else k.get('ok0',0.);return (Om,h,wb*x),x,ok
    kk={a:b for a,b in k.items() if a!='ok0'}
    f=lambda v:(lambda u:chi(u[0],x=u[1],ok=u[2],**kk))(un(v))
    v=[.30]+([] if fixh else [.68+.8*(x0-1)])+[.0223]+([1.005] if fx else [])+([.01] if fk else []);st=[.006]+([] if fixh else [.006])+[1e-4]+([.006] if fx else [])+([.01] if fk else [])
    for _ in range(4):
        s=[v]+[[a+(b if i==j else 0) for j,(a,b) in enumerate(zip(v,st))] for i in range(len(v))];r=minimize(f,v,method='Nelder-Mead',options=dict(xatol=1e-7,fatol=1e-5,maxiter=4000,initial_simplex=s));v=list(r.x)
    u=un(r.x);return r.fun,(*u[0],u[1],u[2])
def width(g,v0,c0,step):
    """half-width at chi2+1 on both sides of v0, g(v) = profile chi2"""
    o=[]
    for s in (-1,1):
        a,b=0.,step
        while g(v0+s*b)-c0<1 and b<30*step: a=b;b*=1.6
        for _ in range(16):
            m=(a+b)/2
            if g(v0+s*m)-c0<1: a=m
            else: b=m
        o.append((a+b)/2)
    return sum(o)/2
if __name__=='__main__':
    p=lambda *a:print(*a,flush=True)
    p('1. ONE VALUE AT A TIME: what would lift 68.17 to 73.50, and is it allowed?')
    f=HL/68.17;N=(1.6918*f*f-1)/.2271
    p(f'   ratio {f:.4f}. Before the first light the ruler goes as 1/sqrt(density): more light species: N = {N:.2f}, measured 2.990 +- 0.070: {(N-2.99)/.07:.0f} sigma off')
    p(f'   stronger gravity early: G x {f*f:.3f}; for helium that equals {(f*f-1)*43/7:.2f} more species: {((3.044+(f*f-1)*43/7)/3.044)**.163*.2470:.4f} against 0.2458 +- 0.0013: {(((3.044+(f*f-1)*43/7)/3.044)**.163*.2470-.2458)/.0013:.0f} sigma off')
    p(f'   an error of the local ladder alone: {100*(f-1):.1f}% ({(HL-68.17)/HS:.1f} of its own sigma); would leave tilt, curvature and lithium untouched')
    p('2. MASS OF THE ELECTRON AT THE FIRST LIGHT, x')
    L0,q0=fit(0,0);p(f'   first light + DESI, nothing free: chi2 {L0:.2f}, H0 {100*q0[1]:.2f}, Om {q0[0]:.4f}')
    Lk,qk=fit(0,1);sk=width(lambda v:fit(0,0,ok0=v)[0],qk[4],Lk,.001);p(f'   curvature free: chi2 {Lk:.2f}, Omega_k {qk[4]:+.4f} +- {sk:.4f} ({abs(qk[4])/sk:.1f} sigma from zero), H0 {100*qk[1]:.2f}')
    Lx,qx=fit(1,0);sx=width(lambda v:fit(0,0,x0=v)[0],qx[3],Lx,.004);sh=width(lambda v:fit(1,0,fixh=v)[0],qx[1],Lx,.005)
    p(f'   x free: chi2 {Lx:.2f} (lower by {L0-Lx:.1f}), x = {qx[3]:.4f} +- {sx:.4f}, H0 {100*qx[1]:.2f} +- {100*sh:.2f}, Om {qx[0]:.4f}; gap to {HL}: {(HL-100*qx[1])/np.hypot(HS,100*sh):.1f} sigma   [Toda & Seto 2026: 1.0078 +- 0.0047, 69.41 +- 0.68]')
    Lb,qb=fit(1,1);sb=width(lambda v:fit(1,0,ok0=v)[0],qb[4],Lb,.002);sxb=width(lambda v:fit(0,1,x0=v)[0],qb[3],Lb,.008);shb=width(lambda v:fit(1,1,fixh=v)[0],qb[1],Lb,.008)
    p(f'   x and curvature free: chi2 {Lb:.2f}, x = {qb[3]:.4f} +- {sxb:.4f}, Omega_k {qb[4]:+.4f} +- {sb:.4f} ({abs(qb[4])/sb:.1f} sigma), H0 {100*qb[1]:.2f} +- {100*shb:.2f}   [SPT-3G 2025, all CMB + DESI: H0 70.8 +- 1.1]')
    p('   what the local rate alone asks for (H0 held at a value, x chosen by the rest):')
    for h in (HL-HS,HL,HL+HS):
        a=fit(1,0,fixh=h/100);b=fit(1,1,fixh=h/100);p(f'      H0 {h:.2f}: flat x = {a[1][3]:.4f} (chi2 worse by {a[0]-Lx:.1f} than at its best); with curvature x = {b[1][3]:.4f}, Omega_k {b[1][4]:+.4f} (worse by {b[0]-Lb:.1f})')
    p('   everything together (first light + DESI + local rate, then with supernovae):')
    for nm in (None,'Pantheon+','Union3','DES re-analysis (Dovekie)'):
        S=P.sn(nm) if nm else None;o=[]
        for lab,a in (('nothing',(0,0)),('x',(1,0)),('x and curvature',(1,1))):
            r,q=fit(*a,S=S,loc=True);t=chi(q[:3],x=q[3],ok=q[4],S=S,loc=True,parts=True);o.append(f'{lab}: chi2 {r:.1f}, x {q[3]:.4f}, Ok {q[4]:+.4f}, H0 {100*q[1]:.2f}, local still off by {np.sqrt(t[3]):.1f}')
        p(f'      {nm or "no supernovae"} | '+' | '.join(o))
    for mA in (.8,):
        r0=fit(0,0,mA=mA);r,q=fit(1,0,mA=mA);p(f'   with the push field A at m = {mA} H0: chi2 {r0[0]:.2f} -> {r:.2f}, x = {q[3]:.4f}, H0 {100*r0[1][1]:.2f} -> {100*q[1]:.2f}')
        r,q=fit(1,0,mA=mA,loc=True);p(f'      and with the local rate put in: x = {q[3]:.4f}, H0 {100*q[1]:.2f}, chi2 {r:.1f}')
    p('   tilt with DESI (Toda & Seto 2026, Planck+ACT+DESI+supernovae): 0.9750 +- 0.0030 without x, 0.9721 +- 0.0035 with it. The chain gives 0.9621: '+f'{(.9750-.9621)/.0030:.1f} -> {(.9721-.9621)/.0035:.1f} sigma')
    p('3. LITHIUM: 4.7 has to become 1.6 +- 0.76 (error with the nuclear part, as in lmu_chain.py)')
    li=np.log(4.7/1.6);p(f'   if only the electron changes (d ln Li/d ln m_e = -0.04): it would have to be e^{li/.04:.0f} times heavier: no')
    p('   if all masses change together (Higgs value v; coefficients Fung et al. 2021: Li -64, D +6.9, He -3.6; Meyer & Meissner 2024: D -11.17, He -1.20):')
    lo,hi=(1-(1.6+.76)/4.7)/64,li/64;p(f'      lithium asks for dv/v = {100*(1-1.6/4.7)/64:.2f}% (straight line) to {100*hi:.2f}% (exponential); within 1 sigma from {100*lo:.2f}%')
    for d in (.005,.0078,.0103,.0168,.038):
        p(f'      dv/v = {100*d:.2f}%: Li {4.7*np.exp(-64*d):.2f}; D {2.51*(1+6.9*d):.2f} or {2.51*np.exp(-11.17*d):.2f} (measured 2.547 +- 0.114 with nuclear errors: {(2.51*(1+6.9*d)-2.547)/.114:+.1f}, {(2.51*np.exp(-11.17*d)-2.547)/.114:+.1f} sigma); He {.2470*(1-3.6*d):.4f} or {.2470*(1-1.2*d):.4f} (0.2458 +- 0.0013: {(.2470*(1-3.6*d)-.2458)/.0013:+.1f}, {(.2470*(1-1.2*d)-.2458)/.0013:+.1f} sigma)')
    p('4. WHO CARRIES IT? The value has to be back to today\'s by the time of the quasars')
    Ai=P.shoot(.8,.3125);A=np.empty(601);y=np.array([Ai,0.])
    r,H,w=P.run(Ai,.8,.3125);K=(1+w)*r*3/2;V=(1-w)*r*3/2;A=np.sqrt(2*V)/.8                       # rho = 3 r (H0=1): V = m^2 A^2/2
    at=lambda z:np.interp(-np.log1p(z),P.X,A);tot=at(1090 if 1090<np.exp(6)-1 else np.exp(6)-1)-at(0)
    for z,lim in ((.89,1e-7),(4.22,7.6e-6)): s=(at(z)-at(0))/tot;p(f'   field A has {100*s:.1f}% of its whole roll still to go at z = {z}; if x-1 = 0.01 rode on it the mass would still be off by {.01*s:.1e} there, limit ~{lim:.1e}: {.01*s/lim:.0f} times too much')
