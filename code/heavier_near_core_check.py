#!/usr/bin/env python3
"""Gravitational induction: was matter heavier at the first light because it was still close to the core?   (author's picture, 2026-12-24)
Einstein 1912: a mass m inside a shell (M, R) has inertia m' = m (1 + G M/(R c^2)).
Part 1  the law taken literally, place by place: depth of gravity, and crowding (density). Tested now, near the Sun and in dark clouds.
Part 2  the law taken for the whole zone: the excess falls as the zone thins, (1+z)^n. Which n do quasars, clocks and the Moon allow?
Part 3  who gets heavier? E = the electron alone (common_value_check.py). U = everything alike, which is what gravity does. U fitted to the same distances.
In U the matter density of today is x times smaller than the early one read forward, so the first light fixes omega_b and omega_bc of TODAY, and every early length is 1/x.
Expansion against atoms then runs x times faster, which the light elements and the first light read as extra light species: N = 3.044 + 13.5 (x-1).
The energy of whatever carries the change is left out (of order (x-1)/10).      Usage: heavier_near_core_check.py DATA"""
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import push_fit as P, common_value_check as C
from scipy.optimize import minimize,brentq
from scipy.integrate import cumulative_simpson
c=299792.458;G=6.6743e-11;cc=2.99792458e8;p=lambda *a:print(*a,flush=True);D0=.0106
p('1. PLACE BY PLACE')
lim=7e-8+2*45e-8;p(f'   depth: clocks through the year near the Sun (Lange et al. 2021): d ln(mp/me)/d(depth) = (0.7 +- 4.5)e-7. An excess of {D0} would need a depth of at least {D0/lim:.0e}; a hole\'s edge is 0.5')
rc=1.878e-26;rm=.1424*rc;rb=.02237*rc;f=1091.**3
p(f'   crowding: matter at the first light {rm*f:.1e} kg/m3 (ordinary matter {rb*f:.1e}); a dark cloud with 1e4 to 1e5 H2 per cm3: {1e10*2*1.67e-27*1.36:.1e} to {1e11*2*1.67e-27*1.36:.1e}; laboratory air 1.2, the Earth 5500')
p(f'   so the first light was {1.2/(rm*f):.0e} times thinner than air. In dark clouds, about as thin or denser than it was, the electron weighs the same as here to ~3e-8 (Levshakov et al. 2010)')
p('2. THE WHOLE ZONE THINS OUT: excess = 0.0106 ((1+z)/1091)^n')
for n in (1,1.5,2,3):
    d=lambda z:D0*((1+z)**n-1)/1091.**n
    p(f'   n={n}: at z=4.22 {d(4.22):.1e} (measured me/mp off by (9.5 +- 7.6)e-6), at z=0.89 {d(.89):.1e} (0 +- 1e-7): {d(.89)/1e-7:.1f} sigma; today {n*D0/1091**n*7e-11:.1e} a year (clocks: 0.8 +- 3.6 e-17; Moon, all alike, as G: twice this against 1e-14)')
nm=brentq(lambda n:D0*(1.89**n-1)/1091.**n-2e-7,1,4);p(f'   electron alone: n has to be above {nm:.2f} (2 sigma, z=0.89). Depth of a widening ball falls as n=1, density as n=3, a field that gravity pulls to rest (Damour & Nordtvedt 1993) as n=1.5')
p('   everything alike: quasars and clocks compare one mass with another and see nothing; only the Moon and the elements do')
Om=.3125;h2=lambda z:Om*(1+z)**3/(Om*(1+z)**3+1-Om+9e-5*(1+z)**4);p(f'   Einstein\'s formula for all that lies within c/H: GM/Rc^2 = Omega_m(z)/2: first light {h2(1090)/2:.2f}, z=0.89 {h2(.89)/2:.2f}, today {h2(0)/2:.2f}. It hardly falls until late: wrong timing')
p('3. EVERYTHING ALIKE (U), fitted')
def model(q,x,ok,n):
    Om,h,wb=q;Or=4.184e-5/h**2;z=P.zf;d=(x-1)*(np.minimum((1+z)/1091.,1.))**n
    E=np.sqrt(Om*(1+z)**3*(1+d)+Or*(1+z)**4+ok*(1+z)**2+(1-Om-Or-ok));I=cumulative_simpson(1/E,x=z,initial=0)
    if abs(ok)>1e-9: s=np.sqrt(abs(ok));I=np.sinh(s*I)/s if ok>0 else np.sin(s*I)/s
    wm=Om*h*h;zs,rs,rd=C.early(wb,wm);zs=x*(1+zs)-1;return E,I,P.CAL*rs/x/(c/(100*h)*np.interp(zs,z,I)),rd/x,wm-.00064
def chi(q,x=1.,ok=0.,n=1.5,S=None,loc=False,neq=False,parts=False):
    if not(.2<q[0]<.42 and .5<q[1]<.95 and .018<q[2]<.027 and .9<x<1.2 and abs(ok)<.05): return 1e6
    E,I,th,rd,wbc=model(q,x,ok,n);h=q[1];DM=c/(100*h)*np.interp(P.bz,P.zf,I);DH=c/(100*h)/np.interp(P.bz,P.zf,E)
    d=np.array([{'DM_over_rs':M,'DH_over_rs':H,'DV_over_rs':(zz*M*M*H)**(1/3)}[k]/rd for k,M,H,zz in zip(P.bk,DM,DH,P.bz)])-P.bv
    v=np.array([th,q[2],wbc])-P.MU;t=[d@P.BI@d,v@P.IC@v,P.chi_sn(S,I) if S else 0.,((100*h-C.HL)/C.HS)**2 if loc else 0.,((3.044+13.5*(x-1)-2.990)/.070)**2 if neq else 0.];return t if parts else sum(t)
def fit(fx,fk,x0=1.,fixh=None,**k):
    def un(v): v=list(v);a=v.pop(0);h=fixh or v.pop(0);w=v.pop(0);x=v.pop(0) if fx else x0;ok=v.pop(0)/10 if fk else 0.;return (a,h,w),x,ok
    f=lambda v:(lambda u:chi(u[0],x=u[1],ok=u[2],**k))(un(v));v=[.30]+([] if fixh else [.68])+[.0223]+([1.004] if fx else [])+([.01] if fk else []);st=[.006]+([] if fixh else [.006])+[1e-4]+([.004] if fx else [])+([.01] if fk else [])
    for _ in range(4): s=[v]+[[a+(b if i==j else 0) for j,(a,b) in enumerate(zip(v,st))] for i in range(len(v))];r=minimize(f,v,method='Nelder-Mead',options=dict(xatol=1e-7,fatol=1e-5,maxiter=4000,initial_simplex=s));v=list(r.x)
    u=un(r.x);return r.fun,(*u[0],u[1],u[2])
for n in (1,1.5,3): L,q=fit(1,0,n=n);p(f'   n={n}: first light + DESI: x = {q[3]:.4f}, H0 {100*q[1]:.2f}, chi2 {L:.2f}')
L0,q0=fit(0,0)
for ne in (False,True):
    L,q=fit(1,0,neq=ne);s=C.width(lambda v:fit(0,0,x0=v,neq=ne)[0],q[3],L,.002);sh=C.width(lambda v:fit(1,0,fixh=v,neq=ne)[0],q[1],L,.006);b=chi(q0[:3],neq=ne)
    p(f'   {"with the light elements (N = 2.990 +- 0.070)" if ne else "first light + DESI"}: x = {q[3]:.4f} +- {s:.4f}, H0 {100*q[1]:.2f} +- {100*sh:.2f}, chi2 {b:.2f} -> {L:.2f}, gap to 73.50: {(C.HL-100*q[1])/np.hypot(C.HS,100*sh):.1f} sigma')
Lk,qk=fit(1,1);p(f'   curvature free as well: x = {qk[3]:.4f}, Omega_k {qk[4]:+.4f}, H0 {100*qk[1]:.2f}, chi2 {Lk:.2f}')
r=fit(1,0,fixh=C.HL/100);p(f'   held at H0 73.50: x = {r[1][3]:.4f}, chi2 {r[0]:.1f}, read as N = {3.044+13.5*(r[1][3]-1):.2f}: {(3.044+13.5*(r[1][3]-1)-2.99)/.07:.1f} sigma')
for nm in (None,'Pantheon+','DES re-analysis (Dovekie)'):
    S=P.sn(nm) if nm else None;o=[]
    for lab,a in (('nothing',(0,0)),('x',(1,0)),('x and curvature',(1,1))):
        L,q=fit(*a,S=S,loc=True,neq=True);t=chi(q[:3],x=q[3],ok=q[4],S=S,loc=True,neq=True,parts=True);o.append(f'{lab}: chi2 {L:.1f}, x {q[3]:.4f}, Ok {q[4]:+.4f}, H0 {100*q[1]:.2f}, local off by {np.sqrt(t[3]):.1f}, elements by {np.sqrt(t[4]):.1f}')
    p(f'   all with local rate and elements, {nm or "no supernovae"} | '+' | '.join(o))
for x in (1.005,1.01,1.017):
    N=3.044+12.3*(x-1);p(f'   x={x}: helium {.2470*(N/3.044)**.163:.4f} ({(.2470*(N/3.044)**.163-.2458)/.0013:+.1f} sigma), deuterium {2.51*(N/3.044)**.405:.2f}, lithium {4.7*(N/3.044)**-.284:.2f}')
